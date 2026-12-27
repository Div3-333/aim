"""May a nasal stand alone in the middle of a root? Every root over a small set of sounds, without the slots of a verb.
Run: python3 language/claude-proposals/tests/middle_nasal.py PART   (PART: yes = nasals allowed as C2, no = not allowed; add +link to put the half-beat u after a nasal inside a compound, +always to put it in every compound).
Reduplication copies the first consonant and its own vowel: kat, kakat. A root built as kakat counts as the same word. Letters as in verb.py. Every suffix ends in a vowel."""
import collections as C,itertools as T,sys
from verb import put,suf,pre,end,nas
J=lambda *s:[''.join(x) for x in T.product(*s)]
def run(part,link=''):
    W={};bad={};n=0
    def add(w,*t):
        w=end(w)
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    C1='ktnmsr';R3=J(C1,'aiu','ktnmsr');R5=[r for r in J(C1,'aiu','ktsr'+('nm' if part=='yes' else ''),'aiu','ktnms') if r[:2]!=r[2:4]]
    P=J(C1,'aiu');X=J('ktn','ai','tms')+J('ai','tnm','ai')+J('t','a','snm','a','t')+J('a','tn','a','sm','a')
    for r in R3+R5:
        add(r,'root',r);add(r[:2]+r,'no person',r);[add(r[:2]+suf(r)+z,'no person',r,z) for z in 'aiu']
        for z in ('a','i','ati','una','ma'):add(suf(r)+z,'suffix',r,z)
        for p in P:add(pre(p,r),'prefix',p,r);add(pre(p,suf(r)+'ati'),'prefix, suffix',p,r)
        for i in range(1,len(r)):
            for x in X:
                w=put(r[:i],x,r[i:]);add(w,'infix',r,i,x)
                if len(r)==3:add(suf(w)+'a','infix, suffix',r,i,x);add(pre('ka',w),'prefix, infix',r,i,x)
    for a in R3:
        for b in R3+R5[::3]:
            if link=='always' and len(b)==3 and a<'m':add(a+'Y'+b+'Y'+R3[len(W)%len(R3)],'three roots',a,b,R3[len(W)%len(R3)])
            add(a+('Y' if link=='always' or link and a[-1] in 'nm' else '')+b,'compound',a,b)
    k=C.defaultdict(list)
    for w,(a,b) in bad.items():k[' = '.join(sorted({a[0],b[0]}))].append((w,a,b))
    print('nasal in the middle:',part,'+ '+link if link else '',f'| long roots {len(R5):,} | words {len(W):,} | two readings {len(bad):,}');[print('   ',len(l),m,l[:2]) for m,l in sorted(k.items(),key=lambda z:-len(z[1]))[:8]]
if __name__=='__main__':
    for p in sys.argv[1:] or ('no','yes','yes+link','yes+always'):run(*p.split('+'))
