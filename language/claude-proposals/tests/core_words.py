"""The core words and the numbers: are they built by the rules, and is each one different?
Run from the main folder: python3 language/claude-proposals/tests/core_words.py [N]
Checks: every word comes from one of the 169 pure roots; no two words are alike; no word is a number;
every number from 0 to N (default 99,999), and 200,000 larger ones up to 14 digits, builds one word and is read back."""
import os,random,re,sys,unicodedata as U
N=lambda s:U.normalize('NFC',s);HERE=os.path.dirname(os.path.abspath(__file__))
STOPS={'k':'k kh g gh ṅ','c':'c ch j jh ñ','ṭ':'ṭ ṭh ḍ ḍh ṇ','t':'t th d dh n','p':'p ph b bh m','ṯ':'ṯ ṯh ḏ ḏh ṉ'}
OPS=['plain','breath','voice','voice and breath','nose']
CONS={N(x):(N(r),OPS[i]) for r,g in STOPS.items() for i,x in enumerate(g.split())}
CONS.update({N(x):(N(x),'plain') for x in 'y r l w ś ṣ s'.split()});CONS.update({N(a):(N(b),'voice') for a,b in zip('ḻ ṟ ḷ ž ẓ z'.split(),'y r l ś ṣ s'.split())})
VOW=[N(v) for v in 'a i u r̥ l̥ ĕ ŏ ā ī ū r̥̄ l̥̄ e o ai au'.split()]
PLACE=VOW[:14]                                            # units, tens, hundreds ... the order of the vowels
FINGER=[N(x) for x in 't th d dh n'.split()]              # one to five: the columns
def digit(d,place):return N(FINGER[(d-1)%5]+PLACE[place]+('s' if d<6 else 'z')) if d else N('naz')
def link(a,b):return a+'ă'+b[0]+b                         # F2, J5
def number(n):
    if n==0:return N('naz')
    s=str(n);w=[digit(int(d),len(s)-1-i) for i,d in enumerate(s) if d!='0'];o=w[0]
    for x in w[1:]:o=link(o,x)
    return o
DIG={digit(d,p):d*10**p for p in range(14) for d in range(1,10)}
def read(w):
    if w==N('naz'):return 0
    p=w.split('ă');return sum(DIG[x if i==0 else x[1:]] for i,x in enumerate(p))
def take(w):                                              # a short root, back to its pure root
    C='|'.join(sorted(CONS,key=len,reverse=True));V='|'.join(sorted(VOW,key=len,reverse=True))
    m=re.fullmatch(f'({C})({V})({C})',N(w));return m and (CONS[m[1]][0]+'-'+CONS[m[3]][0],CONS[m[1]][1],m[2],CONS[m[3]][1])
def mix(core):                                            # the core words and some numbers, with everything the grammar puts around them
    import readme_forms as F
    S=[(w,) for w in core]+[(number(n),) for n in (*range(0,21),100,365,2026)];base=[s[0] for s in S]
    S+=[(F.comp(a,l,b),a,l,b) for a in base for l in F.LINK for b in base if not(l=='ă' and a in made_num and b in made_num)]
    W={};bad={}
    def add(w,*t):
        if W.setdefault(N(w),t)!=t:bad[N(w)]=(W[N(w)],t)
    P=list(F.PER);plain={N(c+v) for c in F.CONS for v in F.V}      # with no pitch said
    for k,s in enumerate(S):
        w=s[0];t=s[1:] or s;ns=F.nasal(w);add(F.close(w),t);add(ns+'a',t,'-a')
        for e in ('ŭ','ĭ')+tuple(F.V):
            for c in F.CONS if len(s)==1 else F.CONS[k%12::12]:add(ns+'ŭ'+c+e,t,'noun',c,e)
        for i in range(k%97,len(P),97 if len(s)==1 else 977):
            p=P[i]
            if p not in plain:
                v=F.V[i%42];add(ns+'ŭ'+p,t,'noun pitch',p);add(F.u(p)+ns+v,'describer',p,t,v)
            o=P[(i*31+k)%len(P)];x=F.u(o)+F.nas(w)+w;add(F.close(F.u(p)+F.nas(x)+x),'verb',p,o,t)
        for v in F.V[k%5::5]:add('h'+F.u(v)+ns+v,'no person',v,t)
    print(f'mix: {len(W):,} words, {len(bad):,} with two readings',list(bad.items())[:5])
made_num={number(n) for n in (*range(0,21),100,365,2026)}
if __name__=='__main__':
    words=[l.rstrip('\n').split('\t') for l in open(HERE+'/core_words.tsv',encoding='utf-8')]
    core={N(a+'-'+b) for a,b,_ in (l.split('\t') for l in open(HERE+'/core_roots.tsv',encoding='utf-8'))};assert len(core)==169
    seen={}
    for e,w,why in words:
        w=N(w);assert w not in seen,(w,e,seen[w]);seen[w]=e
        for i,x in enumerate(w.split('ă')):
            t=take(x[1:] if i else x);assert t and t[0] in core,(w,x)
            assert N(x[1:] if i else x) not in DIG,(w,'is a number');print(f'{e:26}{w:12}',*t,sep='  ')
    top=int(sys.argv[1]) if sys.argv[1:2] and sys.argv[1].isdigit() else 99999;random.seed(1)
    ns=set(range(top+1))|{random.randrange(10**random.randint(5,14)) for _ in range(200000)};made={}
    for n in ns:
        w=number(n);assert w not in made,(n,made[w],w);made[w]=n;assert read(w)==n
        p=w.split('ă');assert all(a!=b[1:] for a,b in zip(p,p[1:])),w      # never a sound-picture
    assert not set(made)&set(seen)
    print(len(words),'core words, all different |',len(DIG)+1,'digit words |',len(ns),'numbers, each one word, each read back')
    if 'mix' in sys.argv:mix([N(w) for _,w,_ in words if 'ă' not in w]);sys.exit()
    print(*(f'{n} {number(n)}' for n in (1,2,3,4,5,6,7,8,9,0,10,11,12,20,21,100,360,365,1000,2026,99999)),sep='\n')
