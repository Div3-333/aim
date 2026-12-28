"""Whole roots as a prefix, auxiliary or suffix, joined with the half-beat a (the founder, 28 December 2026): tapX9guk in front, gu9kXttap behind, where a joining X doubles the next consonant as in a compound.
Run: python3 language/claude-proposals/tests/linking_a.py , and with HEARD=a in front for the worst case, X heard as a full a. Add the word full to test a full a before roots that begin with a nasal. Every CVC root of a small alphabet in both places, against short affixes, long roots, infixes, compounds, nouns, describers and verbs. Letters as in verb.py.
A root in front of another root counts as one thing, prefix or auxiliary: the two slots look the same."""
from verb import G,HEARD,comp,dbl,pre,suf,put,end,pitch
import root_family as F,sys
FULL=sys.argv[1:]==['full']   # full = a full a before a root that begins with a nasal
link=lambda q,r:q+('a' if FULL and r[0] in 'nm59' else HEARD)
Y=F.Y;C='kgtpn';V='aiu'
R=[a+v+b for a in C for v in V for b in C];L=[a+v+b+w+c for a in 'kgt' for v in V for b in 'ktp' for w in 'aiu' for c in 'ktp']
behind=lambda r,q:suf(r)+HEARD+dbl(q[0])+q[1:]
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
        add(pre(link(q,r),r),'root in front',q,r)
        add(behind(r,q),'root behind',r,q)
        add(comp(r,q),'compound',r,q)
        for o,k in P[:2]:add(suf(behind(r,q))+'Y'+Y(o),'root behind, noun',r,q,k)
        if len(r)==3:add(pre(link(q,r),suf(r)+'a'),'root in front, suffix -a',q,r)
    for o,k in P:
        add(suf(r)+'Y'+Y(o),'noun',r,k);add(Y(o)+suf(r)+'a','describer',k,r)
    for o,k in P[n%5::11]:
        for s,j in P[n%7::13]:
            add(pre(s,pre(o,r)),'verb',j,k,r);q=R[n%len(R)];add(pre(s,pre(o,pre(link(q,r),r))),'verb, root in front',j,k,q,r)
            add(pre(s,pre(o,behind(r,q))),'verb, root behind',j,k,r,q)
print(f'words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:2],'| not compound against root in front:',sum({a[0].split(',')[0],b[0].split(',')[0]}!={'compound','root in front'} for a,b in bad.values()),'| second root not in a nasal:',sum(b[-1][0] not in 'nm' for a,b in bad.values()))
