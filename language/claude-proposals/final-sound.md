# Heavy endings: two things to settle

**Not accepted. These are Claude's notes, kept here until the founder says yes.** Decided: a heavy ending doubles its consonant and takes ă, as in *guytapĭkkă* ([sutras.md](../sutras.md)).

## 1. Roots that end in a nasal
A suffix puts a nasal before the last consonant. When that consonant is a nasal itself, the suffix doubles it too. So two words come close, for example with *kan* and the infix *tap*:

| Word | How it is made |
|---|---|
| kaytapĭnn**ă** | heavy ending: doubled, with ă |
| kaytapĭnn**a** | the suffix *-a* |

Only the length of the last vowel tells them apart. **Proposal: a nasal is not doubled,** so the first one is *kaytapĭnă*. A nasal can be held by itself, so it is easy to say without doubling.

## 2. Hardening
Hardening, a doubled last consonant, is one of the shifts that may get a meaning ([shifts.md](../shifts.md)). **In a word with a heavy ending it can no longer be heard,** because the consonant is doubled anyway. This matters only if hardening is given a meaning.

## How it was tested
`python3 language/claude-proposals/tests/final_a.py KIND PART`. ă is heard as a full a, the worst case.

| Part | Words | With two readings |
|---|---|---|
| verbs, all slots | 454,541 | **0** |
| more roots and suffixes | 245,284 | **0** |
| nasals in the middle | 779,101 | **0** |
| describers, all vowel forms at the end | 446,352 | **0** |
| nouns | 309,474 | **0** |
| verbs and nouns without pitch | 592,794 | **0** |
| extra persons and hollow roots | 1,572,528 | **0** |
| every last consonant, with and without *-a* | 3,056 | 64, all roots that end in a nasal |
| the same, with ă heard as itself | 3,120 | **0** |
