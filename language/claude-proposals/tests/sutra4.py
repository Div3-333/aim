"""The founder's sutra 4, trace form with the glottal stop (27 December 2026).
Counts words with two readings, and words that are hard to say. Run: python3 language/claude-proposals/tests/sutra4.py
Letters: A U long; e o joined; E = ai; I = the half-beat i; Y = the half-beat u; M = anusvara before s and y; d = a shifted t.
Modes: stop = as written, a glottal stop (q) where a vowel-first infix meets the root's vowel; stopy = and the half-beat i, as y, at its other end;
written = by Sanskrit sandhi instead; one = y only where vowels meet; both = the half-beat i at both ends.
A half-beat i never stands in a root. A root or an infix may start with n or y; no lone nasal stands inside one (sutra 2)."""
import itertools as T,collections as C,re,sys
K1='tsyn';K='tsy';F='tdsy';V='aiu';RV='aiuAoE';VOW='aiuAUoeEOIY'
J=lambda *s:[''.join(x) for x in T.product(*s)]
R3=J(K1,RV,F);R5=J(K1,RV,K,V,F);X3=J(K1,V,K)+J(V,K,V);ALL=X3+J(K1,V,K,V,K)+J(V,K,V,K,V)
END={'t':'n','s':'sn','y':'yn'};NAS=lambda c:'n' if c in 'tnq' else 'M'
S={'aa':'A','ai':'e','au':'o','aA':'A','ao':'O','aE':'E','ii':'I2','uu':'U'}
def meet(a,b):                                                                         # default Sanskrit sandhi of two full vowels
    if a+b in S:return S[a+b].replace('I2','ii')
    if a=='i':return 'y'+b
    if a=='u':return 'v'+b
    if a=='A':return {'a':'A','i':'e','u':'o'}[b]
    return {'U':'v','e':'ay','o':'av','E':'Ay','O':'Av'}[a]+b
def put(a,x,b,mode):
    """The infix x between a and b. The half-beat i becomes y beside a vowel."""
    cons=x[0] not in VOW;va,vb=a[-1] in VOW,b[0] in VOW
    if cons:return a+('y' if va else 'I')+x+('y' if vb else 'I')+b
    if mode=='stop':return a+('q' if va else '')+x+('q' if vb else '')+b
    if mode=='stopy':return a+('q' if va else 'y')+x+('q' if vb else 'y')+b
    if mode=='both':return a+'y'+x+'y'+b
    if mode=='one':return a+('y' if va else '')+x+('y' if vb else '')+b
    return a[:-1]+meet(a[-1],x[0])+x[1:]+b if va else a+x[:-1]+meet(x[-1],b[0])+b[1:]
end=lambda w:w+('Y' if re.search(f'I[^{VOW}]$|[^{VOW}]{{2}}$',w) else '')
def ear(w):return re.sub('E',"ay",re.sub(f'(?<=i)y(?=[^{VOW}])','i',re.sub(f'[AE]y(?=[^{VOW}])','ay',w)))
def run(mode,link=False,rest=False):
    X=[x for x in ALL if not(rest and x[0] in VOW and 'y' in x)];X3=[x for x in X if len(x)==3]   # rest: no y inside a vowel-first infix
    W=C.defaultdict(set);P=list(V)+J(K1,V)+['tasa','satu']
    def add(w,*t):W[w].add(t)
    def suf(w,*t):
        c=w.rstrip('Y')[-1]
        if c!='d':add(w.rstrip('Y')[:-1]+END[c]+'a',*t)
    for r in R3+R5:
        add(r,'root',r)
        for n in range(1,len(r)):
            for x in X:
                w0=put(r[:n],x,r[n:],mode);w=end(w0);add(w,'infix',r,n,x)
                if len(r)==3 and len(x)==3:
                    add('ta'+NAS(w[0])+w,'infix and prefix','ta',r,n,x);suf(w0,'infix and suffix',r,n,x)
        for p in P:
            add(p+NAS(r[0])+r,'prefix',p,r)
            if len(r)==3:suf(p+NAS(r[0])+r,'prefix and suffix',p,r)
        if r[-1]!='d':
            for s in ('a','u','at','atu'):add(r[:-1]+END[r[-1]]+s,'suffix',r,s)
    for r in R3:
        for x in X3:
            for y in X3:add(end(put(put(r[:1],x,r[1:2],mode),y,r[2:],mode)),'two infixes',r,x,y)
    for A,B in ((R3,R3),(R3,R5),(R5,R3)):
        for a in A:
            for b in B:add(a+('Y' if link and b[0]=='n' else '')+b,'compound',a,b)
    bad={w:x for w,x in W.items() if len(x)>1}
    hard=[w for w in W if re.search(f'^[^{VOW}][^{VOW}yv]|[^{VOW}]{{2}}$|[^{VOW}]{{2}}[^{VOW}yv]',w)]
    H=C.defaultdict(set)
    for w in W:H[ear(w)].add(w)
    print(f'{mode}{" + link" if link else ""}{" + no inner y" if rest else ""} | words {len(W):,} | two readings {len(bad):,} | hard to say {len(hard):,} | sound alike {sum(len(v) for v in H.values() if len(v)>1):,}')
    vf=lambda y:any(isinstance(z,str) and len(z)>2 and z[0] in VOW for z in y[1:])
    print('     clashes with no vowel-first infix:',sum(not any(vf(y) for y in x) for x in bad.values()),'| only short infixes in short roots:',sum(all(y[0] in('compound','suffix','root','prefix') or len(y[1])==3 and all(len(z)==3 for z in y[3:] if isinstance(z,str)) for y in x) for x in bad.values()))
    lab=lambda y:y[0]+(str(y[2])+('V' if y[3][0] in VOW else 'C')+str(len(y[3])) if y[0]=='infix' else '')
    k=C.defaultdict(list)
    for w,x in bad.items():k[' = '.join(sorted({lab(y) for y in x})[:3])].append((w,sorted(x,key=str)[:2]))
    for n,l in sorted(k.items(),key=lambda z:-len(z[1]))[:8]:print('    ',len(l),n,l[0])
    print('     hard',C.Counter(re.sub(f'[{VOW}]','a',h)[:9] for h in hard).most_common(4),hard[:3])
    print('     alike',[sorted(v) for v in H.values() if len(v)>1][:3])
if __name__=='__main__':
    for a in sys.argv[1:] or ('stop','stopy+link','written','both+link+rest'):run(a.split('+')[0],'+link' in a,'+rest' in a)
