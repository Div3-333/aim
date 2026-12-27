"""The founder's sutra 4 (27 December 2026, second form): as written, and with the five small fixes in sutra-4-fixes.md.
Counts words with two readings, and words that are hard to say. Run: python3 language/claude-proposals/tests/sutra4.py
Letters: A I U long; e o; E = ai, O = au; H = visarga; Y = the half-beat u. K = inner consonants, F = last consonants (d = a shifted t)."""
import itertools as I,collections as C,re,sys
K='tsv';F='tds';V='aiu';RV='aiuAIUeoEO'
J=lambda *s:[''.join(x) for x in I.product(*s)]
R3=J(K,RV,F);R5=J(K,RV,K,V,F);CS=J(K,V,K);CL=J(K,V,K,V,K);VS=J(V,K,V);VL=J(V,K,V,K,V)
BASE=dict(zip('aAiIeEuUoO','aaiiiiuuuu'))
def join(x,y):                                   # Sanskrit vowel sandhi (inside a word)
    if x in 'aA':return {'a':'A','A':'A','i':'e','I':'e','u':'o','U':'o','e':'E','E':'E','o':'O','O':'O'}[y]
    if x in 'iI':return 'I' if y in 'iI' else 'y'+y
    if x in 'uU':return 'U' if y in 'uU' else 'v'+y
    return {'e':'ay','E':'Ay','o':'av','O':'Av'}[x]+y
def vis(s):return re.sub('H(?=[dvyaiuAIUeoEOn])','r',re.sub('H(?=t)','s',s))
def ins(r,slot,x,fix):
    a,b=r[:slot],r[slot:];odd=slot%2;c=x[0] in K;v=b[0] if odd else a[-1]
    if 'mid' in fix and len(x)==5:x=x[:3]+x[2:] if c else x[:2]+x[1:]       # long infix: its second consonant doubled too
    if c:
        w=vis(a+v+x+x[-1]+b if odd else a+x+v+'H'+b);return w+'Y' if 'end' in fix and not odd and len(b)==1 else w
    if 'glide' in fix and (x[-2:]=='vu' or not odd and (v in 'eEoO' or a[-2:]=='vu')):return None
    if odd:return a+x[:-1]+join(x[-1],b[0])+b[1:]
    w=vis(a[:-1]+join(a[-1],x[0])+x[1:]+('H' if 'H' in fix else '')+b);return w+'Y' if 'end' in fix and len(b)==1 else w
def run(fix,show=3):
    W=C.defaultdict(set);END={'t':'n','s':'sn'};PRE=lambda c:'n' if c=='t' else 'M'
    B=lambda r:r[0]+BASE[r[1]]+r[2:]
    for r in R3+R5:
        W[r].add(('root',B(r),r[1] in 'eEoO'))
        for slot in range(1,len(r)):
            for x in CS+CL+VS+VL:
                w=ins(r,slot,x,fix)
                if not w:continue
                W[w].add(('infix',B(r),slot,x))
                if len(r)==3 and len(x)==3:
                    W['ta'+PRE(w[0])+w].add(('infix and prefix',B(r),slot,x))
                    if r[-1]!='d':W[re.sub('[sH](?=t$)','r',w.rstrip('Y'))[:-1]+END[r[-1]]+'a'].add(('infix and suffix',B(r),slot,x))
        for p in ('a','ta','tasa'):W[p+PRE(r[0])+r].add(('prefix',p,B(r)))
        if r[-1]!='d':
            for s in ('a','u','at','atu'):W[r[:-1]+END[r[-1]]+s].add(('suffix',B(r),s))
    link='Y' if 'Y' in fix else ''
    for P,Q in ((R3,R3),(R3,R5),(R5,R3)):
        for a in P:
            for b in Q:W[a+(link)+b].add(('compound',B(a),B(b)))
    bad={w:x for w,x in W.items() if len(x)>1};vow='aiuAIUeoEOY'
    hard=[w for w in W if re.search(f'^[^{vow}][^{vow}yv]|[^{vow}]{{2}}$|[^{vow}]{{2}}[^{vow}yv]',w)]
    print(f'{" ".join(fix) or "as written":14} words {len(W):8,} two readings {len(bad):7,} hard {len(hard):7,}')
    lab=lambda y:y[0]+(str(y[2])+('C' if y[3][0] in K else 'V')+str(len(y[3])) if y[0]=='infix' else '')
    k=C.defaultdict(list)
    for w,x in bad.items():k[' = '.join(sorted({lab(y) for y in x})[:3])].append((w,sorted(x,key=str)[:2]))
    for n,l in sorted(k.items(),key=lambda z:-len(z[1]))[:9]:print('    ',len(l),n,l[0])
    print('     hard e.g.',hard[:4])
for a in sys.argv[1:] or ("","mid,H,Y,glide,end"):run([z for z in a.split(",") if z])
