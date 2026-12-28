"""The pronoun machine: person + [colour x grade] + side. Every form and its literal meaning is composed from the options below; no word is listed (28 December 2026).
Run: python3 language/claude-proposals/tests/derive.py            (builds all, checks that each form has one meaning and each meaning one form)
     python3 language/claude-proposals/tests/derive.py WORD ...    (reads any pronoun, with its pitch, back into its options)"""
import sys,unicodedata as U
N=lambda s:U.normalize('NFC',s)
# Slot 1: X, the one meant = row x column x pitch
ROW={'k':'the speaker','c':'the listener','t':'neither of the two','ṭ':'one still to be named','p':'someone or something not named','ṯ':'the other one'}
COLUMN=['one','two','many','all']
FORM={'k':'k kh g gh','c':'c ch j jh','t':'t th d dh','ṭ':'ṭ ṭh ḍ ḍh','p':'p ph b bh','ṯ':'ṯ ṯh ḏ ḏh'}
PITCH={'\u0302':'masculine','\u0331':'feminine','\u0300':'neuter'}
# Slot 2: how the sentence is tied to X = colour x grade
COLOUR={'a':('X brings it about','power'),'u':('it reaches X','extent'),'i':('it is for X','enough'),'r̥':('it goes with X','manner'),'l̥':('it is at X','position'),'ĕ':('it starts from X','likeness'),'ŏ':('it belongs to X','quality')}
GRADE=['the bare tie','the tie as a lasting quality','fully','over','under','beyond']
G={'a':'a ā aha āha ahā āhā','i':'i ī ai āi aī āhī','u':'u ū au āu aū āhū','ĕ':'ĕ e ahĕ āhĕ ahe āhe','ŏ':'ŏ o ahŏ āhŏ aho āho','r̥':'r̥ r̥̄ ar ār rā ārā','l̥':'l̥ l̥̄ al āl lā ālā'}
# Slot 3: where X is = the rows again; breath = respect for X, voice = X includes the listener
PLACE={'k':'right here, in reach','c':'in front of my eyes','t':'that one, yonder','ṭ':'which: still to be named','p':'some, any','ṯ':'out of sight'}
END=['','; honoured','; the listener counted in','; the listener counted in, honoured']      # plain, breath, voice, both
SIDE={f:PLACE[r]+e for r in PLACE for f,e in zip(FORM[r].split(),END)}
def pitched(v,p):
    v=N(v)
    for i,ch in enumerate(v):
        if ch in N('aiueoāīūĕŏē'):return N(v[:i+1]+p+v[i+1:])
    return N(v+p)                                                     # r and l themselves carry it
def build():
    for r,row in ROW.items():
        for f,col in zip(FORM[r].split(),COLUMN):
            for p,gender in PITCH.items():
                for c,(tie,scale) in COLOUR.items():
                    for g,v in zip(GRADE,G[c].split()):
                        for s,side in SIDE.items():
                            w=f+pitched(v,p);w+='ŭ' if v[-1] in 'rl' else ''
                            yield N(w+s),(f'X = {row}, {col}, {gender}',f'tie: {tie}'+('' if g==GRADE[0] else f'; {g}' if g==GRADE[1] else f'; {scale}: {g}'),f'X is {side}')
if __name__=='__main__':
    F={};two=0;n=0
    for w,m in build():
        n+=1;two+=F.setdefault(w,m)!=m
    for w in sys.argv[1:]:print(w,'=',' | '.join(F.get(N(w),('not a pronoun',))))
    if len(sys.argv)==1:
        print(f'pieces: {len(ROW)} rows, {len(COLUMN)} columns, {len(PITCH)} pitches, {len(COLOUR)} colours, {len(GRADE)} grades | built {n:,} | different forms {len(F):,} | forms with two meanings {two} | different meanings {len(set(F.values())):,}')
