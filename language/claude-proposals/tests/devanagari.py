"""Aim in extended Devanagari, a trial. Letters to script and back.
Run from the main folder: python3 language/claude-proposals/tests/devanagari.py [WORD ...]
With no word: every Aim word on the readme goes there and back, and no two may be written alike.
Two spellings: as heard (kûntu̱ṅguk), or as built, with ṁ and ḥ kept (kûṁtu̱ṁguk). heard() turns the second into the first."""
import os,re,sys,unicodedata as U
N=lambda s:U.normalize('NFC',s);D=lambda s:U.normalize('NFD',s)
CONS=dict(zip(map(N,'k kh g gh ṅ c ch j jh ñ ṭ ṭh ḍ ḍh ṇ t th d dh n p ph b bh m ṯ ṯh ḏ ḏh ṉ y r l w ḻ ṟ ḷ ś ṣ s ž ẓ z h ħ v ʔ q γ ġ ʕ x f'.split()),
 'क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म त़ थ़ द़ ध़ ऩ य र ल व ऴ ऱ ळ श ष स श़ ष़ ज़ ह ह़ व़ ॽ क़ ग़ घ़ अ़ ख़ फ़'.split()))
CONS={k:D(v) for k,v in CONS.items()}
VOW={N(k):(a,b) for k,a,b in [('a','अ',''),('ā','आ','ा'),('i','इ','ि'),('ī','ई','ी'),('u','उ','ु'),('ū','ऊ','ू'),('r̥','ऋ','ृ'),('r̥̄','ॠ','ॄ'),('l̥','ऌ','ॢ'),('l̥̄','ॡ','ॣ'),('ĕ','ऎ','ॆ'),('e','ए','े'),('ŏ','ऒ','ॊ'),('o','ओ','ो'),('ai','ऐ','ै'),('au','औ','ौ'),('ĭ','ऍ','ॅ'),('ŭ','ऑ','ॉ')]}
PITCH={'\u0302':'\u1CDA','\u0331':'\u0952','\u0300':'\u0951'}      # dirgha svarita, anudatta, svarita
VIR='्';BREATH='ऽ';MARK={'ṁ':'ं','ḥ':'ः'}
ck=sorted(CONS,key=len,reverse=True);vk=sorted(VOW,key=len,reverse=True)
def split(w):                                             # letters: [(kind, letter, pitch)]
    s=D(N(w));out=[];i=0
    while i<len(s):
        j=i+1
        while j<len(s) and U.combining(s[j]):j+=1
        b,m=s[i],s[i+1:j];p=''
        ring='\u0325' in m
        if b in 'aeiou' or ring:
            for x in PITCH:
                if x in m:p=x;m=m.replace(x,'')
            v=N(b+m)
            if v=='a' and j<len(s) and s[j] in 'iu' and not(j+1<len(s) and U.combining(s[j+1])):v+=s[j];j+=1
            assert v in VOW or v==N('ă'),(w,v)
            out.append(('ă' if v==N('ă') else 'v',v,p))
        else:
            c=N(b+m)
            if c in ('ṁ','ḥ'):out.append(('m',c,''))
            else:
                if j<len(s) and s[j]=='h' and c+'h' in CONS:c+='h';j+=1
                assert c in CONS,(w,c);out.append(('c',c,''))
        i=j
    return out
def deva(w):
    L=split(w);o='';open_=False                            # open_: a consonant waits for its vowel
    for n,(k,x,p) in enumerate(L):
        if k=='c':o+=(VIR if open_ else '')+CONS[x];open_=True
        elif k=='v':
            o+=VOW[x][1] if open_ else VOW[x][0];open_=False
            if p and n+1<len(L) and L[n+1][0]=='m':L[n+1]=('m',L[n+1][1],p)   # the dot is written before the pitch
            elif p:o+=PITCH[p]
        elif k=='ă':o+=(VIR if open_ else '')+BREATH;open_=False
        else:o+=MARK[x]+(PITCH[p] if p else '')
    return o+(VIR if open_ else '')
