"""The half-beat a after every word that ends in a consonant (28 December 2026), in the worst case: heard as a full a.
Run: python3 language/claude-proposals/tests/final_a.py KIND PART...
KIND: add = only words that still end in a consonant get it, after the old rule for a half-beat u;
      only = it also takes the place of that half-beat u at the end of a word (heavy endings, and the grades ar, al).
PART: slots, vowelsuffix, nasals, describers, lastvowel (verb.py); verbs, nouns, plain (stacks_nouns.py); pitch (extra_slots.py)."""
import re,sys
import verb,stacks_nouns,extra_slots
old=verb.end;V=verb.VOW
def new(w):
    if KIND=='only':w=re.sub('([rl])Y$',r'\1',w)
    else:w=old(w)
    return w+'a' if w[-1] not in V else w
if __name__=='__main__':
    KIND=sys.argv[1]
    for m in (verb,stacks_nouns,extra_slots):m.end=new
    for p in sys.argv[2:]:
        print(KIND,end=' ')
        extra_slots.run(p,'nasal') if p=='pitch' else stacks_nouns.run(p) if p in('verbs','nouns','plain') else verb.run(p)
