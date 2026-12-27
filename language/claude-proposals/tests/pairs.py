"""Vowel pairs: every person form with every last vowel in a participle, and every subject form with every object form in a verb (28 December 2026).
Run: python3 language/claude-proposals/tests/pairs.py describers | verbs     Letters as in verb.py."""
import sys
from verb import G,pre,put,suf,end,pitch,comp
F=dict(G);F['R','ati']="a'ra'";F['L','ati']="a'la'"          # all 42 forms: 7 vowels x 6 grades
Y=lambda w:w+('Y' if w[-1] in 'rl' else '')
P=[(c+pitch(s,g),(c,k,g)) for c in 'kKgcCjtTd' for k,s in F.items() for g in '123'];N=[('q'+s,('none',k)) for k,s in F.items()]
def run(part):
    W={};bad={}
    def add(w,*t):
        w=end(w)
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    if part=='verbs':
        for o,to in P[::4]+N:
            y=pre(o,'guk')
            for s,ts in P:add(pre(s,y),ts,to)
    else:
        for r in ('guk','kat','tis','gar','kan','takat','gutak'):
            add(r,'root',r)
            for z,tz in ((s,k) for k,s in F.items()):
                add(suf(r)+z,'suffix',r,tz);add(r[:2]+suf(r)+z,'no person',r,tz)
                for p in ('pa','ta','ka'):add(pre(p,suf(r)+z),'prefix + suffix',p,r,tz)
                for q,tq in P:add(Y(q)+suf(r)+z,'describer',tq,r,tz)
            for q,tq in P:add(suf(r)+'Y'+q,'noun',r,tq)
            for q,tq in P[::9]:
                for o,to in P[::31]+N:add(pre(q,pre(o,r)),'verb',tq,to,r)
    print(f'{part}: {len(F)} forms, words {len(W):,}, two readings {len(bad):,}',list(bad.items())[:3])
if __name__=='__main__':run(sys.argv[1])
