"""The pronoun machine: person + [colour x grade] + side. Every form and its literal meaning is composed from the options below; no word is listed (28 December 2026).
Run: python3 language/claude-proposals/tests/derive.py            (builds all, checks that each form has one meaning and each meaning one form)
     python3 language/claude-proposals/tests/derive.py WORD ...    (reads any pronoun, with its pitch, back into its options)"""
import sys,unicodedata as U
N=lambda s:U.normalize('NFC',s)
# Slot 1: X, the one meant = row x column x pitch
ROW={'k':'the speaker','c':'the listener','t':'neither of the two','ṭ':'one still to be named','p':'anyone or anything'}
COLUMN={'plain':'one','breath':'two','voice':'many','both':'the other','both, nasal':'the other, not living'}
FORM={'k':'k kh g gh ṅgh','c':'c ch j jh ñjh','t':'t th d dh ndh','ṭ':'ṭ ṭh ḍ ḍh ṇḍh','p':'p ph b bh mbh'}
PITCH={'\u0302':('masculine','one'),'\u0331':('feminine','two'),'\u0300':('neuter','many')}   # gender; in the other's columns, number
# Slot 2: how the sentence is tied to X = colour x grade
COLOUR={'a':('X brings it about','power'),'u':('it reaches X','extent'),'i':('it is for X','enough'),'r̥':('it goes with X','manner'),'l̥':('it is at X','position'),'ĕ':('it starts from X','likeness'),'ŏ':('it belongs to X','quality')}
GRADE=['the bare tie','the tie as a lasting quality','fully','over','under','beyond']
G={'a':'a ā aha āha ahā āhā','i':'i ī ai āi aī āhī','u':'u ū au āu aū āhū','ĕ':'ĕ e ahĕ āhĕ ahe āhe','ŏ':'ŏ o ahŏ āhŏ aho āho','r̥':'r̥ r̥̄ ar ār rā ārā','l̥':'l̥ l̥̄ al āl lā ālā'}
# Slot 3: whose side X is on = the rows again
SIDE={'k':'with the speaker','c':'with the listener','t':'with neither','ṭ':'still to be named','p':'anywhere'}
def pitched(v,p):
    v=N(v)
    for i,ch in enumerate(v):
        if ch in N('aiueoāīūĕŏē'):return N(v[:i+1]+p+v[i+1:])
    return N(v+p)                                                     # r and l themselves carry it
def build():
    for r,row in ROW.items():
        for f,col in zip(FORM[r].split(),COLUMN.values()):
            for p,(gender,number) in PITCH.items():
                for c,(tie,scale) in COLOUR.items():
                    for g,v in zip(GRADE,G[c].split()):
                        for s,side in SIDE.items():
                            w=f+pitched(v,p);w+='ŭ' if v[-1] in 'rl' else ''
                            yield N(w+s),(f'X = {row}, {col}, {number if "other" in col else gender}',f'tie: {tie}'+('' if g==GRADE[0] else f'; {g}' if g==GRADE[1] else f'; {scale}: {g}'),f'X is {side}')
if __name__=='__main__':
    F={};two=0;n=0
    for w,m in build():
        n+=1;two+=F.setdefault(w,m)!=m
    for w in sys.argv[1:]:print(w,'=',' | '.join(F.get(N(w),('not a pronoun',))))
    if len(sys.argv)==1:
        print(f'pieces: {len(ROW)} rows, 4 columns, not living, {len(PITCH)} pitches, {len(COLOUR)} colours, {len(GRADE)} grades | built {n:,} | different forms {len(F):,} | forms with two meanings {two} | different meanings {len(set(F.values())):,}')
