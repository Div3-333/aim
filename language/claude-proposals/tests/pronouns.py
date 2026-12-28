"""Pronouns, words of their own: person consonant + case vowel + last consonant (28 December 2026). Pointed nouns = the same three at the end of a noun, tried as well.
Run: python3 language/claude-proposals/tests/pronouns.py pitch | flat | flatnoun
pitch = pronouns and pointed nouns keep their pitch, verbs and plain nouns may leave it out; flat = pronouns may leave it out too; flatnoun = only pointed nouns may leave it out, pronouns keep it.
Against: every CVC root of the alphabet below with every root vowel, some CVCVC roots, prefixes, front prefixes, suffixes, infixes, compounds, plain nouns, describers, hollow roots and verbs.
Letters as in person_rows_full.py. Last consonant: any of the 20 person consonants."""
import sys,re
import verb as V
from verb import end,pitch,pre,put,suf,comp
import person_rows_full as B
F=dict(V.G);F['R','ati'],F['L','ati']="a'ra'","a'la'";F['i','ati'],F['u','ati']="a'qi'","a'qu'"
CONS=B.PERSON[:20]
P=[(c+pitch(s,g),(c,k,g)) for c in B.PERSON for k,s in F.items() for g in '123'];N=[('q'+s,('none',k)) for k,s in F.items()]
bare=lambda w:re.sub('[123]','',w)
Y=lambda w:w+('Y' if w[-1] in 'rl' else '')
def run(part):
    W={};bad={}
    def add(w,*t,free=False):
        for x in ([w,bare(w)] if free else [w]):
            x=end(x);u=t if x==end(w) else tuple(str(i).replace("'1'","-").replace("'2'","-").replace("'3'","-") for i in t)
            if W.setdefault(x,u)!=u:bad[x]=(W[x],u)
    for q,tq in P:
        add(q,'person alone',tq,free=part=='flat')
        for c in CONS:
            add(Y(q)+c,'pronoun',tq,c,free=part=='flat')
            add(pre('Qa',Y(q)+c),'asked pronoun',tq,c,free=part=='flat')
    RV=['a',"a'",'i',"i'",'u',"u'",'e','o','ai','au',"R","E","O"]
    R3=[a+v+b for a in CONS+['s','y','m'] for v in RV for b in CONS+['s','r','m']]
    R5=['puwak','Zatip','takat','gutak','kagat']
    for r in R3+R5:
        add(r,'root',r)
        for p in ('ta','ku','pi'):add(pre(p,r),'prefix',p,r)
        for f in ('Qa','Aa','xu'):add(pre(f,r),'front',f,r)
        for z in ("a","ati"):add(suf(r)+z,'suffix',r,z)
    SM=['guk','tak','kat','pid','tis','gar']+R5
    for r in SM:
        for q,tq in P:
            add(suf(r)+'Y'+q,'noun',r,tq,free=True)
            for c in CONS[::1 if r in('guk','tak') else 7]:add(suf(r)+'Y'+Y(q)+c,'pointed noun',r,tq,c,free=part!='pitch')
            for z in list(F.values())[::3]:add(Y(q)+suf(r)+z,'describer',tq,r,z)
        for q,tq in P[::13]+N:
            for s,ts in P[::7]:add(pre(s,pre(q,r)),'verb',ts,tq,r,free=True)
        for a in SM:add(comp(a,r),'compound',a,r);add(put(r[:2],a,r[2:]),'infix',a,r)
    k={}
    for w,(a,b) in bad.items():k.setdefault((a[0],b[0]),[]).append((w,a,b))
    print(part,f'| words {len(W):,} | two readings {len(bad):,}')
    for n,l in k.items():print('  ',n,len(l),l[0])
if __name__=='__main__':run(sys.argv[1])
