"""Sutra 4 with any number of slots filled at once, in roots of two and three consonants.
Run: python3 language/claude-proposals/tests/sutra4_slots.py KIND MODE   (KIND: C, V or CV first infixes; MODE: stop as written, stopy with the half-beat i at the open end)
Sounds: t, s, y and a, i. Short infixes fill any slots; long ones fill at most two."""
import itertools as T,os,sys
from sutra4 import put,end,VOW
J=lambda *s:[''.join(x) for x in T.product(*s)]
def run(kind,mode):
    K,V='tsy','ai';S=[];L=[]
    if 'C' in kind:S+=J('ts',V,K);L+=J('t',V,K,V,'ts')
    if 'V' in kind:S+=J(V,K,V);L+=J(V,'ty',V,'ts',V)
    seen={};bad=set();one=set();ex={}
    def add(r,f):
        w=r
        for n in range(len(f),0,-1):
            if f[n-1]:w=put(w[:n],f[n-1],w[n:],mode)
        w=end(w)
        if w in seen and seen[w]!=(r,f):
            bad.add(w);a=sorted([sum(map(bool,f)),sum(map(bool,seen[w][1]))]);ex.setdefault((len(r),len(seen[w][0]),*a),(w,(r,f),seen[w]))
        else:seen[w]=(r,f)
    for r in J('ts',V,'ts')+J('ts',V,'ty',V,'t'):
        n=len(r)-1
        for f in T.product(*[['']+(S if n==2 else S[::2]+S[1:2])]*n):add(r,f)
        for a,b in T.combinations(range(n),2):
            for x in ['']+S+L:
                for y in ['']+S+L:
                    f=['']*n;f[a]=x;f[b]=y;add(r,tuple(f))
    print(kind,mode,f'| words {len(seen):,} | two readings {len(bad):,}',*list(ex.values())[:4],sep='\n   ')
if __name__=='__main__':run(*sys.argv[1:3])
