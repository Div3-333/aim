"""The front prefixes as one machine: a deep consonant x 7 vowels x every grade (28 December 2026).
Run: python3 language/claude-proposals/tests/front_machine.py visarga | plain | nasal     (HEARD=a in front: the half-beat a is heard as a full a)
plain = the prefix stands straight before the word, as not and the four sounds did at first; nasal = it is joined with the nasal, as every other piece in front of a root.
visarga = the rule now: six consonants as in nasal, and the visarga after its vowel (aH, iH ...) with no nasal, in the shape of the next sound: before k x, c S, tt s with a curled tongue, t s, p F, a hiss the same hiss,
q, the glottal stop and the tight h a tight h (h); before a voiced sound r, a short a with it is o, and a long a loses it, as in Sanskrit, but keeps r before h. A nasal before a vowel is m.
Every prefix stands before verbs, forms without a person, describers, nouns, and roots with and without a suffix; and every prefix before every other one. Letters as in person_rows_full.py, and H = the visarga."""
import re,sys
import verb as V
import person_rows_full as T
from verb import end,pitch,pre,put,suf
SHAPE={**dict.fromkeys('kK','8'),**dict.fromkeys('cC','S'),**dict.fromkeys('wW','$'),**dict.fromkeys('tT','s'),**dict.fromkeys('pP','F'),'s':'s','S':'S','$':'$',**dict.fromkeys('Q!h','h')}
ALL=False                                                                         # True = also before h: 298 words have two readings (a'H + qa'gu9ka = a'qa'H + gu9ka)
SANSKRIT=True                                                                     # a long a before a voiced sound loses its visarga (a'H + gu = a'gu), as in Sanskrit; False = it became r until later on 28 December 2026
def vis(v,w):                                                                     # aH + tu = astu, iH + gu = irgu, aH + gu = ogu
    if v[-1] in 'rl':v+='Y'
    if w[0] in SHAPE:return v+SHAPE[w[0]]+w
    if SANSKRIT and v.endswith("a'") and (w[0]!='q' or ALL):return v+w
    return (v[:-1]+'o' if v[-1]=='a' else v+'r')+w
TWICE=len(sys.argv)>2                                                             # visarga twice = two feelings in one word
def run(join):
    F=dict(V.G);F['R','ati'],F['L','ati']="a'ra'","a'la'";F['i','ati'],F['u','ati']="a'qi'","a'qu'"
    Y=lambda w:w+('Y' if w[-1] in 'rl' else '')
    front=(lambda p,w:pre(p,w)) if join=='nasal' else (lambda p,w:Y(p)+w)
    P=[(c+pitch(s,g),(c,k,g)) for c in T.PERSON for k,s in F.items() for g in '123'];N=[('q'+s,('none',k)) for k,s in F.items()]
    X=[(c+s,(c,k)) for c in 'AhQxf!H' for k,s in F.items()]
    if join=='visarga':
        X=[(x[1:] if x[0]=='H' else x,t) for x,t in X]
        front=lambda p,w:vis(p,w) if V.isv(p[0]) else p+('Y' if p[-1] in 'rl' else '')+('m' if V.isv(w[0]) else V.nas(w[0]))+w
    tails=[]
    for r in ('guk','Zatip','tis')+(('kat','pak','sat','rag','yam','mas') if join=='visarga' else ()):
        tails+=[(r,(r,)),(suf(r)+'a',(r,'suffix')),(pre('pu',r),('prefix',r)),(pre('pawa',r),('auxiliary',r)),(put(r[:2],'aZa',r[2:]),(r,'infix'))]
        for s,ts in P[::41 if join!='visarga' else 97]:
            tails.append((suf(r)+'Y'+s,('noun',r,ts)))
            for o,to in P[::301]+N[::9]:tails.append((pre(s,pre(o,r)),('verb',ts,to,r)))
        for q,tq in N+P[::53]:
            for z in ('a','i',"a'qa",'u'):tails.append((Y(q)+suf(r)+z,('describer',tq,r,z)))
    W={};bad={}
    def add(w,*t):
        w=end(w)
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    for w,t in tails:
        add(w,'no prefix',t)
        for x,tx in X:add(front(x,w),tx,t)
    few=tails[:5]+tails[5::len(tails)//5]
    for x,tx in X:
        for y,ty in X:
            if join=='visarga' and tx[0]==ty[0]=='H' and not TWICE:continue                          # a feeling is said once: twice, 20 words have two readings (a'ra'rguka)
            for w,t in few:add(front(x,front(y,w)),tx,ty,t)
    print(join,'| half-beat a heard as',V.HEARD,f'| prefixes {len(X)} | words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:2])
if __name__=='__main__':run(sys.argv[1])
