"""The founder's sutra 4, glottal stop form (27 December 2026): as written, and with the fixes in sutra-4-fixes.md.
Counts words with two readings, and words that are hard to say. Run: python3 language/claude-proposals/tests/sutra4.py
Letters: A I U long; e o; E = ai, O = au; H = visarga; q = glottal stop; Y = the half-beat u. K = inner consonants, F = last consonants (d = a shifted t)."""
import itertools as I,collections as C,re,sys
SETS={'all vowels':('tsv','tds','aiu','aiuAIUeoEO'),'with r':('tsvr','tdsr','au','auAUoO')}
J=lambda *s:[''.join(x) for x in I.product(*s)]
VOW='aiuAIUeoEOY'
def vis(s):return re.sub(f'(?<=[{VOW}])H(?=[dgvynlm{VOW}])','r',re.sub('H(?=t)','s',s))
def ins(r,slot,x,fix):
    a,b=r[:slot],r[slot:];odd=slot%2;v=b[0] if odd else a[-1];cons=x[0] not in VOW
    if len(x)==5 and 'long' in fix:x=x[:3]+x[2:] if cons else x[:2]+x[1:]               # a long infix doubles its first inner consonant
    if cons:w=a+v+'H'+x+x[-1]+b if odd else a+x+v+'H'+b                                 # C(VHCVCC)VC, CV(CVCVH)C
    else:w=a+x+'q'+b if odd else a+'q'+x+('H' if 'close' in fix else '')+b              # C(VCVq)VC, CV(qVCV)C
    w=vis(w);return w+('Y' if 'voice' in fix and re.search(f'[^{VOW}]{{2}}$',w) else '')
def run(fix,name):
    K,F,V,RV=SETS[name];R3=J(K,RV,F);R5=J(K,RV,K,V,F);X=J(K,V,K)+J(K,V,K,V,K)+J(V,K,V)+J(V,K,V,K,V)
    W=C.defaultdict(set);END={'t':'n','s':'sn','r':'rṇ'};PRE=lambda c:'n' if c=='t' else 'M'
    for r in R3+R5:
        W[r].add(('root',r))
        for slot in range(1,len(r)):
            for x in X:
                w=ins(r,slot,x,fix);W[w].add(('infix',r,slot,x))
                if len(r)==3 and len(x)==3:
                    W['ta'+PRE(w[0])+w].add(('infix and prefix',r,slot,x))
                    if r[-1]!='d':W[re.sub('[sH](?=t$)','r',w.rstrip('Y'))[:-1]+END[r[-1]]+'a'].add(('infix and suffix',r,slot,x))
        for p in ('a','ta','tasa'):W[p+PRE(r[0])+r].add(('prefix',p,r))
        if r[-1]!='d':
            for s in ('a','u','at','atu'):W[r[:-1]+END[r[-1]]+s].add(('suffix',r,s))
    for P,Q in ((R3,R3),(R3,R5),(R5,R3)):
        for a in P:
            for b in Q:W[a+b].add(('compound',a,b))
    bad={w:x for w,x in W.items() if len(x)>1}
    hard=[w for w in W if re.search(f'^[^{VOW}][^{VOW}yv]|[^{VOW}]{{2}}$|[^{VOW}]{{2}}[^{VOW}yv]',w)]
    print(f'{" ".join(fix) or "as written"} | {name} | words {len(W):,} | two readings {len(bad):,} | hard to say {len(hard):,}')
    lab=lambda y:y[0]+(str(y[2])+('V' if y[3][0] in VOW else 'C')+str(len(y[3])) if y[0]=='infix' else '')
    k=C.defaultdict(list)
    for w,x in bad.items():k[' = '.join(sorted({lab(y) for y in x})[:3])].append((w,sorted(x,key=str)[:2]))
    for n,l in sorted(k.items(),key=lambda z:-len(z[1]))[:4]:print('    ',len(l),n,l[0])
    print('     hard e.g.',C.Counter(re.sub(f'[{VOW}]','a',h)[:9] for h in hard).most_common(3),hard[:2])
if __name__=='__main__':
    for a in sys.argv[1:] or ('','long,close,voice'):
        for n in SETS:run([z for z in a.split(',') if z],n)
