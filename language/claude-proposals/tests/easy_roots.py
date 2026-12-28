"""Ranks all 5,776 CVC root families by how many of PHOIBLE's 3,020 sound lists have every sound of the root, and prints the first 360.
A family counts by its easiest member. Roots with y beside i, or w beside u, are left out. Run from the main folder: python3 language/claude-proposals/tests/easy_roots.py [NUMBER | clear | clear strict]"""
import collections,csv,io,sys,unicodedata as U,zipfile
N=lambda s:U.normalize('NFC',s)
# Aim sound: the PHOIBLE symbols that count as it
C={'k':'k','kh':'kʰ','g':'ɡ','gh':'ɡʱ','ṅ':'ŋ','c':'c t̠ʃ tɕ','ch':'cʰ t̠ʃʰ tɕʰ','j':'ɟ d̠ʒ dʑ','jh':'ɟʱ d̠ʒʱ dʑʱ','ñ':'ɲ','ṭ':'ʈ','ṭh':'ʈʰ','ḍ':'ɖ','ḍh':'ɖʱ','ṇ':'ɳ',
   't':'t t̪','th':'tʰ t̪ʰ','d':'d d̪','dh':'dʱ d̪ʱ','n':'n n̪','p':'p','ph':'pʰ','b':'b','bh':'bʱ','m':'m','y':'j','r':'r ɾ','l':'l l̪','w':'w','ḻ':'ɻ','ḷ':'ɭ','ś':'ʃ ɕ','ṣ':'ʂ','s':'s s̪','ž':'ʒ ʑ','ẓ':'ʐ','z':'z z̪'}
GUM={'ṯ':('t','t̪'),'ṯh':('tʰ','t̪ʰ'),'ḏ':('d','d̪'),'ḏh':('dʱ','d̪ʱ'),'ṉ':('n','n̪'),'ṟ':('r','ɾ')}      # needs the pair kept apart: both must be in the list
V={'a':'a ä ɑ ɐ','ā':'aː äː ɑː ɐː','i':'i','ī':'iː','u':'u','ū':'uː','e':'e e̞ ɛ','o':'o o̞ ɔ','ai':'ai ai̯ aɪ aj','au':'au au̯ aʊ aw','r̥':'r̩ ɻ̩ ɹ̩','r̥̄':'r̩ː','l̥':'l̩','l̥̄':'l̩ː','ĕ':'ĕ','ŏ':'ŏ'}
ROWS=['k kh g gh ṅ','c ch j jh ñ','ṭ ṭh ḍ ḍh ṇ','t th d dh n','p ph b bh m','ṯ ṯh ḏ ḏh ṉ']+list('yrlwḻṟḷśṣsžẓz')
def load():
    z=zipfile.ZipFile(io.BytesIO(zipfile.ZipFile('data/snapshot.zip').read('phones.zip')))
    inv=collections.defaultdict(set);ids=set()
    for x in csv.DictReader(io.TextIOWrapper(z.open('phoible.csv'),encoding='utf-8')):
        inv[U.normalize('NFD',x['Phoneme'])].add(x['InventoryID']);ids.add(x['InventoryID'])
    g=lambda t:set().union(*(inv[U.normalize('NFD',s)] for s in t.split()))
    H={k:g(v) for k,v in {**C,**V}.items()};H.update({k:g(a)&g(b) for k,(a,b) in GUM.items()})
    return H,len(ids)
def rank():
    H,n=load();R=[]
    for a in ROWS:
        for v in V:
            for b in ROWS:
                best=max(((len(H[x]&H[v]&H[y]),len(H[x])+len(H[v])+len(H[y]),x+v+y,(x,v,y)) for x in a.split() for y in b.split()),key=lambda t:t[:2])
                R.append((*best,a,b))
    R=[r for r in R if not ({'y','i'}<={r[3][0],r[3][1]} or {'y','i'}<={r[3][1],r[3][2]} or {'w','u'}<={r[3][0],r[3][1]} or {'w','u'}<={r[3][1],r[3][2]})]   # y beside i and w beside u melt together
    R.sort(key=lambda t:(-t[0],-t[1],t[2]));return R,n,H
# The clear list: hard shapes out, then no two roots that differ only by sounds that are close
PLAIN='k t p c n m y r l w s ś'.split();GLIDE=set('yw');LIQUID=set('rl');HISS={'s','ś','c'}
CLOSE={'m':'N','n':'N','r':'L','l':'L','s':'S','ś':'S'}
def hard(x,y):return y in GLIDE or {x,y}<=LIQUID or {x,y}<=HISS
def clear(pool,H,strict=False):
    like={**CLOSE,**({'i':'I','e':'I','u':'U','o':'U'} if strict else {})};seen=set();out=[];cut=[0,0]
    for r in pool:
        v=r[3][1];M=[(len(H[x]&H[v]&H[y]),x+v+y,(x,v,y)) for x in r[4].split() for y in r[5].split() if x in PLAIN and y in PLAIN and not hard(x,y)]
        if not M:cut[0]+=1;continue
        for m in sorted(M,reverse=True):                   # the family's easiest member that is not close to a root already kept
            k=tuple(like.get(c,c) for c in m[2])
            if k not in seen:seen.add(k);out.append(m);break
        else:cut[1]+=1
    return out,cut
if __name__=='__main__':
    if sys.argv[1:2]==['clear']:
        R,n,H=rank();o,cut=clear(R[:360],H,'strict' in sys.argv);short,_=clear([r for r in R if r[3][1] in 'aiueo'],H,'strict' in sys.argv)
        print(len(o),'kept |',cut[0],'hard and',cut[1],'close removed | with every family that has a short a i u e o:',len(short));print(' '.join(N(m[1]) for m in o));sys.exit()
    k=int(sys.argv[1]) if len(sys.argv)>1 else 360
    R,n,H=rank();print(len(R),'families left,',n,'sound lists')
    for i in range(0,k,30):print(i//30+1,' '.join(N(r[2]) for r in R[i:i+30]),f'{100*R[min(i+29,k-1)][0]/n:.0f}%')
    print('last in',R[k-1][:3],'first out',R[k][:3]);print({s:round(100*len(h)/n,1) for s,h in H.items()})
    print(collections.Counter(r[3][1] for r in R[:k]),len({(r[4],r[5]) for r in R[:k]}),'frames',collections.Counter(r[3][0] for r in R[:k]),collections.Counter(r[3][2] for r in R[:k]))
