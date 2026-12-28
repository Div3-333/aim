"""The chapters as data, and the makers of practice. In every text [n sup tM] is built, checked and shown in the script and in Roman; *kû* is a piece in Roman."""
import random,re
import engine as E,say as S
N=E.N;BOOK=[];R=random.Random(28)
def ch(step,course,title,lead='',seeds='',rows='',label=''):
    BOOK.append(dict(step=step,course=course,t=title,lead=lead,w=[N(x) for x in seeds.split()],rows=rows.split(),body=[],rules=[],ex=[],lines=[],label=label));return BOOK[-1]
def here():return BOOK[-1]
def p(t):here()['body'].append(('p',t))
def h(t):here()['body'].append(('h',t))
def ul(*x):here()['body'].append(('ul',x))
def table(head,*rows,cls=''):here()['body'].append(('table',head,rows,cls))
def rule(no,title,formula,say,runs=(),q=()):
    for d,_ in runs:E.line(d)
    here()['body'].append(('rule',len(here()['rules'])));here()['rules'].append(dict(no=no,t=title,f=formula,say=say,runs=list(runs),q=list(q)))
def line(d,eng,note=''):
    """a sentence, with every word taken apart below it"""
    E.line(d);here()['body'].append(('line',d,eng,note));here()['lines'].append((d,eng))
def lines(*x):
    for y in x:line(*y)
def ex(*qa):here()['ex']+=[(q,a) for q,a in qa]
def read(*x):
    for d,e in x:ex((f'Say in English: [{d}]',e))
def write(*x):
    for d,e in x:ex((f'Write in Aim: {e}',f'[{d}]'))
def both(*x):                                             # one way or the other, in turn
    for n,(d,e) in enumerate(x):(read if n%2 else write)((d,e))
KNOWN=[]                                                  # the seeds so far, in order
def seeds(kind='',obj='',own=True):
    """roots to drill with: those of this chapter first, then earlier ones"""
    new=[r for r in here()['w']];old=[r for b in BOOK[:-1] for r in b['w']]
    ok=lambda r:(not kind or S.WORDS[r]['k']==kind) and (not obj or S.WORDS[r]['obj'] in obj)
    a=[r for r in new if ok(r)];b=[r for r in old if ok(r)];R.shuffle(a);R.shuffle(b);return a+b
def cycle(l,n):l=list(l);return [l[i%len(l)] for i in range(n)]
def deck(l,n):                                            # n of them by chance, each once before any comes twice
    o=[]
    while len(o)<n:x=list(l);R.shuffle(x);o+=x
    return o[:n]
SIDE={**dict.fromkeys(('k','kh','g','gh'),'I'),**dict.fromkeys(('c','ch','j','jh'),'you')}
def fits(sub,obj):                                        # 'I see us' and 'you see you' say nothing: leave them out
    a,b=(SIDE.get(re.sub('[MFN].*','',x)) for x in (sub,obj));return not a or a!=b
def dverbs(n,subs,objs,tenses,roots=None):
    subs,objs,tenses=subs.split(),objs.split(),tenses if isinstance(tenses,list) else [tenses]
    vs=roots or seeds('v');out=[];su,te=deck(subs,n*3),deck(tenses,n*3);i=0
    for r in cycle(vs,n):
        k=S.WORDS[r]['obj'];can=[o for o in objs if (o=='h' if k=='x' else o!='h' and ((k=='p' and 'N' not in o) or (k=='t' and 'N' in o) or k=='b'))]
        s=su[i];can=[o for o in can if o=='h' or fits(s,o)] or (['h'] if k in 'xb' else [])
        i+=1
        if not can:continue
        out.append(S.clause(s,R.choice(can),r,te[i]))
    both(*out)
def dnouns(n,toks,roots=None):
    ns=roots or seeds('n');t=deck(toks.split(),n);out=[]
    for r,k in zip(cycle(ns,n),t):
        if S.WORDS[r]['f'][1]=='-' and re.match('(th|dh?|dh)[MFN]?(:|$)',k):k=re.sub('^(th|dh|d)','t',k)
        out.append((f'n {r} {k}',S.noun(r,k)))
    both(*dict(out).items())
def dtell(*ds):                                           # take a word apart
    for d in ds:ex((f'Take it apart: [{d}]','; '.join(f'*{E.N(a)}* {b}' for a,b in S.tell(d))))
def swap(*x):                                             # change one piece: from, what to change, to
    for a,q,b in x:ex((f'[{a}] {q}',f'[{b}]'))
def droots(rs):
    for i,r in enumerate(rs):
        a,b,m=S.PURE[r];n=f'{S.C1[a]} of {S.C2[b]}'
        ex(((f'*{a}-{b}*: read it by the rule, then in plain words.',f'{n}: {m}') if i%2 else (f'Which root is {n}?',f'*{a}-{b}*: {m}')))
