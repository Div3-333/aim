"""Core words as infixes: is every word that has a core word inside another one different?
Run from the main folder: python3 language/claude-proposals/tests/core_infix.py"""
import re
import readme_forms as F
import core_words as C
V='|'.join(sorted(C.VOW,key=len,reverse=True));K='|'.join(sorted(C.CONS,key=len,reverse=True))
W={};bad=[]
def add(w,*t):
    if W.setdefault(F.N(w),t)!=t:bad.append((w,W[F.N(w)],t))
core=[w for w in F.CORE if 'ă' not in w]
for w in core:add(w,w)
for a in core:
    for b in core:
        for l in F.LINK:add(F.comp(a,l,b),a,l,b)
        c,v,d=re.fullmatch(f'({K})({V})({K})',a).groups()
        add(c+'ĭ'+b+'y'+v+d,a,'slot 1',b);add(c+v+'y'+b+'ĭ'+d,a,'slot 2',b)
        for x in core:add(c+'ĭ'+b+'y'+v+'y'+x+'ĭ'+d,a,'both',b,x)
print(f'{len(W):,} words, {len(bad)} with two readings',bad[:5])
