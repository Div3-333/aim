"""Draws the Aim font from lines and arcs, and writes Aim-Regular.ttf beside this file.
Needs: pip install fonttools shapely. Run: python3 font/build.py
Type Aim in Roman letters, or with the plain keys of ../keyboard/keys.json; the font turns both into the script. Nothing is copied from another font.
Units: 100 to an em. A letter is 66 high and stands on 0."""
import itertools,json,math,os,unicodedata as U
from shapely.geometry import LineString,Point,Polygon,box
from shapely.ops import unary_union
from shapely.affinity import scale,translate
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
W=7.4;H=66;DOT=5.2;SIDE=6.5;STEP=19;GAP=13;UP=17;BALL=9          # line width, height, dot radius, space at each side, length of a sign, between two strokes, the end of i, the point of a half-beat
def arc(cx,cy,rx,ry,a,b):
    n=max(6,int(abs(b-a)/8));return [(cx+rx*math.cos(math.radians(a+(b-a)*i/n)),cy+ry*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
def L(*p):return LineString(p).buffer(W/2,cap_style='flat',join_style='mitre')
def C(p):return LineString(p).buffer(W/2,cap_style='flat',join_style='round')
def O(cx,cy,r):return Point(cx,cy).buffer(r+W/2).difference(Point(cx,cy).buffer(r-W/2))
def P(x,y,r=DOT):return Point(x,y).buffer(r)
J=lambda *s:unary_union(s)
T=H-W/2;F=W/2                                     # middle of the top line and of the foot line
hook=lambda x0,x1,top,end:C([(x0,top),(x0,17)]+arc((x0+x1)/2,17,(x1-x0)/2,17-F,180,360)+[(x1,end)])
OVAL=Polygon(arc(25,33,21,29.3,0,360)).exterior.buffer(W/2)
CON={
'k':J(L((20,0),(20,H)),L((0,33),(40,33))),
'kh':C([(28,0),(28,46)]+arc(15,46,13,T-46,0,180)+[(2,40)]),
'g':L((0,0),(20,H-2),(40,0)).intersection(box(-9,0,99,H)),
'gh':J(hook(4,38,H,30),L((21,0),(21,46))),
'ṅ':L((30,T),(4,T),(4,F),(30,F)),
'c':J(L((30,0),(30,H)),C([(30,36)]+arc(18,19.8,14,16,90,270)+[(30,F)])),
'ch':J(L((20,0),(20,H)),O(20,22,16)),
'j':J(C(arc(20,49,16,13.3,60,270)),C(arc(20,19.5,17,16,90,300))),
'jh':J(L((4,0),(4,H)),L((4,30),(30,30),(30,H))),
'ñ':J(L((0,T),(14,T),(14,0)),L((14,36),(34,36),(34,0))),
'ṭ':C(arc(30,33,26,29.3,75,285)),
'ṭh':OVAL,
'ḍ':L((30,H),(30,33),(4,33),(4,0)),
'ḍh':C([(26,H),(26,46)]+[(18,36)]+arc(20,19.8,16,16,100,390)+arc(24,22,9,8,40,190)),
'ṇ':J(L((0,T),(34,T)),L((17,T),(17,F)),L((0,F),(34,F))),
't':J(L((21,H),(21,34)),L((2,0),(21,36),(40,0))),
'th':J(OVAL,P(25,33,6)),
'd':C([(5,H),(5,52),(12,52)]+arc(12,34,17,18,90,-90)+[(5,16),(5,0)]),
'dh':C([(4,F),(4,T),(12,T)]+arc(12,33,24,29.3,90,-90)+[(0,F)]),
'n':J(L((20,0),(20,H)),L((0,F),(40,F))),
'p':hook(4,36,H,26),
'ph':C([(4,H),(4,17)]+arc(20,17,16,17-F,180,390)+arc(26,24,8,7,30,215)),
'b':L((22,8),(4,8),(4,54),(42,54),(42,8),(20,8)),
'bh':J(L((4,0),(4,38),(42,38),(42,H)),L((26,38),(26,0))),
'm':J(O(21,18,14.5),C([(4,H)]+arc(21,54,16,21.5,190,350)+[(38,H)])),
'y':J(L((26,2),(26,H)),C([(4,34),(4,16)]+arc(15,16,11,12.3,180,360)),C(arc(37,16,11,12.3,180,360)+[(48,34)])),
'r':C([(9+6.2*math.sin(i/24*math.pi*4),H*i/24) for i in range(25)]),
'l':C([(38,H),(38,17)]+arc(25,17,13,17-F,0,-180)+[(12,32),(0,32)]),
'w':J(O(20,20,16),L((20,34),(20,H))),
'ś':J(L((2,0),(21,H-2),(40,0)),L((21,0),(21,H-8))).intersection(box(-9,0,99,H)),
'ṣ':J(hook(5,37,H,34),L((5,34),(27,50))),
's':J(L((4,0),(4,38),(22,38)),C([(20,H),(20,17)]+arc(33,17,13,17-F,180,360)+[(46,34)])),
'ḻ':J(O(24,46,15),L((24,H),(24,20),(4,20),(4,0))),
'ṟ':J(C(arc(22,51,14,11.3,40,270)+[(26,39.7)]),L((21,41),(21,30)),L((2,0),(21,33),(40,0))),
'ḷ':J(L((32,H),(32,36),(8,36),(8,8)),P(8,8,9.5)),
'ṉ':J(L((0,F),(40,F)),C([(14,F),(14,48)]+arc(27,48,13,T-48,180,0)+[(40,36)])),
'ʔ':J(L((2,H),(42,0)),C([(38,H),(38,50),(26,28)]),C([(16,48),(6,30),(6,0)])),
'q':J(L((0,T),(38,T),(38,48),(25,4)),L((8,42),(8,-20))),
'γ':J(C([(4,T),(14,T)]+arc(14,46,9,16.3,90,0)+[(27,0)]),L((25,24),(2,2))),
'ʕ':J(C([(38,H),(38,26)]+arc(16,26,22,22.3,0,-80)+[(0,F)]),L((5,H),(19,6))),
'h':J(L((0,T),(38,T),(38,0)),L((7,40),(7,0))),
'ħ':L((4,0),(4,T),(38,T),(38,0)),
'v':J(L((2,T),(33,T),(33,F)),L((0,F),(46,F))),
}
# a shadow is its partner in a mirror: left to right, or upside down where left and right are the same
def mirror(g,x=-1,y=1):h=scale(g,x,y,origin=(0,0));return translate(h,-h.bounds[0],H if y<0 else 0)
for a,b in zip('ḏ ḏh ẓ z ġ'.split(),'d dh ṣ s γ'.split()):CON[a]=mirror(CON[b])
for a,b in zip('ṯ ž'.split(),'t ś'.split()):CON[a]=mirror(CON[b],1,-1)
CON['ṯh']=J(OVAL,L((4,33),(46,33)))                      # a circle is its own mirror, so its point becomes a line
A=J(L((34,0),(34,H)),L((2,H),(33,33),(2,0)))
VOW={'a':A,'ā':J(A,L((34,33),(52,33))),'i':J(P(5,52,6),P(5,14,6),P(32,33,6)),'ī':J(P(5,33,6),L((25,0),(25,H)),P(45,33,6)),
'u':L((4,H),(4,F),(32,F)),'ū':J(L((4,H),(4,F),(32,F)),L((4,22),(32,22))),
'r̥':J(L((2,0),(36,H)),L((2,H),(36,0))),'r̥̄':J(L((2,0),(36,H)),L((2,H),(32,8),(50,8))),
'l̥':C([(5,50)]+arc(18,48,13,14.3,165,-30)+[(8,18)]+arc(18,15,13,11.3,170,350)),
'e':Polygon([(4,6),(4,60),(40,33)]).exterior.buffer(W/2,join_style='mitre'),'o':L((0,T),(18,T),(18,F),(42,F))}
VOW['l̥̄']=J(VOW['l̥'],L((20,34),(42,34)));VOW['ai']=J(VOW['e'],L((-14,T),(6,T)));VOW['au']=J(VOW['o'],L((18,26),(38,26)))
HALF=dict(zip('ă ĭ ŭ ĕ ŏ'.split(),'a i u e o'.split()))     # a half-beat has the sign of its vowel, ending in a point
def edge(g,y,side):                                      # where the ink ends at height y
    c=g.intersection(box(-99,y-1.5,199,y+1.5));return c.bounds[2] if side>0 else c.bounds[0]
# Where the signs join, as in the old inscriptions. Without an entry: the top for a, i, e, o, the foot for u and r̥.
# On n the right stroke is lower than in Brahmi, where no looks like ṇa, and nā like ṅr̥.
# R, E: the height of the right stroke (ā) and of the left one (e). O: both, in o and au. X: they start at this stem, not at the edge.
# D: the foot is round or flat, so u goes down from here. V: r̥ is at this height, from this stem.
AT={'kh':dict(R=54,E=26,O=26,X=28),'gh':dict(D=21),'ṅ':dict(R=33,E=33,X=4,D=26),'c':dict(D=20),'ch':dict(D=20),'j':dict(E=52,D=22),
'ñ':dict(R=50,E=36,X=14),'ṭ':dict(R=33,E=33,X=4,D=31),'ṭh':dict(R=42,D=25),'ḍh':dict(D=20),'ṇ':dict(R=44,E=44,X=17,D=30,V=(20,17)),
'th':dict(R=42,D=25),'dh':dict(R=46,D=15),'n':dict(R=T-17,D=36,V=(20,20)),'p':dict(D=20),'ph':dict(D=20),'b':dict(R=44,E=54,I=54,D=23,F=8),
'm':dict(D=21),'y':dict(D=37),'l':dict(D=25),'w':dict(D=20),'ṣ':dict(D=21),'s':dict(D=33),'ḻ':dict(R=46,E=46),'ṟ':dict(E=51),
'ṉ':dict(R=38,E=46,D=36,V=(20,14)),'ṯh':dict(R=42,D=25),'ḏh':dict(E=46,D=25),'ẓ':dict(D=20),'z':dict(D=17),'ʕ':dict(D=14),'v':dict(D=40,V=(20,33))}
def sign(c,g,v):                                         # the letter g with the sign of the vowel v
    a=AT.get(c,{});half=v in HALF;v=HALF.get(v,v);x0,y0,x1,_=g.bounds;m=(x0+x1)/2;s=[g];low=min(y0,0);foot=a.get('F',F)
    if v=='a':return J(g,P(m-10,low-14,6),P(m+10,low-14,6)),low-22              # ă: no stroke, so two points
    def bar(y,side,n,x=None,end=None):                    # n strokes from the letter to one side, ending in one line
        ys=[y] if n==1 else [y+4,y+4-GAP] if x is not None else [y,y-GAP] if y>30 else [y,y+GAP]
        e=[edge(g,k,side)-side*3 if x is None else x for k in ys];z=side*max(side*k for k in e)+side*(STEP+3)
        for k,q in zip(ys,e):s.append(L((q,k),(z,k)))
        if half:s.append(P(z+side*4,y,BALL))
    top=a.get('I',T);R=a.get('R',top);E=a.get('E',top);X=a.get('X')
    if v in ('o','au') and 'O' in a:R=E=a['O']
    if v in ('i','ī'):
        e=edge(g,top,1)-3;x=e+(13 if v=='i' else 21);s.append(L((e,top),(x,top),(x,top+UP-(4 if half else 0))))
        if half:s.append(P(x,top+UP,BALL))
        if v=='ī':s.append(L((x-GAP,top),(x-GAP,top+UP)))
    if v in ('ā','o','au'):
        if c=='j':s+=[L((18,35.7),(46,35.7)),L((35,24),(35,47))]+([P(48,35.7,BALL)] if half else [])
        else:bar(R,1,1,X)
    if v in ('e','o'):bar(E,-1,1,X)
    if v in ('ai','au'):bar(E,-1,2,X)
    if v in ('u','ū'):
        n=1 if v=='u' else 2
        if 'D' in a:
            for x in ([a['D']] if n==1 else [a['D']-GAP/2,a['D']+GAP/2]):
                s.append(L((x,foot+3),(x,-15)));low=-15
                if half:s.append(P(x,-20,BALL));low=-29
        else:bar(foot,1,n)
    if v in ('r̥','r̥̄'):bar(*((a['V'][0],-1,1 if v=='r̥' else 2,a['V'][1]) if 'V' in a else (foot,-1,1 if v=='r̥' else 2)))
    if v in ('l̥','l̥̄'):
        y=low-11;s.append(C([(m-15,y-4)]+arc(m-8,y-3,7,6,180,0)+arc(m+7,y-3,8,7,180,360)));low=y-10
        if v=='l̥̄':s.append(L((m+15,y-6),(m+15,y+6),(m+29,y+6)))
    return J(*s),low
# ---- the glyphs
def nm(x):return 'a_'+'_'.join('%04X'%ord(c) for c in U.normalize('NFD',x))
G={};ADV={};ABOVE={};BELOW={}
def put(name,g,m=None,low=0,top=H):
    x0,_,x1,_=g.bounds;m=(x0+x1)/2 if m is None else m
    G[name]=translate(g,SIDE-x0,0);ADV[name]=x1-x0+2*SIDE;ABOVE[name]=(m-x0+SIDE,top);BELOW[name]=(m-x0+SIDE,low)
SIGNS=[v for v in VOW if v!='a']+list(HALF)
for c,g in CON.items():
    x0,y0,x1,y1=g.bounds;m=(x0+x1)/2
    put(nm(c)+'.a',g,m,min(y0,0))
    put(nm(c),J(g,L((m-14,H+13),(m+14,H+13))),m)
    for v in SIGNS:s,low=sign(c,g,v);put(nm(c)+'.'+nm(v),s,m,low)
for v,g in VOW.items():put(nm(v),g)
for v in HALF:g,low=sign('',A,v);put(nm(v),g,18,low)
put('dotM',P(0,T+1));ADV['dotM']=DOT*2+SIDE;G['dotM']=translate(P(0,T+1),DOT-SIDE*.5,0)
put('dotsH',J(P(0,48),P(0,14)))
MARKS={'pM':(J(L((-5.5,8),(-5.5,30)),L((5.5,8),(5.5,30))),'above'),'pN':(L((0,8),(0,30)),'above'),'pF':(L((-21,-13),(21,-13)),'below')}
for k,(g,_) in MARKS.items():G[k]=g;ADV[k]=0
G['space']=None;ADV['space']=30
G['.notdef']=L((4,F),(4,T),(34,T),(34,F),(0,F));ADV['.notdef']=40
# ---- typing: Roman letters in, Aim letters out
CM={0x20:'space',0xA0:'space'}                            # stops and commas come from the reader's other font
raw=lambda ch:'in_%04X'%ord(ch)
rules={}                                        # rules: characters -> glyphs
def spell(s):                                            # every order and every join in which a program may send the same letter
    d=U.normalize('NFD',s);out=set()
    for p in itertools.permutations(d[1:]):
        q=d[0]+''.join(p)
        for i in range(1,len(q)+1):
            h=U.normalize('NFC',q[:i])
            if len(h)==1:out.add(h+q[i:])
    return out|{q for q in [d,U.normalize('NFC',s)]}
PIT={'\u0302':'pM','\u0300':'pN','\u0331':'pF'}
HERE=os.path.dirname(os.path.abspath(__file__))
KEYS=json.load(open(os.path.join(HERE,'..','keyboard','keys.json'),encoding='utf-8'))
KEY={U.normalize('NFC',v).replace('ɣ','γ'):k for k,v in KEYS.items()}
def keyed(x):                                            # the plain keys for a letter, with each kind of apostrophe
    k=KEY.get(U.normalize('NFC',x));return {k.replace("'",q) for q in "'\u2019\u2018"} if k else set()
for c in CON:
    if len(U.normalize('NFC',c))==2 and c.endswith('h'):
        for q in spell(c[:-1])|keyed(c[:-1]):rules[q+'h']=[nm(c)]
    else:
        for q in spell(c)|keyed(c):rules[q]=[nm(c)]
rules['ɣ']=[nm('γ')]                                      # programs cut a word at a Greek letter; this Latin one is safe
for v in list(VOW)+list(HALF):
    for p,g in [('','')]+list(PIT.items()):
        if v in ('ai','au'):
            for q in spell('a'+p)|({'a'+KEY[p]} if p else set()):rules[q+v[1]]=[nm(v)]+([g] if g else [])
            continue
        d=U.normalize('NFD',v);k=1+sum(x in '\u0325' for x in d[1:])
        for q in spell(d+p)|(set() if p else keyed(v)):rules[q]=[nm(v)]+([g] if g else [])
for p,g in PIT.items():rules[KEY[p]]=[g];rules['a'+KEY[p]]=[nm('a'),g]
for q in spell('ṁ')|keyed('ṁ'):rules[q]=['dotM']
for q in spell('ḥ')|keyed('ḥ'):rules[q]=['dotsH']
def sign(o):return 0xE000+(o if o<0x400 else o-0x1A00)     # the same letter in the private area, so that a page can hold script and Roman side by side
chars=sorted({ch for q in rules for ch in q})
for ch in chars:CM[ord(ch)]=CM[sign(ord(ch))]=raw(ch);G[raw(ch)]=None;ADV[raw(ch)]=0
fea=['languagesystem DFLT dflt;languagesystem latn dflt;languagesystem grek dflt;']
liga=[];one=[]
for i,(q,out) in enumerate(sorted(rules.items(),key=lambda r:(-len(r[0]),r[0]))):
    if len(q)==1:one.append((raw(q),out));continue
    n=f'x{i}';G[n]=None;ADV[n]=0;liga.append((q,n));one.append((n,out))
diph=[(q,n) for q,n in liga if q[-1] in 'iu'];rest=[(q,n) for q,n in liga if q[-1] not in 'iu']
fea.append('feature ccmp {')
fea.append('lookup A {\n'+'\n'.join('sub %s by %s;'%(' '.join(map(raw,q)),n) for q,n in rest)+'\n} A;')
aset={}                                                  # after A, "a" with a pitch may be one glyph already
R=dict(rest)
for q,n in diph:
    h=q[:-1];aset[(raw(h) if len(h)==1 else R[h],raw(q[-1]))]=n
fea.append('lookup B {\n'+'\n'.join('sub %s %s by %s;'%(a,b,n) for (a,b),n in sorted(aset.items()))+'\n} B;')
fea.append('lookup D {\n'+'\n'.join('sub %s by %s;'%(a,' '.join(o)) for a,o in one)+'\n} D;')
fea.append('lookup E {\n'+'\n'.join(f'sub {nm(c)} {nm(v)} by {nm(c)}.{"a" if v=="a" else nm(v)};' for c in CON for v in list(VOW)+list(HALF))+'\n} E;')
fea.append('} ccmp;')
base=[g for g in ABOVE if g not in('dotM','dotsH')]
fea.append('table GDEF { GlyphClassDef [%s],,[%s],; } GDEF;'%(' '.join(base+['dotM','dotsH']),' '.join(MARKS)))
r10=lambda p:'<anchor %d %d>'%(round(p[0]*10),round(p[1]*10))
fea.append('markClass [pM pN] <anchor 0 0> @UP; markClass pF <anchor 0 0> @DN;\nfeature mark {\n'+'\n'.join(f'pos base {g} {r10(ABOVE[g])} mark @UP {r10(BELOW[g])} mark @DN;' for g in base)+'\n} mark;')
def draw(g):
    pen=TTGlyphPen(None)
    if g is not None:
        for p in getattr(g,'geoms',[g]):
            for k,ring in enumerate([p.exterior,*p.interiors]):
                pts=[(round(x*10),round(y*10)) for x,y in ring.simplify(.06).coords[:-1]]
                if (ring.is_ccw)==(k==0):pts.reverse()    # outer lines clockwise, holes the other way
                pen.moveTo(pts[0]);[pen.lineTo(q) for q in pts[1:]];pen.closePath()
    return pen.glyph()
def main():
    order=['.notdef']+sorted(k for k in G if k!='.notdef');fb=FontBuilder(1000,isTTF=True)
    fb.setupGlyphOrder(order);fb.setupCharacterMap(CM);gl={k:draw(G[k]) for k in order};fb.setupGlyf(gl)
    fb.setupHorizontalMetrics({k:(round(ADV[k]*10),gl[k].xMin if gl[k].numberOfContours else 0) for k in order})
    fb.setupHorizontalHeader(ascent=1080,descent=-520);fb.setupOS2(sTypoAscender=1080,sTypoDescender=-520,usWinAscent=1080,usWinDescent=520,sxHeight=660,sCapHeight=660)
    fb.setupNameTable({'familyName':'Aim','styleName':'Regular','uniqueFontIdentifier':'Aim Regular 0.1','fullName':'Aim Regular','psName':'Aim-Regular','version':'Version 0.1'});fb.setupPost()
    addOpenTypeFeaturesFromString(fb.font,'\n'.join(fea))
    fb.font['head'].created=fb.font['head'].modified=3881000000
    p=os.path.join(HERE,'Aim-Regular.ttf');fb.save(p);print(p,len(order),'glyphs',os.path.getsize(p)//1024,'KB')
if __name__=='__main__':main()
