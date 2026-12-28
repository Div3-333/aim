"""Vowel pairs: every person form with every last vowel in a participle, and every subject form with every object form in a verb (28 December 2026).
Run: python3 language/claude-proposals/tests/pairs.py describers | verbs | empty | noperson | noperson-free     Letters as in verb.py.
empty = forms without a person with h in the person's place (the rule since 28 December 2026), against everything else.
noperson = the form before it: a copied syllable, with one vowel (the subject's), two (subject, glide, object) or three (two grades of the subject, then the object).
noperson-free = the same, but two vowels may also be two grades of the subject: shows why the last vowel must always be the object's."""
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
    elif part=='empty':
        for r in ('guk','kat','tis','gar','kan','takat','kakat','gutak'):
            add(r,'root',r)
            for z,tz in ((s,k) for k,s in F.items()):
                add(suf(r)+z,'suffix',r,tz)
                for p in ('pa','ta','ka'):add(pre(p,suf(r)+z),'prefix + suffix',p,r,tz)
                for q,tq in N:
                    add(Y(q)+suf(r)+z,'no person',tq,r,tz)
                    for p in ('pa','gama'):add(pre(p,Y(q)+suf(r)+z),'front + no person',p,tq,r,tz)
                for q,tq in P[::5]:add(Y(q)+suf(r)+z,'describer',tq,r,tz)
            for q,tq in P[::3]:add(suf(r)+'Y'+q,'noun',r,tq)
            for q,tq in P[::9]:
                for o,to in P[::31]+N:add(pre(q,pre(o,r)),'verb',tq,to,r);add(pre(q,pre(o,suf(r)+'a')),'verb + suffix',tq,to,r)
    elif part.startswith('noperson'):
        g=lambda v:{'a':'y','i':'y','E':'y','u':'w','O':'w','R':'r','L':'l'}[v]
        one=[(s,(k,)) for k,s in F.items()]
        stack=[(s+g(k[0])+F[k[0],m],(k,(k[0],m))) for k,s in F.items() for m in [x[1] for x in F if x[0]==k[0]] if 'shunya' not in (k[1],m) and m!=k[1]]
        for r in ('guk','kat','tis','gar','takat'):
            q=r[:2]+suf(r)
            for s,ts in one+(stack if part.endswith('free') else []):add(q+s,'no person',r,ts,None)
            for s,ts in one+stack:
                for o,to in one:add(q+s+g(ts[0][0])+o,'no person',r,ts,to)
            for s,ts in one+stack:
                add(suf(r)+s,'suffix',r,ts)
                for d,td in P[::7]:add(Y(d)+suf(r)+s,'describer',td,r,ts)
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
