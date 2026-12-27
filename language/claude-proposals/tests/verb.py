"""The whole verb (the founder's system, 28 December 2026): (not)-subject-object-(aux)-(prefix)-root-(suffix), and forms without a person.
Run: python3 language/claude-proposals/tests/verb.py PART   (PART: people = every subject with every object; slots = all slots, with fewer people;
anysuffix, vowelsuffix = slots again, with suffixes of any shape, or only ones that end in a vowel;
nasals = vowelsuffix with roots and infixes that have a nasal alone in the middle)
Letters: K C T = kh ch th; 9 5 n m M = the nasal before the k, c, t, p row and before the rest; ' = long; R L = the vowels r and l; E O = short e and o, e o = one beat;
q = plain h, an empty place (it was the glottal stop until 28 December 2026); A = ayin; I Y = half-beat i and u; 1 2 3 = long fall, fall and low pitch (masculine, feminine, neuter), written after the first vowel;
every other vowel is raised and not marked. The part describers = participles against every other kind of word; describers-flat = the same with the pitches taken away;
lastvowel = describers with all 40 vowel forms at the end."""
import collections as C,os,re,sys
HEARD=os.environ.get('HEARD','X')   # X = the half-beat a, heard as itself; HEARD=a tests the worst case, where it is heard as a full a
def grades():
    G={}
    for v,(s,l) in {'a':("a","a'"),'i':("i","i'"),'u':("u","u'"),'E':('E','e'),'O':('O','o'),'R':('R',"R'"),'L':('L',"L'")}.items():
        j='q' if v in 'aEO' else '';G[v,'shunya'],G[v,'guna']=s,l
        if v in 'RL':G[v,'vriddhi'],G[v,'adhika']='a'+v.lower(),"a'"+v.lower();G[v,'adhika, turned']=v.lower()+"a'";continue
        G[v,'vriddhi'],G[v,'adhika'],G[v,'adhika, turned'],G[v,'ati']='a'+j+s,"a'"+j+s,'a'+j+l,"a'"+j+l
    return G
G=grades();VOW="aiuRLEOeoIYX'123";isv=lambda c:c in VOW
ROW={**dict.fromkeys('kKg9','9'),**dict.fromkeys('cCj5','5'),**dict.fromkeys('tTdn','n'),**dict.fromkeys('pbm','m')}
nas=lambda c:ROW.get(c,'M')
pre=lambda p,w:p+('Y' if p[-1] in 'rl' else '')+nas(w[0])+w
pitch=lambda s,g:re.sub(r"([aiuRLEOeo]'?)",lambda m:m[1]+g,s,count=1)
PEOPLE=[c+pitch(s,g) for c in 'kKgcCjtTd' for s in G.values() for g in '123'];NOBODY=['q'+s for s in G.values()]
suf=lambda w:w+'n' if w[-1] in 'srlv' else w[:-1]+nas(w[-1])+w[-1]             # guk, gu9k-; tis, tisn-
def put(a,x,b):return a+('y' if isv(a[-1]) else 'I')+x+('y' if isv(b[0]) else 'I')+b if not isv(x[0]) else a+('q' if isv(a[-1]) else 'y')+x+('q' if isv(b[0]) else 'y')+b
dbl=lambda c:c.lower()+c                                                          # K = kh doubles as kkh
comp=lambda r,q:r+HEARD+dbl(q[0])+q[1:]                                            # tap + guk = tapXgguk
def end(w):                                                                       # guk = gukX; heavy: gu'k = gu'kkX, guytapIk = guytapIkkX
    w=re.sub('([rl])Y$',r'\1',w)
    if isv(w[-1]):return w
    return (w[:-1]+dbl(w[-1]) if heavy(w) else w)+HEARD
def heavy(w):                                                                     # long or joined vowel, half-beat vowel, or a glide before the last consonant
    return bool(re.search(f"('|a[iu]|[IYEO]|y)[^{VOW}]$",re.sub('[123]','',w)))
