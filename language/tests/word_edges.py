"""Build every root, prefixed and suffixed word from a small sound set and look for words with two readings."""
import itertools as I,collections as C,sys
V='aiu';NAS={'k':'N','g':'N','t':'n','d':'n','p':'m'};ST='kgtdp';HO='rl';HI='s';NA='Nnm'
CONS=ST+HO+HI+NA
near={'r':'n','l':'n','s':'n'}          # nearest nasal for a holder or hiss
def last(c,mode):                        # what the last consonant becomes before a suffix
    if c in NAS:return NAS[c]
    return near[c] if mode=='replace' else c+'n'
def pre(p,c):return p+(NAS.get(c) or (c if c in NA else 'M'))   # anusvara by sandhi; M = plain anusvara
def words(mode,rule2=True,infix=None):
    W=C.defaultdict(set);base='ktp'+HO+HI
    R=[a+v+b for a in CONS for v in V for b in base]
    L=[a+v+m+w+b for a in CONS for v in V for m in CONS if not(rule2 and m in NA) for w in V for b in base]
    P=[v for v in V]+[c+v for c in 'ksr' for v in V];S=['a','i','at','ir']
    for r in R+L:
        W[r].add(('root',r))
        sfx=[(r[:-1]+last(r[-1],mode)+s,s) for s in S]
        for w,s in sfx:W[w].add(('suffix',r,s))
        for p in P:
            W[pre(p,r[0])+r].add(('prefix',p,r))
            for w,s in sfx:W[pre(p,r[0])+w].add(('both',p,r,s))
        if infix=='nasal' and len(r)==3:W[r[0]+'um'+r[1:]].add(('infix',r))
        if infix=='holder' and len(r)==3:
            for h in HO:W[r[0]+h+r[1:]].add(('infix',h,r))
    return W
for a in (dict(mode='replace',rule2=False),dict(mode='replace'),dict(mode='after'),dict(mode='after',infix='nasal'),dict(mode='after',infix='holder')):
    W=words(**a);bad={w:r for w,r in W.items() if len(r)>1}
    kind=C.Counter(tuple(sorted(x[0] for x in r)) if len(r)==2 else 'more' for r in bad.values())
    print(a,'words',len(W),'two readings',len(bad),kind.most_common(4),[ (w,sorted(r)) for w,r in list(bad.items())[:3]])
