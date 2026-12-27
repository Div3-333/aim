"""Sutra 4: build every infixed word from a small sound set, with prefixed, suffixed and compound words, and count words with two readings.
   python3 language/tests/infixes.py            both versions: the first draft of the sutra, and the sutra as tested"""
import itertools as I,collections as C,re,sys
K='ktrs';V='au';RV='auAo';F='kgtrs'             # inner consonants, vowels, root vowels (A long, o joined), last consonants (g = a shifted k)
J=lambda *s:[''.join(x) for x in I.product(*s)]
R3=J(K,RV,F);R5=J(K,RV,K,V,F);SHORT_C=J(K,V,K);LONG_C=J(K,V,K,V,K);SHORT_V=J(V,K,V);LONG_V=J(V,K,V,K,V)
SAN={'aa':'A','uu':'U','au':'o','ua':'va','Aa':'A','Au':'o','oa':'ava','ou':'avu'}
ECHO={'A':'a','o':'u'}                           # the short partner of a long or joined vowel
def visarga(s):
    s=re.sub('H(?=k)','x',s);s=re.sub('H(?=t)','s',s);return re.sub('H(?=[gauAovNn])','r',s)
def draft(r,slot,x):
    a,b=r[:slot],r[slot:]
    if x[0] in K:return visarga(a+x+'H'+(b[1:] if slot%2 else b))
    return re.sub('|'.join(SAN),lambda m:SAN[m[0]],a+x+b)
def sutra4(r,slot,x):
    a,b=r[:slot],r[slot:];c=x[0] in K
    if not c:return visarga(a+x+'H'+b) if slot==1 and len(x)==3 else None      # vowel first: slot 1, short
    if slot%2:return visarga(a+x+b[0]+'H'+b[1:])                               # after a consonant: the root's vowel, then visarga
    return visarga(a+x+ECHO.get(a[-1],a[-1])+'H'+b) if len(x)==3 else None     # after a vowel: an echo of it, then visarga
def run(name,ins):
    W=C.defaultdict(set);END={'k':'N','t':'n','r':'rṇ','s':'sn'};PRE=lambda c:{'k':'N','t':'n'}.get(c,'M')
    for r in R3+R5:
        W[r].add(('root',r))
        for slot in range(1,len(r)):
            for x in SHORT_C+LONG_C+SHORT_V+LONG_V:
                w=ins(r,slot,x)
                if not w:continue
                W[w].add(('infix',r,slot,x))
                if len(r)==3 and len(x)==3:
                    for p in ('a','ka'):W[p+PRE(w[0])+w].add(('infix and prefix',p,r,slot,x))
                    if r[-1]!='g':
                        z=re.sub('[xsH]$','r',w[:-1]) if r[-1] in 'kt' else w[:-1]
                        for s in ('a','ak'):W[z+END[r[-1]]+s].add(('infix and suffix',r,slot,x,s))
        for p in ('a','ka','su','taka','ratu'):W[p+PRE(r[0])+r].add(('prefix',p,r))
        if r[-1]!='g':
            for s in ('a','u','ak','atu','akat'):W[r[:-1]+END[r[-1]]+s].add(('suffix',r,s))
    for a in R3:
        for b in R3:W[a+b].add(('compound',a,b))
    bad={w:x for w,x in W.items() if len(x)>1}
    print(f'{name:12} words {len(W):7,}  with two readings {len(bad):7,}',[(w,sorted(x)[:2]) for w,x in list(bad.items())[:2]])
    return len(bad)
if __name__=='__main__':run('first draft',draft);sys.exit(1 if run('sutra 4',sutra4) else 0)
