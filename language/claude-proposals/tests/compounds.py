"""One way to join two whole roots (the founder, 28 December 2026): root + the half-beat a + root with its first consonant doubled, tapXgguk. The same for a root in front and a root behind.
Run: python3 language/claude-proposals/tests/compounds.py , and with HEARD=a in front for the worst case, X heard as a full a.
Every CVC root of a small alphabet with every other, three roots, short prefixes and suffixes, long roots, nouns, describers, hollow roots and verbs, pitch kept. Letters as in verb.py."""
from verb import G,comp,pre,suf,put,end,pitch
import root_family as F
from hollow_middle import hollow
Y=F.Y;C='kgtpnm'
R=[a+v+b for a in C for v in 'aiu' for b in C];L=[a+v+b+w+c for a in 'kgtn' for v in 'aiu' for b in 'ktpn' for w in 'aiu' for c in 'ktpn']
W={};bad={}
def add(w,*t):
    x=end(w)
    if W.setdefault(x,t)!=t:bad[x]=(W[x],t)
P=[(c+pitch(s,g),(c,k,g)) for c in 'kctp' for k,s in list(G.items())[::3] for g in '123']
H=[(hollow(k[0],s,'123'[i%3],p,k[1],'plain'),(k,p,v,'123'[i%3])) for k in ('gk','tp','kn') for p in 'tk' for i,(v,s) in enumerate(list(G.items())[::4])]
B=[(r,(r,)) for r in R+L]+[(comp(q,r),(q,r)) for q in R for r in R]+[(comp(q,comp(r,s)),(q,r,s)) for q in R[::5] for r in R[::7] for s in R[::9]]+[(comp(q,r),(q,r)) for q in L[::9] for r in L[::11]]+[(comp(q,pre(p,r)),(q,p+'-',r)) for q in R[::3] for p in ('pa','ka') for r in R[::2]]
for n,(w,t) in enumerate(B):
    add(w,t);add(suf(w)+'a',t,'-a')
    if n%3==0:
        add(suf(w)+'ati',t,'-ati')
        for p in ('pa','ka','ti','gu'):add(pre(p,w),p+'-',t);add(pre(p,suf(w)+'a'),p+'-',t,'-a')
    for o,k in P[n%29::29]:add(suf(w)+'Y'+Y(o),t,'noun',k);add(Y(o)+suf(w)+'a','describer',k,t)
    for o,k in P[n%41::41]+H[n%13::13]:
        for s,j in P[n%37::37]+H[n%11::17]:add(pre(s,pre(o,w)),'verb',j,k,t)
print(f'words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:4])
