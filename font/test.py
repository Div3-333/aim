"""Types every Aim word in the font, in Roman and with plain keys, and reads the letters back.
The keys go through the converter of the typing page too. Needs hb-shape (HarfBuzz) and node.
Run from the main folder: python3 font/test.py"""
import json,os,re,subprocess,sys,tempfile,unicodedata as U
sys.path.insert(0,'language/claude-proposals/tests')
import readme_forms as F
from devanagari import split
N=lambda s:U.normalize('NFC',s)
t=N(open('README.md',encoding='utf-8').read());W=set()
for w in re.findall(r"[^\W\d_](?:[^\W\d_]|[\u0300-\u036f])*",t):
    if re.search('[^a-zA-Z]',w) and w==w.lower():
        try:
            if not any(x in ('x','f') for _,x,_ in split(w)):W.add(w)      # x and f are heard, and written as ḥ
        except (AssertionError,KeyError):pass                             # words of other languages
W|={F.built(w) for w in W if F.reads(w)}               # the same words as they are built, with ṁ and ḥ
W|=set(F.CORE)|set(F.NUM)|set(F.PER)|set(F.ROOTS)|set(F.PRO)|set(F.C2)|set(F.INF)
C='k kh g gh ṅ c ch j jh ñ ṭ ṭh ḍ ḍh ṇ t th d dh n p ph b bh m ṯ ṯh ḏ ḏh ṉ ʔ q γ ġ ʕ y r l w ḻ ṟ ḷ ś ṣ s ž ẓ z h ħ v'.split()
V='a ā i ī u ū r̥ r̥̄ l̥ l̥̄ e ai o au ă ĭ ŭ ĕ ŏ'.split()
def pitch(v,p):d=U.normalize('NFD',v);k=1+len(re.match('[\u0325\u0304\u0306]*',d[1:])[0]);return d[:k]+p+d[k:]
W|={N(c+pitch(v,p)+m) for c in C+[''] for v in V for p in ('','\u0302','\u0331','\u0300') for m in ('','ṁ','ḥ')}|set(C)
W=sorted(map(N,W));P={'pM':'\u0302','pN':'\u0300','pF':'\u0331','dotM':'ṁ','dotsH':'ḥ'}
def read(line):
    o=[]
    for g in line.strip()[1:-1].split('|'):
        if g in('pM','pN','pF'):o[-1]=pitch(o[-1],P[g]);continue
        if g in P:o.append(P[g]);continue
        for x in g.split('.'):
            if x=='a':o.append('a');continue
            assert x.startswith('a_'),(g,line);o.append(''.join(chr(int(h,16)) for h in x.split('_')[1:]))
    return N(''.join(o))
KEY={N(v).replace('ɣ','γ'):k for k,v in json.load(open('keyboard/keys.json',encoding='utf-8')).items()}
def keys(w,late=False):                                  # the plain keys for a word; late: the pitch of ai after the i
    o=''
    for _,x,p in split(w):
        b,h=(x[:-1],'h') if len(x)>1 and x[-1]=='h' else (x,'');k=KEY.get(b,b)+h;p=KEY[p] if p else ''
        o+=x[0]+p+x[1] if x in('ai','au') and not late else k+p
    return o
FORMS={'Roman, joined accents':lambda w:w,'Roman, loose accents':lambda w:U.normalize('NFD',w),'plain keys':keys,'plain keys, late pitch':lambda w:keys(w,True),'private code points':lambda w:''.join(chr(0xE000+(ord(c) if ord(c)<0x400 else ord(c)-0x1A00)) for c in w.replace('γ','ɣ'))}
bad=0
js='const fs=require("fs");const KEYS=JSON.parse(fs.readFileSync("keyboard/keys.json","utf8"));'+open('keyboard/convert.js',encoding='utf-8').read()+'process.stdout.write(fs.readFileSync(0,"utf8").split("\\n").map(toRoman).join("\\n"))'
for late in (False,True):
    out=subprocess.run(['node','-e',js],input='\n'.join(keys(w,late) for w in W),capture_output=True,text=True,check=True).stdout.split('\n')
    assert len(out)==len(W);wrong=[(w,keys(w,late),o) for w,o in zip(W,out) if N(o).replace('ɣ','γ')!=w];bad+=len(wrong)
    print(f'converter: {len(W):,} words from keys to Roman, {len(wrong)} wrong',wrong[:6])
for form,f_ in FORMS.items():
    with tempfile.NamedTemporaryFile('w',suffix='.txt',encoding='utf-8') as f:
        f.write('\n'.join(f_(w).replace('γ','ɣ') for w in W));f.flush()
        out=subprocess.run(['hb-shape','--no-positions','--no-clusters','font/Aim-Regular.ttf','--text-file',f.name],capture_output=True,text=True,check=True).stdout.splitlines()
    assert len(out)==len(W);wrong=[(w,read(l)) for w,l in zip(W,out) if read(l)!=w];bad+=len(wrong)
    print(f'{form}: {len(W):,} words typed and read back, {len(wrong)} wrong, {len(W)-len(set(out))} written alike',wrong[:6])
sys.exit(bool(bad))
