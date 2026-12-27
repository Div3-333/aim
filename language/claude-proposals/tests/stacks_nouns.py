"""Two grades on one vowel, joined by its glide, and nouns with a person as their suffix (28 December 2026).
Run: python3 language/claude-proposals/tests/stacks_nouns.py PART   (PART: verbs, describers, nouns, or without pitch: plain = verbs and nouns, plaindescribers = describers too). Letters as in verb.py.
Stack: the same vowel in two different grades, joined by its own glide: y for a, i, short e; v for u, short o; r and l for the vowels r and l.
Noun: root with its nasal + half-beat u + person (consonant, vowel, pitch). The vowels r and l also get an ati here: a'ra', a'la'."""
import collections as C,sys
from verb import G,pre,put,suf,end,pitch,comp
GL=dict(zip('aiuEORL','yyvyvrl'));F=dict(G);F['R','ati'],F['L','ati']="a'ra'","a'la'"
ONE={(v,g):s for (v,g),s in F.items()}
TWO={(v,g,h):s+GL[v]+t for (v,g),s in F.items() for (w,h),t in F.items() if v==w and g!=h and 'shunya' not in (g,h)}
ALL={**ONE,**TWO};Y=lambda s:s+('Y' if s[-1] in 'rl' else '')
def run(part):
    W={};bad={}
    def add(w,*t):
        w=end(w)
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    P=[(c+pitch(s,g),(c,g)+k) for c in 'kKgcCjtTd' for k,s in ALL.items() for g in '123'];N=[('q'+s,('none',)+k) for k,s in ALL.items()]
    print('vowel forms',len(ALL),'different',len(set(ALL.values())),'| persons',len(P),'different',len({p for p,_ in P}))
    if part.startswith('plain'):
        Q=[(c+s,(c,)+k) for c in 'kKgcCjtTd' for k,s in ALL.items()];R=['guk','kat','tis','takat','jakat','ratis']
        for r in R:
            for f in ('','pa','ka'):
                x=lambda w:pre(f,w) if f else w
                add(x(r),'bare',f,r)
                for k,z in ONE.items():add(x(suf(r)+Y(z)),'suffix',f,r,k);add(x(r[:2]+suf(r)+Y(z)),'no person',f,r,k)
                for o,ko in Q:add(x(suf(r)+'Y'+Y(o)),'noun',f,r,ko)
                for c in 'kKgcCjtTd':
                    for g in ('','1','2','3'):add(x(suf(r)+'Y'+c+'Y'+g),'noun without case',f,r,c,g);add(x(suf(r)+'Y'+c+'I'+g),'calling',f,r,c,g)
                for i in (1,2):
                    for y in ('pit','ata'):add(x(put(r[:i],y,r[i:])),'infix',f,r,i,y);add(x(suf(put(r[:i],y,r[i:]))+'YtY'),'noun without case',f,r,i,y)
            for o,ko in Q[::3]+N:
                for s,ks in Q[1::13]:add(pre(s,pre(o,r)),'verb',ks,ko,r)
            for o,ko in (Q if part=='plaindescribers' else P[::9]):
                for z in ('a','i','u'):add(Y(o)+suf(r)+z,'describer',ko,r,z)
            for q in R:
                add(comp(r,q),'compound',r,q)
                for c in 'ktd':add(comp(r,suf(q))+'Y'+c+'Y','compound noun without case',r,q,c)
    if part=='verbs':
        for r in ('guk','ratis'):
            for o,ko in P[::11]+N:
                y=pre(o,r)
                for s,ks in P[3::17]:add(pre(s,y),'verb',ks,ko,r)
            for s,ks in P:add(pre(s,pre('qu',r)),'verb',ks,('none','u','shunya'),r)
    R=['guk','kat','tis','gar','nak','takat','jakat','ratis','yavat']
    if part in('describers','nouns'):
        for r in R:
            for f in ('','pa','ka'):
                x=lambda w:pre(f,w) if f else w
                add(x(r),'bare',f,r)
                for k,z in ALL.items():add(x(suf(r)+Y(z)),'suffix',f,r,k);add(x(r[:2]+suf(r)+Y(z)),'no person',f,r,k)
                for i in (1,2):add(x(put(r[:i],'pit',r[i:])),'infix',f,r,i)
        for r in R:
            for q in R:add(comp(r,q),'compound',r,q)
            for o,ko in P[::97]:
                for s,ks in P[5::89]:add(pre(s,pre(o,r)),'verb',ks,ko,r)
    if part=='describers':
        for r in R:
            for o,ko in P[::3]:
                for k,z in list(ALL.items())[::9]:add(Y(o)+suf(r)+Y(z),'describer',ko,r,k)
    if part=='nouns':
        for r in R:
            for f in ('','pa','ka'):
                for o,ko in P:
                    w=suf(r)+'Y'+Y(o);add(pre(f,w) if f else w,'noun',f,r,ko)
            for c in 'kKgcCjtTd':
                for k,z in ALL.items():
                    for f in ('','pa','ka'):w=suf(r)+'Y'+c+Y(z);add(pre(f,w) if f else w,'noun, no pitch',f,r,c,k)
            for q in R[:4]:
                for c in 'kKgcCjtTd':
                    for k,z in ALL.items():add(comp(r,suf(q))+'Y'+c+Y(z),'compound noun, no pitch',r,q,c,k)
                for o,ko in P[::7]:add(comp(r,suf(q))+'Y'+Y(o),'compound noun',r,q,ko)
            for o,ko in P[::7]:
                for z in ('a','i'):add(Y(o)+suf(r)+z,'describer',ko,r,z)
    k=C.defaultdict(list)
    for w,(a,b) in bad.items():k[' = '.join(sorted({a[0],b[0]}))].append((w,a,b))
    print(part,f'| words {len(W):,} | two readings {len(bad):,}');[print('   ',len(l),n,l[:2]) for n,l in sorted(k.items(),key=lambda z:-len(z[1]))[:6]]
if __name__=='__main__':
    for p in sys.argv[1:] or ('verbs','describers','nouns','plain','plaindescribers'):run(p)
