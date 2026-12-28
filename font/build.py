"""Draws the Aim font from lines and arcs, and writes Aim-Regular.ttf beside this file.
Needs: pip install fonttools shapely. Run: python3 font/build.py
Type Aim in Roman letters; the font turns them into the script. Nothing is copied from another font.
Units: 100 to an em. A letter is 66 high and stands on 0."""
import itertools,math,os,unicodedata as U
from shapely.geometry import LineString,Point,Polygon,box
from shapely.ops import unary_union
from shapely.affinity import scale,translate
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
W=7.4;H=66;DOT=5.2;SIDE=6.5;STEP=18;TIP=13;UP=21;BALL=9.6          # line width, height, dot radius, space at each side, length of a sign, its turned end, the end of i, the point of a half-beat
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
'g':L((0,0),(20,H-4),(40,0)),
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
'r':C([(7+4.2*math.sin(i/24*math.pi*4),H*i/24) for i in range(25)]),
'l':C([(38,H),(38,17)]+arc(25,17,13,17-F,0,-180)+[(12,32),(0,32)]),
'w':J(O(20,20,16),L((20,34),(20,H))),
'ś':J(L((2,0),(21,H-4),(40,0)),L((21,0),(21,H-8))),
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
def sign(c,g,v):                                         # the letter g with the sign of the vowel v
    x0,y0,x1,_=g.bounds
    m=(x0+x1)/2;s=[g];low=min(y0,0);top=T
    if c in ('b',):top=54
    if c in ('g','ś'):top=T-8
    if c=='bh':ltop=38
    else:ltop=top
    if c=='ž':top=ltop=T
    foot=8 if c in ('b','ž') else F
    half=v in HALF;v=HALF.get(v,v)
    if v=='a':return J(g,P(m,low-15,BALL)),low-24
    def two(y,d,side):                                    # one stroke with a turned end, or two plain ones; both end in one line
        ys=[y] if d is None else [y,y+d];es=[edge(g,k,side) for k in ys]
        x=es[0]+side*STEP if d is None else side*max(side*es[0]+STEP,side*es[1]+STEP+2)
        for k,e in zip(ys,es):s.append(L((e-side*3,k),(x,k),*([(x,y-TIP)] if d is None and not half else [])))
        if half:s.append(P(x+side*5,y,BALL))
    if v in ('i','ī'):
        e=edge(g,top,1);x=e+(13 if v=='i' else 23);s.append(L((e-3,top),(x,top),(x,top+UP-(8 if half else 0))))
        if half:s.append(P(x,top+UP-3,BALL))
        if v=='ī':s.append(L((x-14,top),(x-14,top+UP)))
    if v in ('ā','o','au'):two(top,None,1)
    if v in ('e','o'):two(ltop,None,-1)
    if v in ('ai','au'):two(ltop,-14,-1)
    if v=='u':two(foot,None,1)
    if v=='ū':two(foot,14,1)
    if v=='r̥':two(foot,None,-1)
    if v=='r̥̄':two(foot,14,-1)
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
for c in CON:
    if len(U.normalize('NFC',c))==2 and c.endswith('h'):
        for q in spell(c[:-1]):rules[q+'h']=[nm(c)]
    else:
        for q in spell(c):rules[q]=[nm(c)]
rules['ɣ']=[nm('γ')]                                      # programs cut a word at a Greek letter; this Latin one is safe
for v in list(VOW)+list(HALF):
    for p,g in [('','')]+list(PIT.items()):
        if v in ('ai','au'):
            for q in spell('a'+p):rules[q+v[1]]=[nm(v)]+([g] if g else [])
            continue
        d=U.normalize('NFD',v);k=1+sum(x in '\u0325' for x in d[1:])
        for q in spell(d+p):rules[q]=[nm(v)]+([g] if g else [])
for q in spell('ṁ'):rules[q]=['dotM']
for q in spell('ḥ'):rules[q]=['dotsH']
chars=sorted({ch for q in rules for ch in q})
for ch in chars:CM[ord(ch)]=raw(ch);G[raw(ch)]=None;ADV[raw(ch)]=0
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
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'Aim-Regular.ttf');fb.save(p);print(p,len(order),'glyphs',os.path.getsize(p)//1024,'KB')
if __name__=='__main__':main()
