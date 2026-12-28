"""Builds Aim words forwards, from their pieces, and shows every step. Then the checker of the readme reads each word back:
a word that it reads in another way, or not at all, stops the build. So no word in the book is typed by hand without a check.

A sentence is written in short:   n kup tM | n khuk tN:u | v tM tN thuk
  v SUBJECT OBJECT (EXTRA) ROOT   a verb       v kM tF guk,  v tM:ū h guk,  v qa- tM tF guk,  v ħi- cF yuk
  n ROOT PERSON (PERSON)          a noun       n guk tM:u,  n guk t:ā tM:u  (an ending on an ending)
  p PERSON LAST                   a pronoun    p tN:l̥ k
  l PERSON:VOWEL ROOT VOWEL       without a person, or a describer    l h:a guk a,  l tM:a guk a
  r ROOT                          a bare root  r guk
  w WORD                          a word from the readme, as it is
A person is its consonant and M, F or N for the pitch, then its vowel. A verb takes u when no vowel is given, a noun a.
A root may be a compound, first+second or first+link+second."""
import json,os,re,sys,unicodedata as U
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
sys.path.insert(0,os.path.join(ROOT,'language/claude-proposals/tests'))
import readme_forms as F
from core_words import number
N=F.N
PITCH={'M':'\u0302','F':'\u0331','N':'\u0300','':''}
BASE={N(x):k for k,g in F.G.items() for x in g.split()}   # any vowel form -> its colour
GRADE={N(x):i for g in F.G.values() for i,x in enumerate(g.split())}
def form(colour,grade):return N(F.G[N(colour)].split()[grade])
def sign(s):                                              # the script: the same letters in the private area of the font
    return ''.join(chr(0xE000+(o if o<0x400 else o-0x1A00)) if (o:=ord(c)) in CMAP else c for c in N(s).replace('γ','ɣ'))
from fontTools.ttLib import TTFont
CMAP=set(TTFont(os.path.join(ROOT,'font/Aim-Regular.ttf')).getBestCmap())
class Word:
    """said, built (with ṁ and ḥ), parts (said, built, part), steps (the text so far, the rule that made it)"""
    def __init__(s,pieces,steps):
        s.parts=tuple((N(a),N(b),q) for a,b,q in pieces if a);s.said=N(''.join(a for a,_,_ in s.parts));s.built=N(''.join(b for _,b,_ in s.parts));s.steps=steps
    @property
    def own(s):return sign(s.built)
def merge(ps):                                            # neighbours with one part are one piece
    o=[]
    for a,b,q in ps:
        if o and o[-1][2]==q:o[-1]=(o[-1][0]+a,o[-1][1]+b,q)
        else:o.append((a,b,q))
    return tuple(o)
def learn(root):
    """a root, or a compound first+link+second, is made known to the checker"""
    root=N(root)
    if '+' in root:
        x=root.split('+');a,l,b=(x[0],'ă',x[1]) if len(x)==2 else (x[0],F.u(N(x[1])),x[2]) if len(x)==3 else (None,)*3
        a,b=learn(a),learn(b);w=F.comp(a,l,b)
        if w not in F.C2:F.C2[w]=(a,l,b)
        root=w
    if root not in F.STEM:F.STEM[root]='root';F.parse.cache_clear()
    n=F.nasal(root)
    if n not in F.NAS:F.NAS[n]=root;F.parse.cache_clear()
    assert F.NAS[n]==root,('two roots, one nasal form',n,F.NAS[n],root)
    return root
def person(tok,default):
    m=re.fullmatch(r'([kcgjtdpbṭḍṯḏh]h?)([MFN]?)(?::(.+))?',N(tok));assert m,tok
    v=N(m[3] or default);assert v in F.V or v in (N('ŭ'),N('ĭ')),(tok,v)
    return m[1],v,N(m[1]+(F.pit(v,PITCH[m[2]]) if m[2] and v not in 'ŭĭ' else v))   # a half-beat ending has no pitch
def chain(front,root):
    """pieces in front of a root, each with its part; the last is the root. Joined from the first to the last: J2, J3, J7"""
    all_=[p for p,_ in front]+[root];plus=lambda k,done:done+''.join((x+'+' if x[-1]=='ḥ' else x+'+ṁ+') for x in all_[k:-1])+root
    steps=[(plus(0,''),'F')];out=[];done=''
    for k,(p,part) in enumerate(front):
        nxt=all_[k+1]
        if p[-1]=='ḥ':
            s=F.vis(p[:-1],nxt);out.append((s,p,part));done+=s;steps.append((plus(k+1,done),'J3'));continue
        q=F.u(p)
        if q!=p:out+= [(p,p,part),('ŭ','ŭ','J')];steps.append((done+q+'+ṁ+'+plus(k+1,''),'J2'))
        else:out.append((p,p,part))
        m=F.nas(nxt);out.append((m,'ṁ','J'));done+=q+m;steps.append((plus(k+1,done),'J3'))
    return out,steps
def rootparts(root):return [(root[i:j],root[i:j],q) for i,j,q in runs(F.stem(root))]
def runs(q):
    i=0
    for k in range(1,len(q)+1):
        if k==len(q) or q[k]!=q[i]:yield i,k,q[i];i=k
