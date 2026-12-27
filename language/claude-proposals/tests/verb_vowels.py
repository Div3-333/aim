"""Seven vowels for tense, four grades for aspect (the founder's idea, 27 December 2026). Which words get two readings?
Run: python3 language/claude-proposals/tests/verb_vowels.py MODE   (founder = the table as given; apart = a, e and o are held apart from the added a by a glottal stop)
Letters: ' = two beats, " = three beats; R L = the vowels r and l; E O = short e and o, e o = one beat; q = glottal stop; I Y = half-beat i and u; M = anusvara."""
import itertools as T,collections as C,re,sys
BASE={'a':"a a'",'i':"i i'",'u':"u u'",'R':"R R'",'L':"L L'",'E':'E e','O':'O o'}
HIGH={'founder':{'a':"a' a\"",'i':"ai ai'",'E':"ai ai'",'u':"au au'",'O':"au au'",'R':"ar a'r",'L':"al a'l"}}
HIGH['apart']={**HIGH['founder'],'a':"aqa aqa'",'E':'aqE aqe','O':'aqO aqo'}
VOW="aiuRLEOeoIY'\""
J=lambda *s:[''.join(x) for x in T.product(*s)]
isv=lambda c:c in VOW
nas=lambda c:'n' if c in 'tn' else 'M'
def put(a,x,b):
    va,vb=isv(a[-1]),isv(b[0])
    if not isv(x[0]):return a+('y' if va else 'I')+x+('y' if vb else 'I')+b
    return a+('q' if va else 'y')+x+('q' if vb else 'y')+b
end=lambda w:w+('Y' if re.search(f'I[^{VOW}]$|[^{VOW}]{{2}}$',w) else '')
def run(mode):
    G={(v,g):s for v in BASE for g,s in enumerate(BASE[v].split()+HIGH[mode][v].split())}
    cells=C.defaultdict(list)
    for k,s in G.items():cells[s].append(k)
    print(mode,'| table: 28 cells,',len(cells),'different;','clash:',[(s,k) for s,k in cells.items() if len(k)>1])
    W=C.defaultdict(set)
    def add(w,*t):W[end(w)].add(t)
    X=J('tl','ai','tl')+J('ai','tl','ai')+J('t','ai','tl','a','t')+J('a','tl','ai','t','ai')
    P=['ta','li','tala'];roots=[]
    for (v,g),s in G.items():
        for c in 'trly':
            for f in 'trl':roots.append(((c+'_'+f,v,g),[c,s,f]))
            for m in 'trl':
                for v2 in 'ai':roots.append(((c+'_'+m+v2+'t',v,g),[c,s,m,v2,'t']))
    for r,p in roots:
        w=''.join(p);add(w,r)
        for a in P:
            add(a+nas(w[0])+w,'pre',a,r)
            for b in P[:2]:add(a+nas(b[0])+b+nas(w[0])+w,'who whom',a,b,r)
        for n in range(1,len(p)):
            for x in X:
                y=put(''.join(p[:n]),x,''.join(p[n:]));add(y,'inf',r,n,x)
                if len(x)==3:add('ta'+nas(y[0])+y,'pre inf',r,n,x)
        for z in ('a','it'):add(''.join(p[:-1])+{'t':'n','r':'rn','l':'ln'}[p[-1]]+z,'suf',r,z)
    short=[x for x in roots if len(x[1])==3]
    for a,p in short:
        for b,q in short:add(''.join(p)+''.join(q),'comp',a,b)
    bad={w:x for w,x in W.items() if len(x)>1}
    ex=C.defaultdict(list)
    for w,x in bad.items():
        k=' = '.join(sorted({t[0] if t[0] in('pre','who whom','inf','pre inf','suf','comp') else 'root' for t in x}));ex[k].append((w,sorted(x,key=str)[:2]))
    print('   words',f'{len(W):,}','| two readings',f'{len(bad):,}');[print('     ',len(l),k,l[0]) for k,l in sorted(ex.items(),key=lambda z:-len(z[1]))[:7]]
if __name__=='__main__':
    for m in sys.argv[1:] or ('founder','apart'):run(m)
