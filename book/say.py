"""The nearest English of what the engine builds, and the pieces of a word in plain words. Used for drills and keys."""
import os,random,re
import engine as E
N=E.N;HERE=E.HERE
WORDS={}
for l in open(os.path.join(HERE,'lexicon.tsv'),encoding='utf-8'):
    r,k,e,*t=l.rstrip('\n').split('\t');f=e.split(',') if ',' in e else e.split(' ')
    WORDS[N(r)]=dict(root=N(r),k=k,f=f,obj=t[0] if t else '');E.learn(r)
    assert len(f)==(2 if k=='n' else 5),l
PURE={}
for l in open(os.path.join(E.ROOT,'language/claude-proposals/tests/core_roots.tsv'),encoding='utf-8'):
    a,b,m=l.rstrip('\n').split('\t');PURE[N(a+'u'+b)]=(N(a),N(b),m)
C1=dict(zip(map(N,'k c ṭ t p ṯ y r l w ś ṣ s'.split()),'a thing,a quality,a doing,a sensing,a mind,a memory,a movement,a change,a hold,a flow,a veil,a knowing,an order'.split(',')))
C2=dict(zip(C1,'matter,quality,doing,sensing,mind,memory,moving,changing,holding,flowing,hiding,knowing,order'.split(',')))
def meaning(r):w=WORDS[N(r)];return w['f'][0] if w['k']=='n' else 'to '+w['f'][0]
WHO={'k':'I','kh':'we two','g':'we','gh':'all of us','c':'you','ch':'you two','j':'you all','jh':'every one of you','t':'he','th':'the two of them','d':'they','dh':'they all',
 'ṭ':'who','ṭh':'which two','ḍ':'who, many','ḍh':'who, all','p':'someone','ph':'some two','b':'anyone','bh':'everyone','ṯ':'the other one','ṯh':'the other two','ḏ':'the others','ḏh':'all the others','h':'no one named'}
WHO={N(k):v for k,v in WHO.items()}
WHOM={'I':'me','we two':'us two','we':'us','he':'him','she':'her','they':'them','they all':'them all','who':'whom'}
def who(tok,obj=False,mark=True):
    m=re.match(r'([kcgjtdpbṭḍṯḏh]h?)([MFN]?)',N(tok));c,g=m[1],m[2];w=WHO[c]
    if g=='F' and c=='t':w='she'
    if g=='N':w={'t':'it','p':'something','b':'anything','bh':'everything',N('ṯ'):'the other thing',N('ḏ'):'the other things',N('ṭ'):'which thing'}.get(c,w)
    if obj:w=WHOM.get(w,w)
    if mark and c in ('k','c','kh','ch') and g in 'MF' and g:w+=' (m.)' if g=='M' else ' (f.)'
    return w
def third(c):return c in ('t','p','b','bh',N('ṯ'),N('ṭ'))
def verb(tok,root,tense):
    """he heats, he heated: tense is the pair of plain colours, subject and object"""
    c=re.match(r'([kcgjtdpbṭḍṯḏh]h?)',N(tok))[1];b,s,p,pp,g=WORDS[N(root)]['f'];t3=third(c);be='am' if c=='k' else 'is' if t3 else 'are';was='was' if c=='k' or t3 else 'were';has='has' if t3 else 'have'
    return {'u u':s if t3 else b,'a a':p,'i i':'will '+b,'r̥ r̥':p+'@ once','l̥ l̥':has+' '+pp,'ĕ ĕ':'would '+b,'ŏ ŏ':has+' been '+g,'a l̥':'had '+pp,'i l̥':'will have '+pp,'ĕ l̥':'would have '+pp,'a i':was+' going to '+b,
      'i r̥':'will '+b+'@ on a set day','a u':was+' '+g,'i u':'will be '+g,'a ŏ':'had been '+g,'u i':be+' about to '+b,'r̥ u':('begins' if t3 else 'begin')+' to '+b,'ŏ r̥':(s if t3 else b)+'@ again and again','l̥ u':'always '+(s if t3 else b)}[tense]
TENSES=['u u','a a','i i','l̥ l̥','r̥ r̥','ĕ ĕ','ŏ ŏ'];MIXED=['a l̥','i l̥','ĕ l̥','a i','i r̥','a u','i u','a ŏ','u i','r̥ u','ŏ r̥','l̥ u']
def clause(sub,obj,root,tense='u u'):
    """the words for the engine, and the English"""
    a,b=tense.split();v,_,when=verb(sub,root,tense).partition('@');return f'v {sub}:{a} {obj}:{b} {root}',f"{who(sub)} {v}{'' if obj=='h' else ' '+who(obj,True)}{when}"
CASE={'a':'the doer','u':'done to','i':'for, to','r̥':'with, by','l̥':'in, on, at','ĕ':'from','ŏ':'of','ŭ':'no case','ĭ':'called'}
CASE={N(k):v for k,v in CASE.items()}
PREP={N(k):v for k,v in {'i':'for ','r̥':'with ','l̥':'in ','ĕ':'from ','ŏ':'of '}.items()}
def noun(root,tok):
    """n guk dN:l̥ -> in the ..."""
    c,g,_,v=re.fullmatch(r'([kcgjtdpbṭḍṯḏ]h?)([MFN]?)(:(.+))?',N(tok)).groups();v=v or 'a';x=WORDS[N(root)];one,many=x['f'] if x['k']=='n' else (x['f'][0],)*2
    the='' if one.startswith('what ') else 'the ';num={'t':the+one,'th':'the two '+many,'d':'the '+many,'dh':'all the '+many}.get(c) or {'p':'some '+one,'b':'any '+one,'bh':'every '+one,N('ṯ'):'the other '+one,N('ṭ'):'which '+one}[c]
    return PREP.get(v,'')+num
