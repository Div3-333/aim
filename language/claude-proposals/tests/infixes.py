"""Sutra 4: build infixed, prefixed, suffixed and compound words from a small sound set. Count the words that have two readings,
and the words that are hard to say (two consonants at the start or end, or three in a row).
   python3 language/claude-proposals/tests/infixes.py            both versions: the older clusters, and the sutra as it stands"""
import itertools as I,collections as C,re,sys
K='ktrs';V='au';RV='auAo';F='kgtrs'             # inner consonants, vowels, root vowels (A long, o joined), last consonants (g = a shifted k)
J=lambda *s:[''.join(x) for x in I.product(*s)]
R3=J(K,RV,F);R5=J(K,RV,K,V,F);SHORT_C=J(K,V,K);LONG_C=J(K,V,K,V,K);SHORT_V=J(V,K,V)
ECHO={'A':'a','o':'u'}                           # the short partner of a long or joined vowel
VOWEL='auAoŭ';HARD=re.compile(f'^[^{VOWEL}]{{2}}|[^{VOWEL}]{{2}}$|[^{VOWEL}]{{3}}')
def visarga(s):
    s=re.sub('H(?=k)','x',s);s=re.sub('H(?=t)','s',s);return re.sub('H(?=[gauAovNn])','r',s)
def clusters(r,slot,x):                          # the older version
    a,b=r[:slot],r[slot:];c=x[0] in K
    if not c:return visarga(a+x+'H'+b) if slot==1 else None
    if slot%2:return visarga(a+x+b[0]+'H'+b[1:])
    return visarga(a+x+ECHO.get(a[-1],a[-1])+'H'+b) if len(x)==3 else None
def sutra4(r,slot,x):
    a,b=r[:slot],r[slot:]
    if x[0] not in K:                            # vowel first: a glottal stop (q) at the seam where two vowels meet
        return a+x+'q'+b if slot%2 else a+'q'+x+b if slot==2 else None
    if slot%2:return a+'ŭ'+x+x[-1]+b             # after a consonant: ŭ opens, the doubled last consonant closes
    return a+x+x[-1]+ECHO.get(a[-1],a[-1])+b if len(x)==3 else None      # after a vowel: the double closes, then an echo of the vowel
def run(name,ins):
    W=C.defaultdict(set);END={'k':'N','t':'n','r':'rṇ','s':'sn'};PRE=lambda c:{'k':'N','t':'n'}.get(c,'M')
    for r in R3+R5:
        W[r].add(('root',r))
        for slot in range(1,len(r)):
            for x in SHORT_C+LONG_C+SHORT_V:
                w=ins(r,slot,x)
                if not w:continue
                W[w].add(('infix',r,slot,x))
                if len(x)==3:
                    for p in ('a','ka'):W[p+PRE(w[0])+w].add(('infix and prefix',p,r,slot,x))
                    if r[-1]!='g':
                        z=re.sub('[xsH]$','r',w[:-1]) if r[-1] in 'kt' and ins is clusters else w[:-1]
                        for s in ('a','ak'):W[z+END[r[-1]]+s].add(('infix and suffix',r,slot,x,s))
        for p in ('a','ka','su','taka','ratu'):W[p+PRE(r[0])+r].add(('prefix',p,r))
        if r[-1]!='g':
            for s in ('a','u','ak','atu','akat'):W[r[:-1]+END[r[-1]]+s].add(('suffix',r,s))
    for A,B in ((R3,R3),(R3,R5),(R5,R3)):
        for a in A:
            for b in B:W[a+('o' if a[-1]==b[0] else '')+b].add(('compound',a,b))
    bad={w:x for w,x in W.items() if len(x)>1};hard=[w for w in W if HARD.search(w)]
    print(f'{name:10} words {len(W):7,}  with two readings {len(bad):6,}  hard to say {len(hard):7,}',C.Counter('+'.join(sorted({y[0] for y in x})) for x in bad.values()).most_common(5),[(w,sorted(x)[:2]) for w,x in list(bad.items())[:4]],hard[:4])
    return len(bad)+len(hard)
if __name__=='__main__':run('clusters',clusters);sys.exit(1 if run('sutra 4',sutra4) else 0)