def roman(s):
    s=D(s);bc={v:k for k,v in CONS.items()};iv={a:k for k,(a,b) in VOW.items()};mv={b:k for k,(a,b) in VOW.items() if b};bp={v:k for k,v in PITCH.items()};bm={v:k for k,v in MARK.items()}
    o='';i=0
    while i<len(s):
        c=s[i:i+2] if s[i+1:i+2]=='़' else s[i];i+=len(c)
        if c==BREATH:o+='ă';continue
        if c in bm:o+=bm[c];continue
        if c in bc:
            o+=bc[c];n=s[i:i+1]
            if n==VIR:i+=1;continue
            v='a'
            if n in mv:v=mv[n];i+=1
        else:v=iv[c]
        m='';p=''
        if s[i:i+1] in bm:m=bm[s[i]];i+=1
        if s[i:i+1] in bp:p=bp[s[i]];i+=1
        if p:v=D(v);k=1+len(re.match('[\u0325\u0304\u0306]*',v[1:])[0]);v=v[:k]+p+v[k:]
        o+=v+m
    return N(o)
def heard(w):                                             # J3: ṁ and ḥ take the shape of the next sound
    L=split(w);o='';ROW={**{c:'ṅ' for c in 'k kh g gh ṅ'.split()},**{c:'ñ' for c in 'c ch j jh ñ'.split()},**{N(c):'ṇ' for c in 'ṭ ṭh ḍ ḍh ṇ'.split()},**{c:'n' for c in 't th d dh n'.split()},**{c:'m' for c in 'p ph b bh m'.split()},**{N(c):'ṉ' for c in 'ṯ ṯh ḏ ḏh ṉ'.split()}}
    for n,(k,x,p) in enumerate(L):
        nx=L[n+1] if n+1<len(L) else None
        if x=='ṁ' and nx:x='m' if nx[0]=='v' else ROW.get(nx[1],'ṁ')
        elif x=='ḥ' and nx:
            c=nx[1];hard={'k':'x','c':'ś','ṭ':'ṣ','t':'s',N('ṯ'):'s','p':'f'}
            if c.rstrip('h') in hard:x=hard[c.rstrip('h')]
            elif c in map(N,'ś ṣ s'.split()):x=c
            elif c in 'qʔħ':x='ħ'
            elif o.endswith('a'):o=o[:-1]+'o';x=''
            else:x='r'
        if p:v=D(x);k2=1+len(re.match('[\u0325\u0304\u0306]*',v[1:])[0]);x=v[:k2]+p+v[k2:]
        o+=x
    return N(o)
if __name__=='__main__':
    if sys.argv[1:]:
        for w in sys.argv[1:]:print(w,heard(w),deva(w),roman(deva(w)),sep='   ')
        sys.exit()
    import readme_forms as F
    t=N(open('README.md',encoding='utf-8').read());W=set();skip=set()
    for w in re.findall(r"[^\W\d_](?:[^\W\d_]|[\u0300-\u036f])*",t):
        if re.search('[^a-zA-Z]',w) and w==w.lower():
            try:split(w);W.add(w)
            except AssertionError:skip.add(w)
    W|=set(F.CORE)|set(F.NUM)|set(F.PER)|set(F.ROOTS)|{N(p+c) for p in F.PRO for c in ['']}|set(F.C2)|set(F.INF)
    seen={};bad=[]
    for w in W:
        d=deva(w)
        if roman(d)!=w:bad.append((w,d,roman(d)))
        if seen.setdefault(d,w)!=w:bad.append(('alike',w,seen[d]))
    print(f'{len(W):,} words there and back, {len(bad)} wrong',bad[:8]);print('not Aim, left out:',*sorted(skip))
    S='kûṁtu̱ṁguk ʕaṁtûṁtu̱ṁguk γuṁʕaṁtûṁḏûṁguk aḥtûṁtu̱ṁguk aḥkûṁtu̱ṁguk aḥgûṁtu̱ṁguk r̥ḥtûṁtu̱ṁguk ħiṁcu̱ṁguk tĕ̂ṁhĕṁguk saṁguk iḥhaguṅka qaṁaḥtûṁtu̱ṁguk'.split()
    for w in map(N,S):assert roman(deva(w))==w,(w,roman(deva(w)));assert heard(w) in t or heard(w)==N('irhaguṅka'),heard(w)
    print(len(S),'words as built: there and back, and heard as the readme says')