def run(part):
    W={};bad={}
    def add(w,*t):
        w=end(w)
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    if part=='people':
        print('subject forms',len(PEOPLE),'different',len(set(PEOPLE)))
        for o in PEOPLE+NOBODY:
            y=pre(o,'guk')
            for s in PEOPLE:add(pre(s,y),s,o)
    elif part.startswith('describers') or part=='lastvowel':
        flat=(lambda w:re.sub('[123]','',w)) if part.endswith('flat') else (lambda w:w)
        V=[g+('Y' if g[-1] in 'rl' else '') for g in G.values()];Z=V if part=='lastvowel' else V[::5]+['i','u']+V[-9:];R=['guk','kat','tis','gar','takat','jakat'] if part=='lastvowel' else ['guk','kat','tis','nak','gar','takat','jakat','kagat','gutak','ta9uk']
        join=lambda f,w:f+('Y' if f[-1] in 'rl' else '')+w
        def front(w):
            for a in ('','gama'):
                for p in ('','pa','ta'):
                    x=pre(p,w) if p else w
                    yield (pre(a,x) if a else x),(a,p)
        for r in R:
            for w,t in [(r,(r,))]+[(put(r[:n],x,r[n:]),(r,n,x)) for n in (1,2) for x in ('pit','ata')]:
                for z in Z:
                    for x,f in front(suf(w)+z):add(flat(x),'word with a suffix',f,*t,z)
                    if len(t)==1:
                        for x,f in front(r[:2]+suf(r)+z):add(flat(x),'no person',f,r,z)
                    for o in PEOPLE[::23]+PEOPLE[:6]+NOBODY[::6]:
                        for x,f in front(join(o,suf(w)+z)):
                            add(flat(x),'participle',f,o,*t,z)
                            if len(t)==1 and z in V[:2]:add(flat('Aa'+x),'not','participle',f,o,*t,z)
            for o in PEOPLE[::83]+NOBODY[::9]:
                for q in PEOPLE[::29]:add(flat(pre(q,pre(o,r))),'verb',q,o,r);add(flat(pre(q,pre(o,suf(r)+'a'))),'verb',q,o,r,'a')
    else:
        roots=['guk','kat','tis','gutak','kukat','tatis','nak']+(['pak','gug','pis','tisat','pakit'] if 'suffix' in part else ['pak','gumat','mat','tinak','ku9as','ta5is','pamun','namit'] if part=='nasals' else []);roots=[r for r in roots if len(r)==3 or r[:2]!=r[2:4]];Z=('a','at','ik') if part=='anysuffix' else ('a','ati');AUX=['','gama','tasa'];PRE=['','pa','ti'];S=PEOPLE[::41 if part not in('anysuffix','vowelsuffix','nasals') else 83];O=PEOPLE[5::67 if part not in('anysuffix','vowelsuffix','nasals') else 151]+NOBODY[::9]
        def stems(r,redup=False):
            yield r,(r,)
            yield from ((suf(r)+z,(r,'suffix',z)) for z in Z)
            if not redup:yield put(r[:1],'pit',r[1:]),(r,'infix 1');yield put(r[:2],'ata',r[2:]),(r,'infix 2');yield suf(put(r[:2],'pit',r[2:]))+Z[1],(r,'infix 2','suffix')
            if not redup and part=='nasals':
                for x in ('nit','anu','tamis'):
                    for n in range(1,len(r)):yield put(r[:n],x,r[n:]),(r,'infix',n,x)
        def front(w):
            for a in AUX:
                for p in PRE:
                    x=pre(p,w) if p else w
                    yield (pre(a,x) if a else x),(a,p)
        for r in roots:
            for w,t in stems(r):
                for x,f in front(w):
                    if not(f[0] or f[1]):add(x,'bare word',*t)
                    elif not(f[0] and f[1]):add(x,'word with one prefix',f,*t)
                    for o in O:
                        y=pre(o,x)
                        for s in S:add(pre(s,y),'verb',s,o,f,*t);add('Aa'+pre(s,y),'not','verb',s,o,f,*t)
            for v in ['']+[g+('Y' if g[-1] in 'rl' else '') for g in G.values()]:
                for x,f in front(r[:2]+(suf(r)+v if v else r)):add(x,'no person',v,f,r);add('Aa'+x,'not','no person',v,f,r)
        for a in roots:
            for b in roots:add(comp(a,b),'compound',a,b)
        for c in 'gkt':
            for v in 'aiu':
                for v2 in 'aiu':
                    for f in 'kts':v!=v2 and add(c+v+c+v2+f,'bare word',c+v+c+v2+f)
    k=C.defaultdict(list)
    for w,(a,b) in bad.items():k[' = '.join(sorted({a[0],b[0]}))].append((w,a,b))
    print(part,f'| words {len(W):,} | two readings {len(bad):,}');[print('   ',len(l),n,l[:2]) for n,l in sorted(k.items(),key=lambda z:-len(z[1]))[:7]]
    hard=[w for w in W if re.search(f'[^{VOW}]{{3}}',w)];print('    three consonants together:',len(hard),hard[:3])
if __name__=='__main__':
    for p in sys.argv[1:] or ('people','slots','anysuffix','vowelsuffix','nasals','describers','lastvowel'):run(p)
