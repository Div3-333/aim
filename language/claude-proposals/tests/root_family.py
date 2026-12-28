"""Root families (the founder, 28 December 2026): every stop or nasal of a root may move across its row; the row's idea stays and the element changes.
Run: python3 language/claude-proposals/tests/root_family.py pitch | flat | hollow | count
pitch = whole families in every kind of word; flat = the same with every pitch left out (without describers, which always keep it);
hollow = a hollow root that shows its number on its last consonant, against the members of its family; count = how many roots there are to learn.
Letters as in verb.py; G D B = gh dh bh."""
import collections as C,itertools as I,re,sys
from verb import G,ROW,pre,put,suf,end,pitch,comp
ROW.update({'G':'9','J':'5','D':'n',**dict.fromkeys('wWzZ7','7'),**dict.fromkeys('PB','m'),**dict.fromkeys('0468&','&')})
FAM={'k':'kKgG9','t':'tTdDn','p':'pPbBm'}
Y=lambda s:s+('Y' if s[-1] in 'rl' else '')
def run(part):
    flat=(lambda w:re.sub('[123]','',w)) if part=='flat' else (lambda w:w)
    W={};bad={}
    def add(w,*t):
        w=flat(end(w));t=re.sub("'(1|2|3)'","'-'",repr(t)) if part=='flat' else t
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    P=[(c+pitch(s,'123'[(i+j)%3]),(c,k,'123'[(i+j)%3])) for i,c in enumerate('kKgGcCjJtTdDwWzZpPbB0468') for j,(k,s) in enumerate(G.items())]
    N=[('q'+s,('none',k)) for k,s in G.items()]
    R=[a+v+b for x,y in ('kk','kt','tk','pt') for a in FAM[x] for v in ('u','a') for b in FAM[y]]
    R+=[a+'u'+b+'a'+c for a in FAM['k'] for b in FAM['t'] for c in FAM['k']]
    R+=[a+'a'+b for a in 'rs' for b in FAM['k']]+[a+'a'+b for a in FAM['k'] for b in 'rs']
    print('roots',len(R),'different',len(set(R)))
    for n,r in enumerate(R):
        stems=[(r,(r,)),(suf(r)+'a',(r,'a')),(suf(r)+'ati',(r,'ati'))]+[(put(r[:i],x,r[i:]),(r,i,x)) for i in (1,2) for x in ('pit','gata9','ata')]
        for w,t in stems:
            for f in ('','pa','ka','ti'):
                x=pre(f,w) if f else w;add(x,'word',f,*t)
                for o,ko in P[n%7::61]+N[n%5::9]:
                    y=pre(o,x)
                    for s,ks in P[n%11::53]:add(pre(s,y),'verb',ks,ko,f,*t)
        for f in ('','pa','ka'):
            x=lambda w:pre(f,w) if f else w
            for o,ko in P[n%3::3]:add(x(suf(r)+'Y'+Y(o)),'noun',f,r,ko)
            if part!='flat':
                for o,ko in P[n%5::5]+N:
                    for k,z in list(G.items())[::6]:add(Y(o)+suf(x(r) if 0 else r)+Y(z),'describer',ko,r,k)
        for q in R[n%13::13]:add(comp(r,q),'compound',r,q)
    k=C.defaultdict(list)
    for w,(a,b) in bad.items():k[str(a)[:14]+' = '+str(b)[:14]].append((w,a,b))
    print(part,f'| words {len(W):,} | two readings {len(bad):,}')
    for n,l in list(k.items())[:6]:print('   ',len(l),n,l[:2])
def hollow():
    for name,num in (('number on the last consonant',range(4)),('no number',[0])):
        W=C.defaultdict(set)
        for x,y in I.product(FAM,FAM):
            for a in FAM[x]:
                for i,b in enumerate(FAM[y]):
                    for n in num:
                        if i==4 and n:continue
                        c=FAM[y][n] if i==0 and n else b if n==0 else None
                        if c:W[a,c].add((a,b,n))
        print('hollow roots,',name,'| forms',len(W),'| two readings',sum(len(v)>1 for v in W.values()),next((v for v in W.values() if len(v)>1),''))
def count():
    v=16;print(f'CVC: single forms {43*v*43:,} | families (6 rows + 7 holders + 6 hisses = 19 at each end) {19*v*19:,}')
    print(f'CVCVC: single forms {43*v*42*v*43:,} | families {19*v*18*v*19:,}')
if __name__=='__main__':{'hollow':hollow,'count':count}.get(sys.argv[1],lambda:run(sys.argv[1]))()
