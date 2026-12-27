"""The founder's sutra 4, hardened form (27 December 2026): as written, and with the fixes in sutra-4-fixes.md.
Counts words with two readings, and words that are hard to say. Run: python3 language/claude-proposals/tests/sutra4.py
Letters: A U long; o joined; H = visarga; q = glottal stop; M = anusvara before s and v; Y = the half-beat u; d = a shifted t.
A root or an infix may start with n; no lone nasal stands inside one (sutra 2)."""
import itertools as I,collections as C,re,sys
K1='tsvn';K='tsv';F='tds';V='aiu';RV='aiuAUo';VOW='aiuAUoY'
J=lambda *s:[''.join(x) for x in I.product(*s)]
R3=J(K1,RV,F);R5=J(K1,RV,K,V,F);X=J(K1,V,K)+J(K1,V,K,V,K)+J(V,K,V)+J(V,K,V,K,V)
END={'t':'n','s':'sn'};NAS=lambda c:'n' if c in 'tn' else 'M'
def vis(s):return re.sub(f'(?<=[{VOW}])H(?=[dvn{VOW}])','r',re.sub('H(?=t)','s',s))
def ins(r,slot,x,fix):
    a,b=r[:slot],r[slot:];odd=slot%2;v=b[0] if odd else a[-1];cons=x[0] not in VOW
    if len(x)==5 and 'long' in fix:x=x[:3]+x[2:] if cons else x[:2]+x[1:]               # a long infix doubles its first inner consonant
    if cons:w=a+v+('H' if 'glottal' in fix else NAS(x[0]) if 'nasal' in fix else x[0])+x+('' if 'shape' in fix else x[-1])+b if odd else a+x+v+'H'+b      # C(VnCVCC)VC, CV(CVCVH)C
    else:w=a+x+'q'+b if odd else a+('q' if 'glottal' in fix else 'nn')+x+('H' if 'close' in fix else '')+b             # C(VCVq)VC, CV(nnVCV)C
    w=vis(w);return w+('Y' if 'voice' in fix and re.search(f'[^{VOW}]{{2}}$',w) else '')
def run(fix):
    PN=lambda c:'nY' if c=='n' and 'link' in fix else NAS(c)       # u-trace before a root that starts with a nasal
    W=C.defaultdict(set);P=[v for v in V]+J(K1,V)+['tasa','satu']
    for r in R3+R5:
        W[r].add(('root',r))
        for slot in range(1,len(r)):
            for x in X:
                w=ins(r,slot,x,fix);W[w].add(('infix',r,slot,x))
                if len(r)==3 and len(x)==3:
                    W['ta'+PN(w[0])+w].add(('infix and prefix','ta',r,slot,x))
                    if r[-1]!='d':W[re.sub('[sH](?=t$)','r',w.rstrip('Y'))[:-1]+END[r[-1]]+'a'].add(('infix and suffix',r,slot,x))
        for p in P:
            W[p+PN(r[0])+r].add(('prefix',p,r))
            if r[-1]!='d' and len(r)==3:W[p+PN(r[0])+r[:-1]+END[r[-1]]+'a'].add(('prefix and suffix',p,r))
        if r[-1]!='d':
            for s in ('a','u','at','atu'):W[r[:-1]+END[r[-1]]+s].add(('suffix',r,s))
    for A,B in ((R3,R3),(R3,R5),(R5,R3)):
        for a in A:
            for b in B:W[a+('Y' if 'link' in fix and b[0]=='n' or 'alike' in fix and a[-1].replace('d','t')==b[0] else '')+b].add(('compound',a,b))
    bad={w:x for w,x in W.items() if len(x)>1}
    hard=[w for w in W if re.search(f'^[^{VOW}][^{VOW}yv]|[^{VOW}]{{2}}$|[^{VOW}]{{2}}[^{VOW}yv]',w)]
    print(f'{" ".join(fix) or "as written"} | words {len(W):,} | two readings {len(bad):,} | hard to say {len(hard):,}')
    lab=lambda y:y[0]+(str(y[2])+('V' if y[3][0] in VOW else 'C')+str(len(y[3])) if y[0]=='infix' else '')
    k=C.defaultdict(list)
    for w,x in bad.items():k[' = '.join(sorted({lab(y) for y in x})[:3])].append((w,sorted(x,key=str)[:2]))
    for n,l in sorted(k.items(),key=lambda z:-len(z[1]))[:9]:print('    ',len(l),n,l[0])
    print('     hard e.g.',C.Counter(re.sub(f'[{VOW}]','a',h)[:9] for h in hard).most_common(3),hard[:2])
if __name__=='__main__':
    for a in sys.argv[1:] or ('','long,close,voice,link','shape,long,close,voice,link,alike','nasal','glottal'):run([z for z in a.split(',') if z])
