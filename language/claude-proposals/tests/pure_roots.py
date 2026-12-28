"""Pure roots: consonants only, and a grid consonant only as the plain stop of its row.
Checks that the operations (voice, breath, nose, vowels) make every root form of the old count, each from one pure root in one way.
Run from the main folder: python3 language/claude-proposals/tests/pure_roots.py"""
from itertools import product
ROWS=dict(k='k kh g gh ṅ',c='c ch j jh ñ',ṭ='ṭ ṭh ḍ ḍh ṇ',t='t th d dh n',p='p ph b bh m',ṯ='ṯ ṯh ḏ ḏh ṉ')
OPS=['plain','breath','voice','voice and breath','nose']
PARTNER=dict(y='ḻ',r='ṟ',l='ḷ',w=None,ś='ž',ṣ='ẓ',s='z')     # off the grid: voice gives the partner, and w has none
V='a ā i ī u ū ĕ e ŏ o r̥ r̥̄ l̥ l̥̄ ai au'.split()
C={**{k:dict(zip(OPS,v.split())) for k,v in ROWS.items()},**{x:{'plain':x,**({'voice':y} if y else {})} for x,y in PARTNER.items()}}
MID={k:{o:x for o,x in v.items() if x!='y'} for k,v in C.items()}   # a bare y is never in the middle, but its partner may be
def pure(n):return list(product(C,repeat=n))
if __name__=='__main__':
    print('pure roots: two consonants',len(pure(2)),'| three',len(pure(3)),'| together',len(pure(2))+len(pure(3)))
    made={}
    for r in pure(2):
        for (o1,a),(o2,b) in product(C[r[0]].items(),C[r[1]].items()):
            for v in V:made.setdefault((a,v,b),[]).append((r,o1,v,o2))
    print('CVC forms',len(made),'| made in two ways',sum(len(x)>1 for x in made.values()),'| from k-k:',sum(x[0][0]==('k','k') for x in made.values()))
    n=sum(len(C[a])*len(MID[b])*len(C[c]) for a,b,c in pure(3))*len(V)**2
    print('CVCVC forms',n,'| from one root of three stops:',5**3*16**2)
    from easy_roots import rank,clear
    R,_,H=rank();row={x:k for k,o in C.items() for x in o.values()}
    F=[]
    for m in clear(R[:360],H)[0]:
        f=(row[m[2][0]],row[m[2][2]])
        if f not in F:F.append(f)
    print('pure roots behind the clear list:',len(F),' '.join('-'.join(f) for f in F))
