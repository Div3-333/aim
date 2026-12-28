"""Builds every Aim word on the main readme from its formulas (F1 to F15) and joining rules (J1 to J8), and nothing else.
Run from the main folder: python3 language/claude-proposals/tests/readme_forms.py [FILE] [-v]
Prints the words that no formula builds. The roots are the readme's examples, the core words (core_words.tsv) and the numbers."""
import re,sys,unicodedata as U
from core_words import number,digit,HERE
from functools import lru_cache
N=lambda s:U.normalize('NFC',s)
ROOTS=[N(x) for x in 'guk kan kak tak gutak takat gūk gik gīk kal kas kar kaṣ lul luk ruk yur yus'.split()]+[N(a+'u'+b) for a in 'k kh g gh ṅ'.split() for b in 'k kh g gh ṅ'.split()]+[N('g'+v+'k') for v in 'a ā i ī u ū ĕ e ŏ o r̥ r̥̄ l̥ l̥̄ ai au'.split()]   # k-k with voice, and each vowel a root may hold
CORE=[N(l.split('\t')[1]) for l in open(HERE+'/core_words.tsv',encoding='utf-8')]
NUM=[number(n) for n in range(10000)]+[digit(d,p) for d in range(1,10) for p in range(4,14)]
ROOTS+=[w for w in CORE if w not in ROOTS]+NUM+[N(x) for x in 'zuk s-k'.split()[:1]]
INFIX=[N(x) for x in 'kl̥k tapal ata'.split()];PREFIX=['sa','gu'];SUFFIX=['a','ati']
CONS='k kh g gh c ch j jh t th d dh ṭ ṭh ḍ ḍh p ph b bh ṯ ṯh ḏ ḏh'.split()
G={'a':'a ā aha āha ahā āhā','i':'i ī ai āi aī āhī','u':'u ū au āu aū āhū','ĕ':'ĕ e ahĕ āhĕ ahe āhe','ŏ':'ŏ o ahŏ āhŏ aho āho','r̥':'r̥ r̥̄ ar ār rā ārā','l̥':'l̥ l̥̄ al āl lā ālā'}
V=[N(x) for g in G.values() for x in g.split()]
PITCH=['','\u0302','\u0331','\u0300']
VOW=set(N('aiueoāīūĕŏăĭŭ'))
base=lambda c:U.normalize('NFD',c)[0]
def isv(s,i=0):                                           # does a vowel start here?
    if i>=len(s):return False
    d=U.normalize('NFD',s[i]);return d[0] in 'aiueo' or (s[i] in 'rl' and s[i+1:i+2]=='\u0325') or (d[0] in 'rl' and '\u0325' in d)
def pit(v,p):                                             # J7
    m=re.search(r'[aiueoāīūĕŏ]|[rl]\u0325\u0304?',v);i=m.end();return N(v[:i]+p+v[i:])
def u(v):return v+'ŭ' if v[-1] in 'rl' else v             # J2
def nas(w):                                               # J3, for the nasal
    c=w[0]
    if isv(w):return 'm'
    return {'k':'ṅ','g':'ṅ','c':'ñ','j':'ñ','ṭ':'ṇ','ḍ':'ṇ','ṯ':'ṉ','ḏ':'ṉ','t':'n','d':'n','p':'m','b':'m'}.get(c,'ṁ')
def vis(v,r):                                             # J3, for the breath
    c=r[0];sh={'k':'x','c':'ś','ṭ':'ṣ','t':'s','p':'f'}
    if c in sh:return N(u(v)+sh[c])
    if c in 'ʔqħ':return N(u(v)+'ħ')
    if v[-1]=='a':return N(v[:-1]+'o')
    if v[-1]=='ā' and c!='h':return v
    return N(u(v)+'r')
def split(root):
    m=re.match(r'(.*?)([kgcjtdpbṭḍṯḏ]h?|[ṅñṇnmṉyrlwḻṟḷśṣsžẓz])$',root);return m[1],m[2]