def nosed(root):                                          # a root with its nasal
    n=F.nasal(root);q=F.nose(n);return n,[(n[i:j],n[i:j],x) for i,j,x in runs(q)]
def verb(toks):
    front=[];i=0
    while toks[i].endswith('-'):
        f=N(toks[i][:-1]);front.append((f,'F'));i+=1
    will=bool(front) and front[-1][0][0]=='ħ';root=learn(toks[-1]);ps=toks[i:-1];last='u'
    for k,t in enumerate(ps):
        c,v,x=person(t,last if (k<2 and not will) else 'u')
        if k==0:last=form(BASE[v],0)
        front.append((x,'SO'[k] if k<2 else 'X'))
    out,steps=chain(front,root);w=Word(merge(out+rootparts(root)),steps);steps[-1]=(w.said,steps[-1][1]);return w
def noun(toks):
    front=[]
    while toks[0].endswith('-'):front.append((N(toks[0][:-1]),'F'));toks=toks[1:]
    root=learn(toks[0]);n,ps=nosed(root);steps=[(root,'F')];done=n;steps.append((n+'+ŭ+'+'+v+ŭ+'.join(person(t,'a')[2] for t in toks[1:]),'J4'))
    for k,t in enumerate(toks[1:]):
        _,v,x=person(t,'a')
        if k:
            q=F.u(ps[-1][0])
            if q!=ps[-1][0]:ps.append(('ŭ','ŭ','J'));done+='ŭ'
            ps.append(('v','v','J'));done+='v'
        ps+=[('ŭ','ŭ','J'),(x,x,'E')];done+='ŭ'+x
    if front:o,s=chain(front,done);ps=o+ps;steps+=s[1:];done=''.join(a for a,_,_ in ps)
    if v[-1] in 'rl':c=F.close(done);ps.append((c[len(done):],)*2+('J',));done=c;steps.append((done,'J8'))
    else:steps.append((done,'F'))
    return Word(merge(ps),steps)
def pronoun(toks):
    front=[]
    while toks[0].endswith('-'):front.append((N(toks[0][:-1]),'F'));toks=toks[1:]
    _,v,x=person(toks[0],'a');q=F.u(x);ps=[(x,x,'E')]+([('ŭ','ŭ','J')] if q!=x else [])+[(toks[1],toks[1],'P')];steps=[(x+'+'+toks[1],'F'),(q+toks[1],'J2' if q!=x else 'F')]
    if front:o,s=chain(front,q+toks[1]);ps=o+ps;steps=s
    return Word(merge(ps),steps)
def lean(toks):
    front=[]
    while toks[0].endswith('-'):front.append((N(toks[0][:-1]),'F'));toks=toks[1:]
    _,v,x=person(toks[0],'a');q=F.u(x);n,rp=nosed(learn(toks[1]));e=N(toks[2]);assert e in F.V,e
    ps=[(x,x,'S')]+([('ŭ','ŭ','J')] if q!=x else [])+rp+[(e,e,'O')];w=q+n+e
    steps=[(x+'+'+learn(toks[1])+'+'+e,'F'),(q+'+'+n+'+'+e,'J4'),(w,'F')]
    if front:o,s=chain(front,w);ps=o+ps;steps+=s[1:]
    if e[-1] in 'rl':c=F.close(w);ps.append((c[len(w):],)*2+('J',))
    return Word(merge(ps),steps)
def hollow(root):                                         # a CVC root that may stand hollow
    a,c=F.split(root);a=re.match(r'.h?',a)[0]
    for x in F.CONS:
        for v in F.V:
            for p in F.PITCH:F.HOL[N(a+F.pit(v,p)+('ŭ' if v[-1] in 'rl' else '')+x+F.u(v)+c+'ŭ')]='hollow'
    F.IN.update(F.HOL);F.parse.cache_clear()
SEEN={}                                                   # every word made: said -> its parts
def check(w,src=''):
    x=F.reads(w.said);assert x,('no reading',src,w.said,w.parts)
    got=tuple((N(a),N(b),q) for a,b,q in merge(x[1]));assert ''.join(b for _,b,_ in got)==w.built,('built in another way',src,w.said,got,w.parts)
    assert [q for _,_,q in got if q!='J']==[q for _,_,q in w.parts if q!='J'],('another reading',src,w.said,got,w.parts)
    assert SEEN.setdefault(w.said,w.parts)==w.parts,(w.said,SEEN[w.said],w.parts);return w
MAKE={'v':verb,'n':noun,'p':pronoun,'l':lean}
def word(s):
    k,*toks=s.split()
    if k=='r':r=learn(toks[0]);return check(Word(merge(rootparts(r)),[(r,'F')]),s)
    if k=='w':
        w=N(toks[0]);x=F.reads(w);assert x,('no reading',s);return check(Word(merge(x[1]),[(w,'F')]),s)
    return check(MAKE[k](toks),s)
def line(s):return [word(x.strip()) for x in s.split('|')]
if __name__=='__main__':
    for s in sys.argv[1:]:
        for w in line(s):print(w.said,w.built,w.parts,w.steps,sep='\n   ')
