"""Five person rows, the fourth column, the four sounds in front, and h inside ati (28 December 2026), in the full verb.
Run: python3 language/claude-proposals/tests/person_rows_full.py verbs | words | flat | nohati     (HEARD=a in front: the half-beat a is heard as a full a)
verbs = every person form as a subject and as an object, with the front sounds, not, willing, prefixes and an auxiliary; words = the same persons in nouns and participles, against
prefixes, infixes and suffixes made of the same sounds; flat = verbs and nouns with every pitch left out; nohati = words, with ati as it was (a'i' and not a'qi').
Letters as in verb.py, and: w W z Z 7 = the t-row with a curled tongue (one, two, many, the other, nasal); p P b B = the p row; G J D = gh jh dh; Q x f ! = q, gamma, ghayn, the glottal stop."""
import re,sys
import verb as V
from verb import end,pitch,pre,put,suf
V.ROW.update({**dict.fromkeys('G','9'),**dict.fromkeys('J','5'),**dict.fromkeys('D','n'),**dict.fromkeys('wWzZ7','7'),**dict.fromkeys('PB','m')})
PERSON=list('kKgGcCjJtTdDwWzZpPbB')+['9G','5J','nD','7Z','mB']                      # the last five: the other, inanimate (a nasal before gh jh dh and the rest)
def run(part):
    F=dict(V.G);F['R','ati'],F['L','ati']="a'ra'","a'la'"
    if part!='nohati':F['i','ati'],F['u','ati']="a'qi'","a'qu'"
    flat=part=='flat';W={};bad={}
    def add(w,*t):
        w=end(w)
        if flat:w=re.sub('[123]','',w)
        if W.setdefault(w,t)!=t:bad[w]=(W[w],t)
    Y=lambda w:w+('Y' if w[-1] in 'rl' else '')
    P=[(c+pitch(s,g),(c,k,'' if flat else g)) for c in PERSON for k,s in F.items() for g in '123'];N=[('q'+s,('none',k)) for k,s in F.items()]
    ATI=[x for x in P if x[1][1][1]=='ati']
    R=['guk','kat','wup','pid','DuB','tis','gar','puwak','Zatip'];PRE=['','pu','wi','Da',"ka'"];AUX=['','pawa'];FRONT=[a+s for a in 'Qxf!' for s in ("a","i","u","a'qi'","ai")]
    for r in R:
        stems=[(r,(r,)),(suf(r)+'a',(r,'suffix',('a','shunya'))),(suf(r)+"a'qi'",(r,'suffix',('i','ati') if part!='nohati' else 'ahi')),(put(r[:2],'aZa',r[2:]),(r,'infix 2')),(put(r[:1],'piD',r[1:]),(r,'infix 1'))]
        for w,t in stems:
            for p in PRE:
                for a in AUX:
                    x=pre(p,w) if p else w;y=pre(a,x) if a else x;k=(a,p)+t;add(y,'no verb',k)
                    plain=not(a or p) and len(t)==1
                    for o,to in (P[::19]+N[::3]+ATI[::7] if plain else P[::97]+N[::11]):
                        b=pre(o,y)
                        for s,ts in (P[::5]+ATI if plain and r in('guk','Zatip') and part=='verbs' else P[::61]+ATI[::23]):
                            v=pre(s,b);add(v,'verb',ts,to,k)
                            if plain and hash(v)%7==0:
                                for f in FRONT:add(f+v,'front',f,'verb',ts,to,k);add(f+'Aa'+v,'front',f,'not','verb',ts,to,k)
                                add('Aa'+v,'not','verb',ts,to,k)
                    if plain:
                        for s,ts in P[::3]:
                            for h in ('hi',"ha'qi'",'hai'):add(pre(h,pre(s,y)),'willing',h,ts,k)
        for s,ts in P[::1 if part!='verbs' else 7]:add(suf(r)+'Y'+s,'noun',r,ts)
        if part in('words','nohati'):
            for z,tz in ((s,k) for k,s in F.items()):
                for q,tq in P[::3]+N:add(Y(q)+suf(r)+z,'participle',tq,r,tz)
                for p in PRE[1:]:add(pre(p,suf(r)+z),'no verb',('',p,r,'suffix',tz))
                add(suf(r)+z,'no verb',('','',r,'suffix',tz))
                for f in FRONT:
                    for q,tq in N[::5]:add(f+Y(q)+suf(r)+z,'front',f,'participle',tq,r,tz)
    bad={w:b for w,b in bad.items()}
    print(part,'| half-beat a heard as',V.HEARD,f'| words {len(W):,} | two readings {len(bad):,}',list(bad.items())[:4])
if __name__=='__main__':run(sys.argv[1])
