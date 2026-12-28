"""Makes the book: aim-ladder.html and aim-ladder.pdf. An app can import it for the chapters (C), and for body() and show().
Run from the main folder, after font/build.py: python book/pages.py. Needs fontTools, and Google Chrome for the PDF."""
import base64,html,json,os,re,subprocess,sys
import engine as E,say as S,drills as D,content
N=E.N;Q=html.escape;HERE=E.HERE;C=D.BOOK
STEP={0:('The machine','A first sentence, then the base, the rules, and the machine at work. Learn the base. Learn the rules by using them.'),1:('Core','What every page of Aim needs. Climb it in order: each chapter stands on the one before.'),2:('Specialised','Take what you need. Each chapter stands on step 1 only, unless it says so.'),
 3:('Very rare','For poetry, commentary and emphasis. Look it up when you meet it.'),4:('Write','Copy the moves of a model piece, then make your own.'),5:('On your own','Read and write with no help beside you.')}
PARTS={'R':('root','what it is about'),'S':('subject','who does it'),'O':('object','what it is done to'),'X':('extra person','for whom, with what'),'F':('front','what the speaker does'),'E':('person','of a noun or a pronoun'),'P':('place','where a pronoun is'),'A':('affix, link','changes the root'),'J':('joint','holds the parts together')}
def roman(w):return ''.join(f'<span class="p{q}">{Q(a)}</span>' for a,_,q in w.parts)
def show(d,big=False,ro=True):
    ws=E.line(d);return f'<span class="nv{" big" if big else ""}">{" ".join(w.own for w in ws)}</span>'+(f' <span class="ro">{" ".join(map(roman,ws))}</span>' if ro else '')
def plain(d):ws=E.line(d);return ' '.join(w.own for w in ws),' '.join(w.said for w in ws)
WORD=re.compile(r'\[(?=[vnplrw] )([^\]]+)\]')
def numbered(t):return re.sub(r'\{([^}]+)\}',lambda m:str(next(i for i,c in enumerate(C,1) if c['t']==m[1])),t)
AIM=re.compile(r'[^ -~’]|^[a-hj-z]$|^i$|^.h?-.h?$|^(ai|au|al|ar|dh|kkh|ha|hu|ta|qa-?|kuln|kunt)$')
def piece(m):s=m[1];return f'<i class="pc">{s}</i>' if AIM.search(s) or N(html.unescape(s)) in S.WORDS else f'<i>{s}</i>'   # Aim is blue, English is plain italic
def rich(t):                                       # the marks of the text to HTML
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',Q(numbered(t),quote=False));t=re.sub(r'\*(.+?)\*',piece,t);return WORD.sub(lambda m:show(html.unescape(m[1])),t)
def flat(t):                                              # the same as plain text, for a question in the app
    return WORD.sub(lambda m:' '.join(plain(m[1])),numbered(t)).replace('**','').replace('*','')