TIME={'a':'past','i':'future','u':'now','r̥':'once','l̥':'done, and it stands','ĕ':'would','ŏ':'has been'};OTIME={**TIME,'u':'going on','i':'still ahead'}
SUBG=['','wants to','strongly','passive','causes it','then another subject'];OBJG=['','can','wholly','for one’s own good','oneself','for someone else'];DEG=['','','fully','over','under','beyond']
FRONT={'ħ':'wills','q':'asks','γ':'knows','ġ':'doubts','ʔ':'gives a reason','ʕ':'says no','ḥ':'feels'};FRONT={N(k):v for k,v in FRONT.items()}
WAY={'a':'from what is there','i':'ahead','u':'open','r̥':'at once','l̥':'settled','ĕ':'in the mind','ŏ':'going on'};FORCE=['','softly','with force','to someone honoured','to someone close','to or from a god or a king']
TIME,OTIME,WAY=[{N(k):v for k,v in d.items()} for d in (TIME,OTIME,WAY)]
GUNA={'a':'who or what does it, by nature','u':'what it is done to, by nature','i':'what is meant for it','l̥':'what lives in it','ĕ':'what comes from it','ŏ':'adjective','r̥':'adverb'};GUNA={N(k):v for k,v in GUNA.items()}
WHERE={'k':'here, in reach','c':'in sight','t':'yonder','ṯ':'out of sight','ṭ':'which','p':'any'};WHERE={N(k):v for k,v in WHERE.items()}
ROWK={'k':'k','kh':'k','g':'k','gh':'k','c':'c','ch':'c','j':'c','jh':'c','t':'t','th':'t','d':'t','dh':'t'}
def cg(v):return E.BASE[v],E.GRADE[v]
def tell(s):
    """the pieces of a word in plain words: [(piece, what it says)]"""
    k,*t=s.split();o=[];join=lambda *x:', '.join(y for y in x if y)
    if k in 'rw':return [(t[0],meaning(t[0]) if N(t[0]) in WORDS else '')]
    i=0
    while t[i].endswith('-'):
        f=N(t[i][:-1]);c=[x for x in FRONT if x in f][0];v=f.replace(c,'');a,g=cg(v);o.append((t[i],join('the speaker '+FRONT[c],WAY[a],FORCE[g])));i+=1
    t=t[i:];will=bool(o) and 'wills' in o[-1][1]
    root=lambda r:[(x,meaning(x) if N(x) in WORDS else 'the link' if N(x) in E.F.V else '') for x in r.split('+')]
    if k=='v':
        last='u'
        for n,p in enumerate(t[:-1]):
            c,v,x=E.person(p,last if n<2 and not will else 'u');a,g=cg(v)
            if n==0:last=E.form(a,0)
            o.append((x,join(who(p,n>0 and c!='h',False) if c!='h' else 'nothing is named',(TIME if n==0 else OTIME)[a],SUBG[g] if n==0 else OBJG[g]) if n<2 else join(who(p,True,False),CASE[a],DEG[g])))
        return o+root(t[-1])
    if k=='n':
        o+=root(t[0])
        for p in t[1:]:
            c,v,x=E.person(p,'a')
            if v in 'ŭĭ':o.append((x,join(who(p,False,False),CASE[v])));continue
            a,g=cg(v);num={'':'','h':''};w={'t':'one','th':'two','d':'many','dh':'all'}.get(c) or who(p,False,False)
            sex={'M':'masculine','F':'feminine','N':'a thing'}.get((re.search('[MFN]',p) or ' ')[0],'')
            o.append((x,join(w,sex,GUNA[a] if g==1 else join(DEG[g],CASE[a]))))
        return o
    if k=='p':
        c,v,x=E.person(t[0],'a');a,g=cg(v);l=t[1];base=l[0]
        w='itself' if E.F.U.normalize('NFC',base)==c[0] or ROWK.get(l)==ROWK.get(c) and c[0] in 'kc' else WHERE.get(N(base),'')
        o+=[(x,join(who(t[0],False,False),'in its own way of being' if 0 else '',GUNA[a] if g==1 else join(DEG[g],CASE[a]))),(l,WHERE.get(N(l),'') or {'kh':'here, honoured','th':'yonder, honoured','ch':'in sight, honoured','g':'here, you too','d':'yonder, you too','b':'any, you too','bh':'any, honoured, you too','gh':'here, honoured, you too','j':'in sight, you too','ph':'any, honoured'}.get(l,''))];return o
    if k=='l':
        c,v,x=E.person(t[0],'a');a,g=cg(v);b,h=cg(N(t[2]));return o+[(x,join('no person' if c=='h' else who(t[0],False,False),TIME[a],SUBG[g]))]+root(t[1])+[(t[2],join(OTIME[b],OBJG[h]))]
