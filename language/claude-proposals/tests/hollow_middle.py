"""Hollow roots with the person in the middle (the founder, 28 December 2026): C + vowel + person consonant + the same vowel + C, so g-k with t is gatak.
Run: python3 language/claude-proposals/tests/hollow_middle.py pitch|flat nasal|plain
pitch = pitches kept (on the first vowel only); flat = every pitch left out. nasal = joined as a noun is (gata9kY-); plain = without the nasal (gatakY-), the rule since later that day.
Whole families of g-k, all 24 persons in the middle, all 42 vowel forms; against verbs, describers and nouns, with the long roots that look the same (gatak, gutuk). Letters as in verb.py and root_family.py."""
import re,sys
from verb import G,pre,put,suf,end,pitch
import root_family as F
PER='kKgGcCjJtTdDwWzZpPbB0468';Y=F.Y
G={**G,('R','ati'):"a'ra'",('L','ati'):"a'la'"}
def hollow(a,s,g,p,b,how):
    w=a+Y(pitch(s,g))+p+s+b
    return (suf(w) if how=='nasal' else w)+'Y'
def run(part,how):
    flat=(lambda w:re.sub('[123]','',w)) if part=='flat' else (lambda w:w)
    W={};bad={}
    def add(w,*t):
        w=flat(end(w));t=re.sub("'(1|2|3)'","'-'",repr(t)) if part=='flat' else t
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    g3=lambda n:'123'[n%3]
    SK=[a+b for a in F.FAM['k'] for b in F.FAM['k']]+['gt','tr','gr','kl','ts','sk','tt','rk','ty']
    H=[(hollow(k[0],s,g3(i+j+m),p,k[1],how),('hollow',k,p,v,g3(i+j+m))) for i,k in enumerate(SK) for m,p in enumerate(PER) for j,(v,s) in enumerate(G.items())]
    print('hollow forms',len(H),'different',len({flat(h) for h,_ in H}))
    P=[(c+pitch(s,g3(i+j)),('person',c,k,g3(i+j))) for i,c in enumerate(PER) for j,(k,s) in enumerate(G.items())];N=[('q'+s,('none',k)) for k,s in G.items()]
    case=lambda L:[x for x in L if x[1][-2][0] in 'iRLEO']
    for n,r in enumerate(('guk','tak','gatak','gutuk','tikak')):
        for w,t in [(r,(r,)),(suf(r)+'a',(r,'a')),(suf(r)+'ati',(r,'ati')),(put(r[:2],'pit',r[2:]),(r,'infix'))]:
            for f in ('','pa','gata','ka'):
                x=pre(f,w) if f else w;add(x,'word',f,*t)
                for o,ko in P[n::41]+N[::7]+H[n::997]:
                    y=pre(o,x)
                    for s,ks in H[n%7::53]+P[n::37]:add(pre(s,y),'verb',ks,ko,f,*t)
                    for e,ke in case(H)[n::1999]+case(P)[::97]:
                        z=pre(o,pre(e,x))
                        for s,ks in H[n%5::1201]+P[::211]:add(pre(s,z),'verb',ks,ko,ke,f,*t)
        for o,ko in P:
            add(suf(r)+'Y'+Y(o),'noun',r,ko)
            if part!='flat':
                for k,z in G.items():add(Y(o)+suf(r)+Y(z),'describer',ko,r,k)
    print(part,how,f'| words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:3])
if __name__=='__main__':run(*sys.argv[1:3])
