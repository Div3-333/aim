"""Willing (28 December 2026): h + vowel (this h is the tight one, h with a bar; q is the plain h), in the subject's place and always raised; then the person who should act; then, if there is one, the thing it is done to.
Run: python3 language/claude-proposals/tests/moods.py      (HEARD=a in front: the half-beat a is heard as a full a). Letters as in verb.py.
Every one of the 40 vowel forms on h, 27 persons x 40 vowel forms after it, against ordinary verbs, words without a person, describers, nouns, and prefixes that look like persons."""
from verb import G,HEARD,NOBODY,PEOPLE,end,pitch,pre,put,suf
W={};bad={}
def add(w,*t):
    w=end(w)
    if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
H=[('h'+s,k) for k,s in G.items()]
THING=[(c+pitch(G['u',g],p),(c,g,p)) for c in 'kKgcCjtTd' for g in ('shunya','guna','vriddhi') for p in '123']      # the case vowel u, as in a noun
for r in ('guk','nak','tis','gutak'):
    for w,t in ((r,'bare'),(suf(r)+'a','suffix'),(put(r[:2],'pit',r[2:]),'infix')):
        for p in ('','ti','tu','pa'):
            x=pre(p,w) if p else w
            for a in ('','gama'):
                y=pre(a,x) if a else x;k=(a,p,r,t)
                add(y,'no verb',k)
                for o in PEOPLE[::7]:
                    for h,m in H[::1 if not(a or p) else 9]:add(pre(h,pre(o,y)),'willing',m,o,k)
                for o in PEOPLE[::31]:
                    for q,kq in THING[::4]:
                        for h,m in H[::6]:add(pre(h,pre(o,pre(q,y))),'willing',m,o,kq,k)
                for o in PEOPLE[::37]+NOBODY[::7]:
                    for s in PEOPLE[::23]:add(pre(s,pre(o,y)),'verb',s,o,k)
        if t=='suffix':
            add(r[:2]+w,'no person',r)
            for o in PEOPLE:add(o+('Y' if o[-1] in 'rl' else '')+w,'describer',o,r)
    for o in PEOPLE:add(suf(r)+'Y'+o+('Y' if o[-1] in 'rl' else ''),'noun',r,o)
print('half-beat a heard as',HEARD,f'| words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:3])
