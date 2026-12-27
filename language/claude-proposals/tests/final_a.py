"""The half-beat a after every word that ends in a consonant (28 December 2026), in the worst case: heard as a full a.
Run: python3 language/claude-proposals/tests/final_a.py KIND PART...
KIND: add = only words that still end in a consonant get it, after the old rule for a half-beat u;
      only = it also takes the place of that half-beat u at the end of a word (heavy endings, and the grades ar, al);
      double = as only, and the last consonant of a heavy ending is doubled (the rule since 28 December 2026).
PART: slots, vowelsuffix, nasals, describers, lastvowel (verb.py); verbs, nouns, plain (stacks_nouns.py); pitch (extra_slots.py);
ends = roots with every kind of last consonant, bare, with infixes and with the suffix -a, with the half-beat a heard as itself and as a full a."""
import re,sys
import verb,stacks_nouns,extra_slots
old=verb.end;V=verb.VOW
def new(w):
    if KIND=='double' and old(w)!=w:w+=w[-1]
    if KIND!='add':w=re.sub('([rl])Y$',r'\1',w)
    else:w=old(w)
    return w+'a' if w[-1] not in V else w
def ends():
    for sound in 'Xa':
        W={};bad={}
        for c in 'kKgG9cCjJ5tTdDnpPbBmsSzZhlrvwy':
            for r in ('gu'+c,'ka'+c,'guta'+c,'tisa'+c):
                L=[(r,(r,))]+[(verb.put(r[:n],x,r[n:]),(r,n,x)) for n in range(1,len(r)) for x in ('tap','ata','pit','nan')]
                for w,t in L:
                    b=new(w);b=b[:-1]+sound if w[-1] not in V else b
                    for f,k in ((b,'bare'),(verb.suf(w)+'a','suffix')):
                        if W.setdefault(f,(k,t))!=(k,t):bad[f]=(W[f],(k,t))
        print('ends, half-beat a heard as',{'X':'itself','a':'a full a'}[sound],f'| words {len(W):,} | two readings {len(bad)}',list(bad.items())[:2],'last consonants',sorted({k[-2] for k in bad}))
if __name__=='__main__':
    KIND=sys.argv[1]
    for m in (verb,stacks_nouns,extra_slots):m.end=new
    for p in sys.argv[2:]:
        print(KIND,end=' ')
        ends() if p=='ends' else extra_slots.run(p,'nasal') if p=='pitch' else stacks_nouns.run(p) if p in('verbs','nouns','plain') else verb.run(p)