def nasal(root):                                          # J4
    a,c=split(root)
    return N(a+c+('ṇ' if c in 'rṣṟẓ' else 'n')) if c in list('yrlwḻṟḷśṣsžẓz') else N(a+(c if c in 'ṅñṇnmṉ' else nas(c))+c)
LETTER=set(N(x) for x in 'ṅ ñ ṇ n m ṉ y r l w ḻ ṟ ḷ ś ṣ s ž ẓ z h ħ ḥ ṁ v ʔ q γ ġ ʕ x f kṣ ă ĭ ŭ a̱ à â î û ārh'.split()+CONS)
SANSKRIT=set(N(x) for x in 'laṭ laṅ lṛṭ luṅ liṭ lṛṅ luṭ loṭ liṅ leṭ'.split())    # Panini's names, not Aim
def piece(w):
    return w in LETTER or w in SANSKRIT or w in V or w in PER or w in FRONT or w in HOL or w+'ŭ' in HOL or w in TWO or w in NAS or (w[-1]=='ŭ' and w[:-1] in PER) or any(w==N(u(v)+n) for v in PER for n in 'ṅñṇnmṉṁ' if v[-1] in 'rl') or any(w==N(u(v)+x) for v in V for x in 'ḥxśṣsfħ')
def double(c):return c[0]+c                               # J5
def close(w):                                             # J8
    if isv(w,len(w)-1) or w[-1] in ('\u0325','\u0304','\u0302','\u0331','\u0300'):return w
    a,c=split(w);h=base(a[-1]) and (a[-1] in N('āīūĭĕŏy') or a.endswith(('ai','au')))
    return N(a+(double(c) if h else c)+'ă')
def infix(root,at,part=False):                            # F5, J6; part: the part of each letter, in place of the word
    L=re.findall(r'[kgcjtdpbṭḍṯḏ]h?|[aiuāīū]|.',root);o='';q=''
    for n,x in enumerate(L,1):
        o+=x;q+='R'*len(x)
        for s,f in at:
            if s==n:
                v=isv(f);o+=('ĭ'+f+'h' if n%2 else 'h'+f+'ĭ') if v else 'ĭ'+f+'ĭ';q+='J'+'A'*len(f)+'J'
    if part:return q
    o=re.sub(r'ĭ(?=[aiuāīū])','y',o);return N(re.sub(r'(?<=[aiuāīū])ĭ','y',o))
LINK=['ă']+[u(v) for v in V]
def comp(a,l,b):return N(a+l+double(split('a'+b)[1] if 0 else re.match(r'.h?',b)[0])+b[len(re.match(r'.h?',b)[0]):])
R={r:'root' for r in ROOTS}
C2={}
def pair(A,links,B):
    for a in A:
        for l in links:
            for b in B:C2[comp(a,l,b)]=(a,l,b)
pair(CORE,['ă'],CORE+[N('khat')]);pair(NUM[:21],LINK,NUM[:21]+['guk',N('yūk')]);pair(('kl̥k','guk'),['ă'],['yus']);pair(('kl̥k','guk'),LINK,('kl̥k','guk'));C2[N('kl̥kăggukăṭṭuṭ')]=(N('kl̥kăgguk'),'ă',N('ṭuṭ'))
from itertools import combinations,product
INF={}
for r in ('guk','gutak','takat'):
    S=range(1,len(re.findall(r'[kgcjtdpb]h?|[aiuāīū]',r)))
    for k in range(1,5):
        for ss in combinations(S,k):
            for fs in product(INFIX,repeat=k):INF[infix(r,list(zip(ss,fs)))]=(r,list(zip(ss,fs)))
