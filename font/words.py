"""Draws the Aim words of each part of the readme, the script above the Roman, and puts the picture at the end of the part.
A readme on GitHub cannot use a font, so the words are pictures. The script has each word as it is built (F.reads), with ṁ and ḥ.
Run from the main folder, after build.py: python font/words.py. Needs fontTools and hb-shape. Safe to run again."""
import json,os,re,subprocess,sys
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
sys.path.insert(0,'language/claude-proposals/tests')
import readme_forms as F
FONT='font/Aim-Regular.ttf';OUT='language/words';SKIP=('14.','15.')   # wrong forms on purpose, and the index
SIZE,PAD,ROW,WIDTH,GAP=30,18,78,900,26
INK,SOFT,PAPER='#1c1b19','#6b675f','#faf9f6'
L="A-Za-zāīūĕŏăĭŭṅñṇṉṁḥṭḍṯḏśṣžẓṟḻḷħγġʔʕâîûôêàìùòèḹṝ\u0300\u0302\u0304\u0325\u0331\u0306"
font=TTFont(FONT);glyphs=font.getGlyphSet();order=font.getGlyphOrder();k=SIZE/font['head'].unitsPerEm
def shape(words):
    out=subprocess.run(['hb-shape','--output-format=json','--no-clusters',FONT],input='\n'.join(w.replace('γ','ɣ') for w in words),capture_output=True,text=True,check=True).stdout
    return [json.loads(l) for l in out.splitlines()]
def words(text):                                         # the whole words set in bold or italics, in order
    o=[]
    for m in re.finditer(r'\*{1,3}([^*\n]+)\*{1,3}',text):
        for w in re.findall(f'[{L}]+',F.N(m[1])):
            if (re.search('[^A-Za-z]',w) or w in ('guk','kuk','kug')) and w not in o and F.reads(w):o.append(w)
    return o
def picture(ws,title):
    runs=shape([F.reads(w)[1] for w in ws]);wide=[max(sum(g['ax'] for g in r)*k,len(F.U.normalize('NFD',w))*6.6) for r,w in zip(runs,ws)]
    n=max(1,min(len(ws),int((WIDTH-2*PAD+GAP)//(max(wide)+GAP))));col=(WIDTH-2*PAD)/n;rows=-(-len(ws)//n);h=rows*ROW+PAD
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {h}" width="{WIDTH}" height="{h}" role="img"><title>{title}</title>',
       f'<rect width="{WIDTH}" height="{h}" rx="10" fill="{PAPER}"/>',f'<g font-family="Helvetica Neue,Arial,sans-serif" font-size="13" fill="{SOFT}">']
    for i,(r,w) in enumerate(zip(runs,ws)):
        x0=PAD+i%n*col;y0=PAD+i//n*ROW;x=0;d=[]
        for g in r:
            name=order[g['g']] if isinstance(g['g'],int) else g['g'];pen=SVGPathPen(glyphs,lambda v:f'{v:.0f}');glyphs[name].draw(pen)
            if pen.getCommands():d.append(f'<path transform="translate({x+g["dx"]},{g["dy"]})" d="{pen.getCommands()}"/>')
            x+=g['ax']
        o.append(f'<g fill="{INK}" transform="translate({x0:.1f},{y0+32}) scale({k:.4f},{-k:.4f})">{"".join(d)}</g><text x="{x0:.1f}" y="{y0+59}">{w}</text>')
    return '\n'.join(o)+'\n</g>\n</svg>\n'
t=open('README.md',encoding='utf-8').read()
t=re.sub(r'!\[[^\]]*\]\('+OUT+r'/[^)]*\)\n\n','',t)       # take out the pictures of the last run
parts=re.split(r'(?m)^(?=#{1,3} )',t);os.makedirs(OUT,exist_ok=True);made=set();shown=set();big=''
for i,p in enumerate(parts):
    head=p.split('\n',1)[0];m=re.match(r'## (\S+)',head);big=m[1] if m else big
    ws=[] if big in SKIP else words(p)
    if not ws or (len(ws)==1 and ws[0] in F.ROOTS):continue  # nothing, or one bare root
    name=re.sub(r'[^a-z0-9]+','-',re.sub(r'[*]','',head).lower()).strip('-')+'.svg';title='In the script: '+re.sub(r'^[#\s\d.]+|\*','',head)
    assert name not in made,name;made.add(name);shown.update(ws)
    open(f'{OUT}/{name}','w',encoding='utf-8').write(picture(ws,title))
    body=p.rstrip('\n');tail=p[len(body):];j=body.rfind('\nMore:');end=''
    if j>0 and '\n' not in body[j+1:]:end=body[j+1:];body=body[:j].rstrip('\n')
    parts[i]=f'{body}\n\n![{title}]({OUT}/{name})\n\n{end+tail if end else tail[2:]}'
new=''.join(parts);open('README.md','w',encoding='utf-8').write(new)
for f in set(os.listdir(OUT))-made:print('no longer used:',f)
print(len(made),'pictures |',len(shown),'words | only in the index:',' '.join(w for w in words(new.split('\n## 15.')[1]) if w not in shown) or 'none')
