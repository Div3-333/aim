"""Extra persons after the object, and hollow roots in the person slots (28 December 2026).
Run: python3 language/claude-proposals/tests/extra_slots.py PART JOIN
PART: pitch = persons keep their pitch; flat = every pitch taken away; flatfree = flat, and no prefix begins with a person consonant.
JOIN: plain = hollow root + half-beat u (gakY); nasal = its form before a suffix + half-beat u (ga9kY). Letters as in verb.py.
Hollow root: the first and last consonant of a CVC root, with any of the 40 vowel forms between them. Extra person: consonant + case vowel (not a or u)."""
import collections as C,re,sys
from verb import G,ROW,pre,put,suf,end,pitch
ROW.update({'G':'9','J':'5','D':'n',**dict.fromkeys('wWzZ7','7'),**dict.fromkeys('PB','m'),**dict.fromkeys('0468&','&')})  # the 24 persons, as in gum_row.py
def run(part,how):
    flat=(lambda w:re.sub('[123]','',w)) if part!='pitch' else (lambda w:w)
    W={};bad={}
    def add(w,*t):
        w=flat(end(w))
        if part!='pitch':t=re.sub("'(1|2|3)'","'-'",repr(t))
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    g3=lambda n:'123'[n%3]
    P=[(c+pitch(s,g3(i+j)),('person',c,k,g3(i+j))) for i,c in enumerate('kKgGcCjJtTdDwWzZpPbB0468') for j,(k,s) in enumerate(G.items())]
    SK=['gk','kt','gr','tr','kl','jl','nr','mt','pr','ks','tk','gy','tv','dn','gK','gg','gG','kT','kd','kD']  # last consonant: gK two, gg many, gG all of g-k
    def hollow(a,s,b):
        w=a+s+b
        return (suf(w) if how=='nasal' else w)+'Y'
    H=[(hollow(k[0],pitch(s,g3(j)),k[1]),('hollow',k,v,g3(j))) for k in SK for j,(v,s) in enumerate(G.items())]
    N=[('q'+s,('none',k)) for k,s in G.items()]
    EDGE=[(c+pitch('ar',g),('person',c,('R','vriddhi'),g)) for c in 'gtG0' for g in '123']+[(hollow(k[0],pitch('a',g),k[1]),('hollow',k,('a','shunya'),g)) for k in ('gr','tr') for g in '123']
    TI=[(c+pitch(v,g),('person',c,(v,'shunya'),g)) for c in 'tkD0' for v in ('i','R') for g in '123']
    case=lambda L:[x for x in L if x[1][2][0] in 'iRLEO']
    S=list(dict(P[::11]+H[::9]+EDGE).items());O=list(dict(P[::23]+H[::19]+N[::9]+EDGE[::4]).items())
    X=TI+case(P)[::29]+case(H)[::31]
    J=lambda p,w:pre(p,w)
    PRE=['pa','bu','mi'] if part=='flatfree' else ['pa','ti','ka'];AUX=['','gama']
    for r in ('guk','tisar'):
        stems=[(r,(r,)),(suf(r)+'a',(r,'suffix')),(put(r[:2],'pit',r[2:]),(r,'infix'))]
        for w,t in stems:
            tails=[(J(a,x) if a else x,(a,p)+t) for p in ['']+PRE for x in [J(p,w) if p else w] for a in AUX]
            for y,ty in tails:
                add(y,'no person',ty)
                full=[(y,())]+[(J(x,y),(tx,)) for x,tx in X]+[(J(x,J(z,y)),(tx,tz)) for x,tx in X[::5] for z,tz in X[::7]]
                for q,tq in full:
                    for o,to in O[::3] if tq else O:
                        b=J(o,q)
                        for s,ts in S[::5] if tq else S:add(J(s,b),'verb',ts,to,*tq,ty)
    k=C.defaultdict(list)
    for w,(a,b) in bad.items():k[('hollow' in repr(a))!=('hollow' in repr(b))].append((w,a,b))
    print(part,how,f'| words {len(W):,} | two readings {len(bad):,}')
    for n,l in k.items():print('   ',len(l),'hollow against person' if n else 'other',l[:2])
if __name__=='__main__':run(*sys.argv[1:3])
