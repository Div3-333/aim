"""The link of a compound as a tie (Claude's proposal, 28 December 2026): root + tie vowel + root with its first consonant doubled. tapXgguk = tie not said; tapRgguk = guk with tap.
Run: python3 language/claude-proposals/tests/compound_ties.py [short] , and with HEARD=a in front for the worst case, X heard as a full a.
All 42 vowel forms as the link (short = the seven plain ones), against roots, short prefixes and suffixes, infixes, nouns, describers, hollow roots and verbs, pitch kept. Letters as in verb.py."""
import sys
from verb import G,HEARD,dbl,pre,suf,put,end,pitch
import root_family as F
from hollow_middle import hollow
Y=F.Y;C='kgtpn'
G2={**G,('R','ati'):"a'ra'",('L','ati'):"a'la'"}
TIE={('X',''):HEARD,**{k:v for k,v in G2.items() if sys.argv[1:]!=['short'] or k[1]=='shunya'}}
link=lambda q,z,r:q+Y(z)+dbl(r[0])+r[1:]
R=[a+v+b for a in C for v in 'aiu' for b in C];L=[a+v+b+w+c for a in 'kgtn' for v in 'aiu' for b in 'ktpn' for w in 'aiu' for c in 'ktpn']
W={};bad={}
def add(w,*t):
    x=end(w)
    if W.setdefault(x,t)!=t:bad[x]=(W[x],t)
P=[(c+pitch(s,g),(c,k,g)) for c in 'kctp' for k,s in list(G.items())[::3] for g in '123']
H=[(hollow(k[0],s,'123'[i%3],p,k[1],'plain'),(k,p,v,'123'[i%3])) for k in ('gk','tp','kn') for p in 'tk' for i,(v,s) in enumerate(list(G.items())[::4])]
B=[(r,(r,)) for r in R+L]+[(link(q,z,r),(q,k,r)) for k,z in TIE.items() for i,q in enumerate(R+L[::13]) for r in (R+L[::17])[i%3::3]]
B+=[(link(q,z,link(r,y,s)),(q,k,r,j,s)) for k,z in TIE.items() for j,y in list(TIE.items())[::3] for q in R[::13] for r in R[::11] for s in R[::17]]
for n,(w,t) in enumerate(B):
    add(w,t)
    if n%2==0:add(suf(w)+'a',t,'-a')
    if n%5==0:
        for p in ('pa','ka','ti'):add(pre(p,w),p+'-',t)
    for o,k in P[n%53::53]:add(suf(w)+'Y'+Y(o),t,'noun',k);add(Y(o)+suf(w)+'a','describer',k,t)
    if n%4==0:
        for o,k in P[n%59::59]+H[n%29::29]:
            for s,j in P[n%71::71]:add(pre(s,pre(o,w)),'verb',j,k,t)
for r in L[::3]+R:
    for q in R[::4]:
        for i in (1,2):add(put(r[:i],q,r[i:]),'infix',r,i,q)
print(f'links {len(TIE)} | words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:4])
