"""Passive with a named doer, and a second joining sound (28 December 2026).
Run: python3 language/claude-proposals/tests/joiner.py doer | breath
doer = passives with every person as the doer, with and without an extra person ("with it", "with fire"), against active verbs and other passives;
breath = the same verbs with h-dot in place of the nasal after the subject or after the object, against every verb with the nasal, and against the feeling prefix.
Letters as in person_rows_full.py; x S 8 s f = the breath before the k, c, curled t, t and p rows."""
import sys
import verb as V
from verb import end,pitch,pre,suf
import person_rows_full as B
F=dict(V.G);F['R','ati'],F['L','ati']="a'ra'","a'la'";F['i','ati'],F['u','ati']="a'qi'","a'qu'"
P=[(c+pitch(s,g),(c,k,g)) for c in B.PERSON for k,s in F.items() for g in '123'];N=[('q'+s,('none',k)) for k,s in F.items()]
HISS={**dict.fromkeys('kK','x'),**dict.fromkeys('cC','S'),**dict.fromkeys('wW','8'),**dict.fromkeys('tT','s'),**dict.fromkeys('pP','f')}
def breath(p,w):                                              # the founder's rules for h-dot
    if w[0] in HISS:return p+HISS[w[0]]+w
    b=p.rstrip('123');t=p[len(b):]
    if b.endswith("a'"):return p+w
    if b.endswith('a'):return b[:-1]+'o'+t+w
    return p+'r'+w
W={};bad={}
def add(w,*t):
    w=end(w)
    if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
def extras():
    yield '',()
    for v in 'iRLEO':
        for g in '123':
            yield 'nD'+pitch(F[v,'shunya'],g),('it',v,g)
            yield suf('p'+pitch(F[v,'shunya'],g)+'k')+'Y',('fire',v,g)
def run(part):
    X=list(extras());R=['guk','kat','puwak']
    if part=='doer':
        for r in R:
            for x,tx in X:
                b=pre(x,r) if x else r
                for o,to in (P+N if not x else P[::7]+N):
                    y=pre(o,b)
                    for s,ts in P[::3 if not x else 23]:add(pre(s,y),ts,to,tx,r)
    else:
        S=P[::5]+N;O=P[::17]+N
        for r in R:
            for o,to in O:
                yn=pre(o,r);yb=breath(o,r)
                for s,ts in S:
                    add(pre(s,yn),'nasal','nasal',ts,to,r);add(breath(s,yn),'breath','nasal',ts,to,r);add(pre(s,yb),'nasal','breath',ts,to,r)
        for k,s in F.items():                                 # feels: vowel + h-dot, in front of a whole verb
            for r in R:
                for o,to in O:
                    add(breath(s,pre(o,r)),'feels',k,to,r)
                    for q,tq in P[::97]:add(breath(s,pre(q,pre(o,r))),'feels',k,tq,to,r)
    kinds={}
    for w,(a,b) in bad.items():kinds.setdefault((a[0] if part=='breath' else '',b[0] if part=='breath' else ''),[]).append((w,a,b))
    living=sum(not any(isinstance(x,tuple) and x[0] in ('9G','5J','nD','7Z','mB') for x in a+b) for a,b in bad.values())
    print(part,f'| words {len(W):,} | two readings {len(bad):,} | of these with no not-living person: {living:,}')
    for k,l in kinds.items():print('  ',k,len(l),l[:2])
if __name__=='__main__':run(sys.argv[1])
