"""Endings on endings (28 December 2026): v + a vowel in any grade, added to a word that already has an ending. v is never in a root.
Run: python3 language/claude-proposals/tests/recursive_v.py     (HEARD=a in front: the half-beat a is heard as a full a; FLAT=1: every pitch left out)
Nouns, describers, forms without a person and suffixed roots, each with no, one or two further endings, against each other and against verbs, prefixes and infixes. Letters as in person_rows_full.py."""
import os,re
import verb as V
import person_rows_full as T
from verb import end,pitch,pre,put,suf
F=dict(V.G);F['R','ati'],F['L','ati']="a'ra'","a'la'";F['i','ati'],F['u','ati']="a'qi'","a'qu'"
FLAT=os.environ.get('FLAT');Y=lambda w:w+('Y' if w[-1] in 'rl' else '')
def run():
    W={};bad={}
    def add(w,*t):
        w=end(w)
        if FLAT:w=re.sub('[123]','',w)
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    P=[(c+pitch(s,g),(c,k,'' if FLAT else g)) for c in T.PERSON for k,s in F.items() for g in '123'];N=[('q'+s,('none',k)) for k,s in F.items()]
    base=[]
    for r in ('guk','tis','Zatip','rag'):
        base+=[(suf(r)+'Y'+s,('noun',r,t)) for s,t in P[::5]]+[(suf(r)+'Y'+c+x,('noun',r,c,x)) for c in 'tTd' for x in 'YI']
        base+=[(Y(q)+suf(r)+z,('describer',tq,r,tz)) for q,tq in P[::43]+N for tz,z in F.items()]
        base+=[(pre(p,suf(r)+z) if p else suf(r)+z,('suffix',p,r,tz)) for p in ('','sa','ka') for tz,z in F.items()]
        add(r,'root',r);add(put(r[:2],'aZa',r[2:]),'infix',r)
        for s,ts in P[::31]:
            for o,to in P[::37]+N[::5]:add(pre(s,pre(o,r)),'verb',ts,to,r)
    E=[(k,'v'+s) for k,s in F.items()]+[('no case','vY'),('call','vI')]
    for n,(w,t) in enumerate(base):
        add(w,*t)
        for k,e in E:
            add(Y(w)+e,*t,k)
            if n%9==0:
                for k2,e2 in E:add(Y(Y(w)+e)+e2,*t,k,k2)
    print('half-beat a heard as',V.HEARD,'| pitch',not FLAT,f'| words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:3])
run()
