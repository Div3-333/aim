"""Whole roots as a prefix, auxiliary or suffix, joined with a linking a (proposed, 28 December 2026).
Run: python3 language/claude-proposals/tests/linking_a.py . Every CVC root of a small alphabet in both places, against short affixes, long roots, infixes, compounds, nouns, describers and verbs. Letters as in verb.py.
A root in front of another root counts as one thing, prefix or auxiliary: the two slots look the same."""
from verb import G,pre,suf,put,end,pitch
import root_family as F
Y=F.Y;C='kgtpn';V='aiu'
R=[a+v+b for a in C for v in V for b in C];L=[a+v+b+w+c for a in 'kgt' for v in V for b in 'ktp' for w in 'aiu' for c in 'ktp']
W={};bad={}
def add(w,*t):
    x=end(w)
    if W.setdefault(x,t)!=t:bad[x]=(W[x],t)
P=[(c+pitch(s,g),(c,k,g)) for c in 'kctp' for k,s in list(G.items())[::3] for g in '123']
for n,r in enumerate(R+L):
    add(r,'root',r);add(suf(r)+'a','suffix -a',r);add(suf(r)+'ati','suffix -ati',r)
    for p in ('pa','ka','ti','gu'):
        add(pre(p,r),'prefix',p,r);add(pre(p,suf(r)+'a'),'prefix, suffix -a',p,r)
    for q in R:
        add(pre(q+'a',r),'root in front',q,r)
        add(suf(r)+'a'+q+'a','root behind',r,q)
        if len(r)==3:add(pre(q+'a',suf(r)+'a'),'root in front, suffix -a',q,r)
    for o,k in P:
        add(suf(r)+'Y'+Y(o),'noun',r,k);add(Y(o)+suf(r)+'a','describer',k,r)
    for o,k in P[n%5::11]:
        for s,j in P[n%7::13]:
            add(pre(s,pre(o,r)),'verb',j,k,r);q=R[n%len(R)];add(pre(s,pre(o,pre(q+'a',r))),'verb, root in front',j,k,q,r)
            add(pre(s,pre(o,suf(r)+'a'+q+'a')),'verb, root behind',j,k,r,q)
print(f'words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:4])