STEM={**R,**C2,**INF}
PER={N(c+pit(v,p)):f'{c}+{v}' for c in CONS for v in V for p in PITCH}
H={'h'+v:'h+'+v for v in V}
TWO={}                                                    # two grades in one place
for c in CONS:
    for k,g in G.items():
        gl={'u':'w','ŏ':'w','r̥':'r','l̥':'l'}.get(k,'y')
        for x in g.split():
            for y in g.split():
                for p in PITCH:TWO[N(c+pit(N(x),p)+gl+y)]='two grades'
FRONT={f+v:f+'+'+v for f in 'ħqγġʔʕ' for v in V}
HOL={}
for r in ('gk',):
    for c in CONS:
        for v in V:
            for p in PITCH:HOL[N(r[0]+pit(v,p)+('ŭ' if v[-1] in 'rl' else '')+c+u(v)+r[1]+'ŭ')]='hollow'
IN={**PER,**H,**HOL}
# The part of each letter of a word, as a string of the same length:
# F front prefix or feeling, S subject, O object, X extra person, R root, A affix or link, E ending person, P where it is, J joint
def stem(w):                                              # F1, F2, F5
    if w in C2:a,l,b=C2[w];return stem(a)+'A'*len(l)+'J'*(len(w)-len(a+l+b))+stem(b)
    if w in INF:return infix(*INF[w],part=True)
    q='R'*len(w)
    for m in re.finditer(r'ă(?=(.)\1)',w):q=q[:m.start()]+'AJ'+q[m.start()+2:]   # the numbers and core words that are compounds
    return q
def nose(n):                                              # a root with its nasal
    s=NAS[n];q=stem(s);k=len(s) if split(s)[1] in list('yrlwḻṟḷśṣsžẓz') else len(split(s)[0]);return q[:k]+'J'+q[k:]
def noun(w):                                              # F6, F7
    if 'vŭ' in w:
        a,b=w.rsplit('vŭ',1)
        if b in PER or b[-1:]in 'ŭĭ':
            if noun(a):return noun(a)+'JJ'+'E'*len(b)
            if a.endswith('ŭ') and noun(a[:-1]):return noun(a[:-1])+'JJJ'+'E'*len(b)
        return None
    for i in range(1,len(w)):
        if w[i]=='ŭ' and w[:i] in NAS:
            p=w[i+1:]
            if p in PER or (p[:-1] in CONS and p[-1:] in ('ŭ','ĭ')):return nose(w[:i])+'J'+'E'*len(p)
NAS={nasal(s):s for s in reversed(STEM) if s[-1] not in 'y'}
PRO={N(u(p)+s):'E'*len(p)+'J'*(len(u(p))-len(p))+'P'*len(s) for p in PER if any(m in U.normalize('NFD',p) for m in PITCH[1:]) for s in CONS}
def lean(w):                                              # F11, F12
    for i in range(2,len(w)):
        a=w[:i];b=a if a in H or a in PER else a[:-1] if a[-1]=='ŭ' else ''
        if b in H or b in PER:
            for v in V:
                if w.endswith(v) and w[i:len(w)-len(v)] in NAS:return 'S'*len(b)+'J'*(i-len(b))+nose(w[i:len(w)-len(v)])+'O'*len(v)
def cut(w,q):                                             # letters and their parts to pieces: as said, as built, the part
    o=[];i=0
    for k in range(1,len(w)+1):
        if k==len(w) or q[k]!=q[i]:o.append((w[i:k],w[i:k],q[i]));i=k
    assert len(w)==len(q),(w,q);return tuple(o)
def bare(w):                                              # the pieces of a word with no person, or None
    if w in STEM:return cut(w,stem(w))
    for s in SUFFIX:
        if w.endswith(s) and w[:-len(s)] in NAS:return cut(w,nose(w[:-len(s)])+'A'*len(s))
    for p in PREFIX:
        r=w[len(p)+1:]
        if w.startswith(p) and r and w[len(p)]==nas(r) and bare(r):return ((p,p,'A'),(w[len(p)],'ṁ','J'))+bare(r)
