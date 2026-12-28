"""*Not* and *asks* in front of a pronoun or a noun, against the same in front of a verb, a describer or a bare root (28 December 2026).
Run: python3 language/claude-proposals/tests/not_words.py . Letters as in verb.py and root_family.py; A = ayin."""
from verb import G,pre,suf,end,pitch
import root_family as F
PER='kKgGcCjJtTdDwWzZpPbB0468';Y=F.Y;W={};bad={};n=0
def add(w,*t):
    for f in ('','Aa','qa'):                      # q stands for h in verb.py, so the asking prefix is written Q
        x=end(pre(f.replace('q','Q'),w) if f else w)
        if W.setdefault(x,(f,t))!=(f,t):bad[x]=(W[x],(f,t))
P=[(c+pitch(s,g),(c,k,g)) for c in PER for k,s in G.items() for g in '123']
R=['guk','kat','pap','tak','kan','gatak','papat']
for p,k in P:
    for side in 'kctwp0':add(Y(p)+side,'pronoun',k,side)
for r in R:
    add(r,'root',r)
    for p,k in P:add(suf(r)+'Y'+Y(p),'noun',r,k)
    for p,k in P[::3]:
        for v in ('a','u'):add(Y(p)+suf(r)+v,'describer',k,r,v)
    for i,(o,ko) in enumerate(P[::17]+[('qu',('none',))]):
        for s,ks in P[i%19::19]:add(pre(s,pre(o,r)),'verb',ks,ko,r)
print(f'words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:3])
