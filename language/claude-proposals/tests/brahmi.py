"""Aim in Brahmi (northern and Tamil) with Hebrew, a trial. Letters to script and back.
Run from the main folder: python3 language/claude-proposals/tests/brahmi.py [WORD ...]
Brahmi: every sound that a root may hold, with ṁ and ḥ. Hebrew: the sounds that are only grammar.
A Hebrew letter holds no vowel, so the vowel after it is a full Brahmi letter. The half-beats ă ĭ ŭ are Hebrew too,
and take the place of the a in the Brahmi letter before them."""
import re,sys
from devanagari import split,heard,N,D
B=lambda *x:[chr(0x11000+i) for i in x]
DOT='\u0323';VIR='\U00011046'
BR=dict(zip(map(N,'k kh g gh ṅ c ch j jh ñ ṭ ṭh ḍ ḍh ṇ t th d dh n p ph b bh m y r l w ś ṣ s ḷ ḻ ṟ ṉ'.split()),B(*range(0x13,0x33),0x34,0x35,0x36,0x37)))
BR.update({N(a):BR[N(b)]+DOT for a,b in zip('ṯ ṯh ḏ ḏh ž ẓ z'.split(),'t th d dh ś ṣ s'.split())})
HE={'h':'ה','ħ':'ח','v':'ב','ʔ':'א','q':'ק','γ':'ג',N('ġ'):'ע׳','ʕ':'ע'}
HALF={N('ă'):'א\u05B2',N('ĭ'):'י\u05B0',N('ŭ'):'ו\u05B0'}        # hataf patah; shva
VOW={N(v):(l,s) for v,l,s in zip('a ā i ī u ū r̥ r̥̄ l̥ l̥̄ e ai o au ĕ ŏ'.split(),B(*range(5,19),0x71,0x72),['']+B(0x38,*range(0x3a,0x46),0x73,0x74))}
PITCH={'\u0302':'\u030E','\u0331':'\u0332','\u0300':'\u030D'}     # two strokes above, a line below, one stroke above
MARK={'ṁ':'\U00011001','ḥ':'\U00011002'}
def parts(w):                                             # [(script, text, letters)]: one item for each written cluster
    L=split(w);o=[];i=0
    while i<len(L):
        k,x,p=L[i];i+=1
        if x in HALF:o.append(('he',HALF[x],x));continue
        if k=='c' and x in HE:o.append(('he',HE[x],x));continue
        if k=='m':o.append(('br',MARK[x],x));continue
        if k=='c':
            t=BR[x];r=x
            if i<len(L) and L[i][1] in HALF:o.append(('br',t,r));continue
            if i<len(L) and L[i][0]=='v':_,v,p=L[i];i+=1;t+=VOW[v][1];r+=v
            else:o.append(('br',t+VIR,r));continue
        else:t=VOW[x][0];r=x
        if i<len(L) and L[i][0]=='m':t+=MARK[L[i][1]];r+=L[i][1];i+=1
        o.append(('br',t+(PITCH[p] if p else ''),r))
    return o
def write(w):return ''.join(t for _,t,_ in parts(w))
def roman(s):
    b={v:k for k,v in BR.items()};h={v:k for k,v in HE.items()};hf={v:k for k,v in HALF.items()};l={a:k for k,(a,_) in VOW.items()};sg={a:k for k,(_,a) in VOW.items() if a};pt={v:k for k,v in PITCH.items()};mk={v:k for k,v in MARK.items()}
    o='';i=0
    while i<len(s):
        if s[i:i+2] in hf:o+=hf[s[i:i+2]];i+=2;continue
        two=s[i:i+2]
        if two in h or s[i] in h:c=two if two in h else s[i];o+=h[c];i+=len(c);continue
        if s[i] in mk:o+=mk[s[i]];i+=1;continue
        if s[i] in l:v=l[s[i]];i+=1
        else:
            c=two if two in b else s[i];o+=b[c];i+=len(c)
            if s[i:i+1]==VIR:i+=1;continue
            if s[i:i+2] in hf:continue
            v='a'
            if s[i:i+1] in sg:v=sg[s[i]];i+=1
        m=''
        if s[i:i+1] in mk:m=mk[s[i]];i+=1
        if s[i:i+1] in pt:
            p=pt[s[i]];i+=1;v=D(v);k=1+len(re.match('[\u0325\u0304\u0306]*',v[1:])[0]);v=v[:k]+p+v[k:]
        o+=v+m
    return N(o)
if __name__=='__main__':
    if sys.argv[1:]:
        for w in sys.argv[1:]:print(w,write(w),roman(write(w)),sep='   ')
        sys.exit()
    import readme_forms as F
    t=N(open('README.md',encoding='utf-8').read());W=set()
    for w in re.findall(r"[^\W\d_](?:[^\W\d_]|[\u0300-\u036f])*",t):
        if re.search('[^a-zA-Z]',w) and w==w.lower():
            try:write(w);W.add(w)
            except (AssertionError,KeyError):pass         # Hindi words, Panini's lṛṭ, and x f, which are written as ḥ here
    W|=set(F.CORE)|set(F.NUM)|set(F.PER)|set(F.ROOTS)|set(F.PRO)|set(F.C2)|set(F.INF)
    W|=set(map(N,'kûṁtu̱ṁguk ʕaṁtûṁtu̱ṁguk γuṁʕaṁtûṁḏûṁguk aḥtûṁtu̱ṁguk ħiṁcu̱ṁguk saṁguk qaṁaḥtûṁtu̱ṁguk ʔaṁhaguṅka'.split()))
    seen={};bad=[]
    for w in W:
        d=write(w)
        if roman(d)!=w:bad.append((w,roman(d)))
        if seen.setdefault(d,w)!=w:bad.append(('alike',w,seen[d]))
    he=sum(any(k=='he' for k,_,_ in parts(r)) for r in F.CORE+F.NUM if 'ă' not in r)
    print(f'{len(W):,} words there and back, {len(bad)} wrong',bad[:8],f'| single roots with a Hebrew letter: {he}')
