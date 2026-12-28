"""The front prefixes as one machine: a deep consonant x 7 vowels x every grade (28 December 2026).
Run: python3 language/claude-proposals/tests/front_machine.py plain | nasal     (HEARD=a in front: the half-beat a is heard as a full a)
plain = the prefix stands straight before the word, as not and the four sounds did at first; nasal = it is joined with the nasal, as every other piece in front of a root.
Every prefix stands before verbs, forms without a person, describers, nouns, and roots with and without a suffix; and every prefix before every other one. Letters as in person_rows_full.py, and H = the visarga."""
import sys
import verb as V
import person_rows_full as T
from verb import end,pitch,pre,put,suf
def run(join):
    F=dict(V.G);F['R','ati'],F['L','ati']="a'ra'","a'la'";F['i','ati'],F['u','ati']="a'qi'","a'qu'"
    Y=lambda w:w+('Y' if w[-1] in 'rl' else '')
    front=(lambda p,w:pre(p,w)) if join=='nasal' else (lambda p,w:Y(p)+w)
    P=[(c+pitch(s,g),(c,k,g)) for c in T.PERSON for k,s in F.items() for g in '123'];N=[('q'+s,('none',k)) for k,s in F.items()]
    X=[(c+s,(c,k)) for c in 'AhQxf!H' for k,s in F.items()]
    tails=[]
    for r in ('guk','Zatip','tis'):
        tails+=[(r,(r,)),(suf(r)+'a',(r,'suffix')),(pre('pu',r),('prefix',r)),(pre('pawa',r),('auxiliary',r)),(put(r[:2],'aZa',r[2:]),(r,'infix'))]
        for s,ts in P[::41]:
            tails.append((suf(r)+'Y'+s,('noun',r,ts)))
            for o,to in P[::301]+N[::9]:tails.append((pre(s,pre(o,r)),('verb',ts,to,r)))
        for q,tq in N+P[::53]:
            for z in ('a','i',"a'qa",'u'):tails.append((Y(q)+suf(r)+z,('describer',tq,r,z)))
    W={};bad={}
    def add(w,*t):
        w=end(w)
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    for w,t in tails:
        add(w,'no prefix',t)
        for x,tx in X:add(front(x,w),tx,t)
    few=tails[:5]+tails[5::len(tails)//5]
    for x,tx in X:
        for y,ty in X:
            for w,t in few:add(front(x,front(y,w)),tx,ty,t)
    print(join,'| half-beat a heard as',V.HEARD,f'| prefixes {len(X)} | words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:2])
if __name__=='__main__':run(sys.argv[1])