def table(head,rows,cls=''):return f'<table{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>'+('<tr>'+''.join(f'<th>{rich(h)}</th>' for h in head)+'</tr>' if any(head) else '')+''.join('<tr>'+''.join(f'<td>{rich(c)}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
def key(k):return ''.join(f'<div class="r">{show(d)} <span class="gl">{Q(e)}</span></div>' for d,e in k)
def tell(d):return ''.join(f'<div class="tl"><i class="pc">{Q(N(a))}</i> {Q(b)}</div>' for x in d.split('|') for a,b in S.tell(x.strip()))
def steps(w):
    o=[]
    for t,r in w.steps:
        if o and o[-1][0]==t:continue
        o.append((t,r))
    return ' <span class="ar">→</span> '.join(f'<span class="stp">{Q(t.replace("+"," + "))}</span>'+(f'<sup>{r}</sup>' if r!='F' else '') for t,r in o)
def signs(s):return f'<span class="nv big">{E.sign(s)}</span>'
def abc():
    con=[('k','back of the mouth','k kh g gh ṅ'),('c','palate','c ch j jh ñ'),('ṭ','tongue curled back','ṭ ṭh ḍ ḍh ṇ'),('t','teeth','t th d dh n'),('p','lips','p ph b bh m'),('ṯ','gum, just behind the teeth','ṯ ṯh ḏ ḏh ṉ'),('ʔ','throat, for grammar only','ʔ q γ ġ ʕ')]
    cell=lambda c,v='':f'<td>{signs(c+v)} <span class="ro">{c}</span></td>'
    o='<p class="lead">Aim has its own alphabet. Every sign here is typed with plain keys: the keys are on the next page. Say each row aloud, from the back of the mouth to the lips.</p><h3>consonants</h3><table class="abc"><tr><th></th><th>plain</th><th>breath</th><th>voice</th><th>both</th><th>nose</th></tr>'
    o+=''.join(f'<tr><td class="gl">{p}</td>{"".join(cell(c) for c in cs.split())}</tr>' for _,p,cs in con)+'</table><table class="abc"><tr><th></th><th colspan=4>holders</th><th colspan=3>hisses</th><th colspan=2>breath</th><th>link</th></tr>'
    o+='<tr><td class="gl">plain</td>'+''.join(cell(c) for c in 'y r l w ś ṣ s h ħ v'.split())+'</tr><tr><td class="gl">its shadow</td>'+''.join(cell(c) if c!='.' else '<td></td>' for c in 'ḻ ṟ ḷ . ž ẓ z . . .'.split())+'</tr></table>'
    o+='<h3>vowels: alone, and on k</h3><table class="abc">'
    for r in ('a i u r̥ l̥','ā ī ū r̥̄ l̥̄','ĕ ŏ e o','ai au ă ĭ ŭ'):o+='<tr>'+''.join(f'<td>{signs(v)} {signs("k"+v)} <span class="ro">{v}, k{v}</span></td>' for v in r.split())+'</tr>'
    o+='</table><p><b>Pitch</b> sits on the vowel of a person: '+' &nbsp; '.join(f'{signs(E.F.pit(N("ka"),p))} <span class="ro">{E.F.pit("ka",p)}</span> {n}' for p,n in (('\u0302','a long fall'),('\u0331','low'),('\u0300','a fall')))+f'. <b>ṁ</b> {signs("kaṁ")} and <b>ḥ</b> {signs("kaḥ")} stand after a vowel.</p>'
    o+='<ul><li>ṭ ḍ ṇ: curl the tongue back. ṯ ḏ ṉ: touch the gum. c is ch in church, j as in judge. ś and ṣ are two kinds of sh. ž, ẓ, z are ś, ṣ, s with voice.</li><li>r̥ and l̥ are vowels: hold the r of <i>brrr</i>, the l of <i>bottle</i>. ă ĭ ŭ ĕ ŏ last half a beat.</li><li>ʔ is the catch in <i>uh-oh</i>, q a k further back. γ is Greek gamma, ġ Arabic ghayn, ʕ Arabic ayin. ħ is a tight h.</li><li>ḻ ṟ ḷ are Tamil ழ ற ள. v is made with lip and teeth, w with both lips.</li></ul>'
    sound='kup guk duk khuk śug puw ṭuṣ wuṣ kul rad gūk kl̥k śr̥g gl̥c'.split()
    return o+'<h3>sound these out</h3><p>'+' &nbsp; '.join(show('r '+x) for x in sound)+'</p>'
def keys():
    k=json.load(open(os.path.join(E.ROOT,'keyboard/keys.json'),encoding='utf-8'));o='<h3>type it on any keyboard</h3><p>The font and the app turn plain keys into Aim. Turn automatic capitals off: a capital is another letter.</p>'
    g=lambda f:', '.join(f'<b>{Q(a)}</b> {Q(b)}' for a,b in k.items() if f(a))
    return o+'<div class="r"><b class="gl">Shift</b> '+g(lambda a:len(a)==1 and a.isupper() and a not in 'XF')+'</div><div class="r"><b class="gl">an apostrophe after</b> '+g(lambda a:a.endswith("'"))+'</div><div class="r"><b class="gl">r̥ and l̥</b> '+g(lambda a:a in 'xXfF')+'</div><div class="r"><b class="gl">pitch</b> <b>^</b> a long fall, <b>_</b> low, <b>`</b> a fall, after the vowel</div>'
def colours():return '<h3>the colours of the parts</h3><p>'+' &nbsp; '.join(f'<b class="p{k}">{a}</b> {b}' for k,(a,b) in PARTS.items())+f'</p><p>{show("v qa- kM tF guk")} &nbsp; {show("v kM tF tM:i guk")} &nbsp; {show("n guk tM")} &nbsp; {show("r kl̥k+guk")} &nbsp; {show("p qa- tN:l̥ ṭ")}</p>'
BASE=[('The six levels: which row','A row of consonants is a level. In a root it says what sort of thing it is.',[('k','things'),('c','qualities'),('ṭ','doing'),('t','sensing'),('p','the inner person'),('ṯ','sensing within, memory')]),
 ('The five elements: which column','The same five in every row: plain, breath, voice, both, nose.',[('plain','earth: solid'),('breath','water: liquid'),('voice','fire: heat, form'),('both','air: wind, touch'),('nose','space: sound')]),
 ('Holders and hisses','Voice gives the shadow of each: ḻ ṟ ḷ, ž ẓ z.',[('y','moving'),('r','changing'),('l','holding'),('w','flowing'),('ś','hiding'),('ṣ','knowing'),('s','order')]),
 ('The persons: which row','The same consonants, in the place of a person.',[('k','I, we'),('c','you'),('t','he, she, it, they'),('ṭ','who, which'),('p','someone, any'),('ṯ','the other one'),('h','no one named')]),
 ('How many: which column','Here the column is number.',[('plain','one'),('breath','two'),('voice','many'),('both','all')]),
 ('The pitch: gender','On a thing it is size: big, small, not said.',[('â','masculine'),('a̱','feminine'),('à','neuter')]),
 ('The seven colours: which vowel','One sense each, in every place.',[('a','source: where it came from'),('i','will: where it is going'),('u','unfolding'),('r̥','a flash, all at once'),('l̥','stillness: it stands'),('ĕ','a with i: the will at its source'),('ŏ','a with u: growth')]),
 ('The six grades: how strong the vowel is','One line builds them: the vowel, short, long; then with a in front, short, long.',[('a, i, u','shunya: plain'),('ā, ī, ū','guna: by nature'),('aha, ai, au','vriddhi: fully'),('āha, āi, āu','adhika, long a: over'),('ahā, aī, aū','adhika, long vowel: under'),('āhā, āhī, āhū','ati: beyond')]),
 ('What a grade does in the first two places of a verb, and in front','These are given. Nothing smaller explains them.',[('guna','subject: wants to. object: can. front: softly'),('vriddhi','subject: strongly. object: wholly. front: with force'),('long a','subject: passive. object: for one’s own good. front: to someone honoured'),('long vowel','subject: causes. object: oneself. front: to someone close'),('ati','subject: then another. object: for someone else. front: to a god or a king')]),
 ('The seven front consonants: what the speaker does','',[('ħ','wills'),('q','asks'),('γ','knows'),('ġ','doubts'),('ʔ','gives a reason'),('ʕ','says no'),('ḥ','lets a feeling out')]),
 ('The last consonant of a pronoun: where it is','Breath on it is respect. Voice on it counts the listener in.',[('k','here, in reach'),('c','in sight'),('t','yonder; what was said'),('ṯ','out of sight; said by another'),('ṭ','which; what comes next'),('p','some, any')]),
 ('The joints','Each has one job.',[('ṁ','what comes before reaches into what comes next'),('a nasal','before a root’s last consonant: something is added behind'),('ŭ','a person is joined on; at the end of a word, no case'),('ĭ','the edge of an infix; at the end of a word, a call'),('h','keeps two vowels apart'),('v','one more ending follows'),('ă','nothing: it helps the voice, and joins two roots')])]
COUNT=sum(len(r) for _,_,r in BASE)+10                    # the grades of a verb and of the front are three each, in five rows
def base():
    o=f'<p><b>{COUNT} small pieces.</b> Most come in an order you already say: the rows of the alphabet, the five columns, the order of the vowels.</p>'
    for t,s,rows in BASE:
        o+=f'<div class="bs"><h3>{Q(t)}</h3>'+(f'<p class="lead">{Q(s)}</p>' if s else '')+'<table class="two">'+''.join(f'<tr><td><b class="pc">{Q(a)}</b></td><td>{Q(b)}</td></tr>' for a,b in rows)+'</table></div>'
    v='a i u r̥ l̥ ĕ ŏ'.split();o+='<h3>the colours at work</h3><p class="lead">Not to memorise. Each line is the sense of the colour, in another place. Read down a column until it is obvious.</p>'
    return o+table(['','a source','i will','u unfolding','r̥ a flash','l̥ stillness','ĕ a with i','ŏ a with u'],[('**time** (verb)','past','future','now','once','done, it stands','would','has been doing'),('**case** (noun)','the doer','for, to','done to','with, by','in, on, at','from, than','of'),('**way** (front)','from what is there','ahead','open','at once','settled','in the mind','on and on'),('**how** (in a root)','arising','reaching','going on','in a flash','at rest','in the mind','building up')])
def baseq():
    o=[]
    for t,_,rows in BASE:
        for a,b in rows:o.append((f'{t.split(":")[0]}: {a}?',b))
    return o
def square():
    o=''
    for a in S.C1:o+=f'<h4>{a}: {S.C1[a]}</h4><table class="sq">'+''.join(f'<tr><td><b>{a}-{b}</b></td><td>{show("r "+N(a+"u"+b))}</td><td>{S.C1[a]} of {S.C2[b]}</td><td>{Q(m)}</td></tr>' for (x,(p,b,m)) in S.PURE.items() if p==a)+'</table>'
    return o
def persons():
    P=[('I, we','k kh g gh'),('you','c ch j jh'),('he, she, it, they','t th d dh'),('who, which','ṭ ṭh ḍ ḍh'),('someone, any','p ph b bh'),('the other one','ṯ ṯh ḏ ḏh')]
    return '<table class="abc"><tr><th></th><th>one</th><th>two</th><th>many</th><th>all</th></tr>'+''.join(f'<tr><td>{n}</td>'+''.join(f'<td>{signs(c)} <span class="ro">{c}</span></td>' for c in cs.split())+'</tr>' for n,cs in P)+f'</table><p><b>All</b> is the last step of one, two, many. With the pitch: {signs("tû")} <span class="ro">tû</span> he, {signs("tu̱")} <span class="ro">tu̱</span> she, {signs("tù")} <span class="ro">tù</span> it.</p>'
def sets():
    R=[('thing','t','a'),('place','t','l̥'),('to','t','i'),('from','t','ĕ'),('kind','t','o'),('manner','t','r̥̄'),('how much','t','ai'),('how many','d','ai')]
    return '<h3>here, there, where: one grid, no list</h3><table class="abc"><tr><th></th><th>here</th><th>in sight</th><th>yonder</th><th>out of sight</th><th>which</th><th>any</th></tr>'+''.join(f'<tr><td>{n}</td>'+''.join(f'<td>{show(f"p {c}N:{v} {l}")}</td>' for l in 'k c t ṯ ṭ p'.split())+'</tr>' for n,c,v in R)+'</table><p>The row is the vowel, the column the last consonant. Cover any cell and build it.</p>'
def numbers():
    n=[(10,20,100),(11,21,200),(12,365,1000),(15,99,2026)];return '<table class="abc">'+''.join('<tr>'+''.join(f'<td>{x:,}</td><td>{show("w "+E.number(x))}</td>'.replace(',',' ',1) for x in r)+'</tr>' for r in n)+'</table>'
FRONTS={'ħ':'I intend|do!|may|now!|should|if only|may it grow','q':'is it so?|will you?|I wonder|what, really?|isn’t it?|what if?|is it still so?','γ':'I saw it|I expect|I am told|I just realised|it is well known|I picture it|I have long known','ġ':'if|in case|maybe|if ever|no one can say|as if|as long as','ʔ':'because|so that|and so|as soon as|by the rule that|supposedly because|all along because','ʕ':'not|will not|not yet|not once|never|only seemingly not|no longer','ḥ':'how ...!|I look to it with feeling|it moves me more and more|oh!|I am at peace with it|ah, to think of it|it moves me still'}
def fronts():
    return table(['','a, what is there','i, ahead','u, open','r̥, at once','l̥, settled','ĕ, in the mind','ŏ, going on'],[(f'**{k}**',*v.split('|')) for k,v in FRONTS.items()],'sm')+'<p class="gl">The English is only the nearest. The first column of letters and the top line build every cell.</p>'
def story(text,each=True):return ''.join(f'<div class="ln">{show(d,True)}'+(f'<div class="gl">{Q(e)}</div>' if each else '')+'</div>' for d,e in text)
def body(c,app=False):
    """a chapter as HTML, without its practice. In the app the rules are shown one by one, so they are left out there."""
    o=''
    if c.get('base'):o+=base()
    if c.get('persons'):o+=persons()
    if c.get('square'):o+=square()
    if c.get('fronts'):o+=fronts()
    for b in c['body']:
        if b[0]=='p':o+=f'<p>{rich(b[1])}</p>'
        elif b[0]=='h':o+=f'<h3>{rich(b[1])}</h3>'
        elif b[0]=='ul':o+='<ul>'+''.join(f'<li>{rich(x)}</li>' for x in b[1])+'</ul>'
        elif b[0]=='table':o+=table(*b[1:])
        elif b[0]=='rule' and not app:
            r=c['rules'][b[1]];o+=f'<div class="box"><b class="no">{r["no"]}</b> <b>{rich(r["t"])}</b><div class="fx">{rich(r["f"])}</div><div>{rich(r["say"])}</div></div>'+''.join(f'<div class="r">{show(d)} <span class="gl">{rich(e)}</span></div>' for d,e in r['runs'])
        elif b[0]=='line':o+=f'<div class="ln">{show(b[1],True)}<div>{Q(b[2])}</div>'+f'<div class="tls">{tell(b[1])}</div>'+(f'<p class="lead">{rich(b[3])}</p>' if b[3] else '')+'</div>'
    for d in c.get('watch',()):
        w=E.word(d);o+=f'<div class="box wt">{show(d,True)}<div class="stps">{steps(w)}</div><div class="tls">{tell(d)}</div></div>'
    if c.get('sets'):o+=sets()
    if c.get('numbers'):o+=numbers()
    for t,ds,es in c.get('stories',()):o+=f'<h3>{t}</h3>'+story(list(zip(ds,es)))
    if c.get('model'):o+='<table class="md"><tr><th>line</th><th>meaning</th><th>what it does</th></tr>'+''.join(f'<tr><td>{show(d)}</td><td>{Q(e)}</td><td>{rich(n)}</td></tr>' for d,e,n in c['model'])+'</table>'
    if c.get('alone'):o+=f'<div class="box">{story(c["alone"],False)}</div>'
    return o
def practice(c):return c['ex']
CSS=open(os.path.join(HERE,'book.css'),encoding='utf-8').read()
def make():
    font=base64.b64encode(open(os.path.join(E.ROOT,'font/Aim-Regular.ttf'),'rb').read()).decode();o=[];ans=[];st=-1;toc='';n=0
    for i,c in enumerate(C,1):
        if c['step']!=st:st=c['step'];o.append(f'<h1 class="step">Step {st}: {STEP[st][0]}</h1><p class="lead">{STEP[st][1]}</p>')
        toc+=f'<tr><td>{i}</td><td>{Q(c["t"])}</td><td>{st} {STEP[st][0]}</td></tr>'
        seeds=''.join(f'<span class="sd">{show("r "+r)} {Q(S.meaning(r))}</span>' for r in c['w'])
        o.append(f'<h2><b>{i}</b> {Q(c["t"])}</h2>'+(f'<p class="lead">{rich(c["lead"])}</p>' if c['lead'] else '')+(f'<div class="seeds"><b class="lab">words of this chapter</b> {seeds}</div>' if seeds else '')+body(c))
        ex=practice(c)
        if ex:
            n+=len(ex);o.append('<h3>practice</h3><ol class="q">'+''.join(f'<li>{rich(e[0])}</li>' for e in ex)+'</ol>')
            ans.append(f'<p><b>{i}</b> '+' &nbsp; '.join(f'<span class="an"><b>{k}</b> '+(key(e[3]) if len(e)>3 else rich(e[1]))+'</span>' for k,e in enumerate(ex,1))+'</p>')
        if c.get('alone'):ans.append(f'<p><b>{i}, the text</b></p>{story(c["alone"])}')
    rules=sum(len(c['rules']) for c in C)
    front=f'<h1>Aim: the ladder</h1><p class="ttl">{signs("aiṁ")}</p><p class="lead">A course in Aim, a language whose words are worked out and not memorised. 28 December 2026.</p><h3>how to use this book</h3><p>Learn the base in chapter 2: {COUNT} small pieces. Learn the rules by using them. Then climb step 1 in order, and take what you need from step 2. Step 3 is for looking things up. In step 4 you copy the moves of a model piece. In step 5 you read and write with no help beside you. Answers are at the back.</p><p><b>The practice is the main part:</b> {n} questions. Do them aloud and by hand before you look. Every word is shown in the script first, then in Roman letters, coloured by its parts.</p><p>Every sentence and text was made for this book, as no older Aim text exists. Each Aim word was built by a program from the pieces and rules of the grammar, and read back by a second program. That shows that a word is well formed. It does not show that people will hear it as easily. The English is only the nearest: Claude wrote it from the founder’s tables. The grammar itself is the founder’s, and is in the readme of the Aim repository.</p>'
    page=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Aim: the ladder</title><style>@font-face{{font-family:Aim;src:url(data:font/ttf;base64,{font})}}{CSS}</style></head><body><div class="red"></div>{front}<table class="toc"><tr><th style="width:17mm">chapter</th><th>what it teaches</th><th style="width:36mm">step</th></tr>{toc}</table><h1 class="step">The alphabet on one page</h1>{abc()}{colours()}{keys()}{"".join(o)}<h1 class="step">Answers</h1><div class="ans">{"".join(ans)}</div></body></html>'
    out=os.path.join(HERE,'aim-ladder');open(out+'.html','w',encoding='utf-8').write(page);print(len(C),'chapters |',rules,'rules |',n,'questions |',len(E.SEEN),'different Aim words, each read back as built |',COUNT,'pieces in the base')
    if '--no-pdf' not in sys.argv:subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+out+'.pdf','file://'+out+'.html'],capture_output=True,timeout=120,check=True);print(os.path.getsize(out+'.pdf')//1024,'KB')
if __name__=='__main__':make()