@lru_cache(None)
def parse(w,state='front'):
    """The names of the pieces, and the pieces: each as it is said, as it is built (with ṁ and ḥ), and its part.
    state: front (anything may come), obj, extra; after ħ: will (who should act), done (what it is done to)"""
    if state=='front':
        if bare(w):return ('bare',),bare(w)
        if noun(w):return ('noun',),cut(w,noun(w))
        if w in PRO:return ('pronoun',),cut(w,PRO[w])
        if lean(w):return ('leaning',),cut(w,lean(w))
    elif state in ('extra','done') and bare(w):return ('root',),bare(w)
    for i in range(1,len(w)):
        r=w[i:]
        if state=='front':
            for v in V:
                if w[:i]==vis(v,r):
                    x=parse(r,'front')
                    if x:return ('feeling '+v,)+x[0],((w[:i],v+'ḥ','F'),)+x[1]
        a=w[:i-1]
        if i<2 or w[i-1]!=nas(r):continue
        a2=a[:-1] if a.endswith('ŭ') and a[-2:-1] in ('r','l') else a
        if u(a2)!=a:continue
        def piece(part):return ((a2,a2,part),)+(((a[len(a2):],)*2+('J',),) if a!=a2 else ())+((w[i-1],'ṁ','J'),)
        if state=='front' and a2 in FRONT:
            x=parse(r,'will' if a2[0]=='ħ' else 'front')
            if x:return (FRONT[a2],)+x[0],piece('F')+x[1]
        nxt,part={'front':('obj','S'),'obj':('extra','O'),'extra':('extra','X'),'will':('done','S'),'done':('extra','O')}[state]
        if a in HOL or a2 in IN or a2 in TWO:
            x=parse(r,nxt)
            if x:return (IN.get(a2) or HOL.get(a) or TWO[a2],)+x[0],piece(part)+x[1]
    return None
def reads(w):                                             # as parse, for a whole word as it is said
    w=N(w)
    if w in (N('aiṁ'),N('auṁ'),N('eṁ'),N('oṁ')):return ('sutra 1',),cut(w,'R'*len(w))
    if w in (N('aṁ'),N('amaṁ'),N('ʕaṁ')):return ('one, each, no',),cut(w,'F'*len(w) if w[0]=='ʕ' else 'R'*len(w))
    x=parse(w)
    if x:return x
    if w.endswith('ă'):
        for b in (w[:-1],w[:-2] if len(w)>2 and w[-2]==w[-3] else ''):
            if b and parse(b) and close(b)==w:return parse(b)[0]+('closed',),parse(b)[1]+((w[len(b):],)*2+('J',),)
def built(w):return N(''.join(b for _,b,_ in reads(w)[1]))
if __name__=='__main__':
    f=[a for a in sys.argv[1:] if a!='-v'];t=N(open(f[0] if f else 'README.md',encoding='utf-8').read())
    t=t.split('\n## 14.')[0] if not f else t
    L="A-Za-zāīūĕŏăĭŭṅñṇṉṁḥṭḍṯḏśṣžẓṟḻḷħγġʔʕâîûôêàìùòèḹṝ\u0300\u0302\u0304\u0325\u0331\u0306"
    words=sorted(set(re.findall(f'[{L}]+',N(re.sub(r'\]\([^)]*\)',']',t)))))
    aim=[w for w in words if re.search('[^A-Za-z]',w) or w in('guk','kuk','kug','kan')]
    good=[w for w in aim if reads(w)];rest=[w for w in aim if not reads(w)];bad=[w for w in rest if not piece(w)]
    print(len(aim),'with Aim letters |',len(good),'words built from the formulas |',len(rest)-len(bad),'single pieces | not built:',len(bad));print(' '.join(bad))
    if '-v' in sys.argv:
        for w in good:assert N(''.join(s for s,_,_ in reads(w)[1]))==w,w;print(w,built(w),' '.join(s+':'+q for s,_,q in reads(w)[1]))
