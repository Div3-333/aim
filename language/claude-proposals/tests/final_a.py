"""The half-beat a (28 December 2026): it closes a word and joins two roots, and a consonant beside it is doubled.
Every root of a small alphabet: bare, reduplicated, with suffixes, prefixes and infixes, and in compounds.
Run: python3 language/claude-proposals/tests/final_a.py      (HEARD=a in front: the half-beat a is heard as a full a). Letters as in verb.py."""
import collections as C,itertools as T
from verb import HEARD,comp,end,pre,put,suf
CON,V='kgtnr9','ai'
R=[a+v+b for a,v,b in T.product(CON,V,CON)];L=[a+v+b+w+c for a,v,b,w,c in T.product('ktn','ai','tnr','ai','ktn')]
W={};bad={}
def add(w,*t):
    w=end(w)
    if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
SUF=('a','i','ati');PRE=('ka','ti','na','tapa','nana')
def forms(r):
    yield r,('bare',r)
    for z in SUF:yield suf(r)+z,('suffix',r,z)
for r in R+L:
    for w,t in forms(r):
        add(w,*t)
        for p in PRE:add(pre(p,w),'prefix',p,*t)
    if r[:2]!=r[2:4]:
        for z in SUF[:2]:add(r[:2]+suf(r)+z,'no person',r,z)
    for n in range(1,len(r)):
        for x in ('tak','ata','nan'):
            for w,t in forms(put(r[:n],x,r[n:])):add(w,'infix',n,x,*t)
for r in R+L[::3]:
    for q in R+L[::5]:
        for w,t in forms(q):add(comp(r,w),'compound',r,*t)
# kat reduplicated, and a root built as kakat, are the same word by rule, so they are not counted
bad={w:k for w,k in bad.items() if not('no person' in (k[0][0],k[1][0]) and 'suffix' in (k[0][0],k[1][0]))}
k=C.defaultdict(list)
for w,(a,b) in bad.items():k[a[0]+' = '+b[0]].append((w,a,b))
print('half-beat a heard as',HEARD,f'| words {len(W):,} | two readings {len(bad):,}')
for n,l in k.items():print('   ',len(l),n,l[:2])
