# The verb: proposals for what is still open

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** What is decided is in [verbs.md](../verbs.md).

## 1. A suffix ends in a vowel
Sutra 2 now puts a nasal in front of the last consonant. A nasal before a consonant is also what a prefix does:

| Word | Could be | Or |
|---|---|---|
| guṅkat | guk + the suffix *-at* | the prefix *gu-* + the root kat |
| guṅkati | guk + the suffix *-ati* | nothing else: *kati* is not a root |

**Every root ends in a consonant. So let every suffix end in a vowel,** and the two can never be mistaken.

- It also settles *tasnat*, the last clash from sutra 4. It could be tas + nat, or tas + *-at*. If *-at* cannot be a suffix, it is only the compound, and no ŭ is needed.
- **The ban on a lone nasal in C2 may no longer be needed.** It was there because a lone nasal marked a suffix, and now it does not. Lifting it would allow roots such as *gumat*. Not tested.

## 2. Which *adhika* is which
The heavy side shows where the force is:
- **āi, a is heavy: causative.** a is the source, so this person makes it happen.
- **aī, the vowel is heavy: passive.** The weight is away from the source, so it happens to this person.

## 3. The other grades

| Grade | On the subject | On the object |
|---|---|---|
| *shunya* | plain | plain |
| *guna*, held longer | **wants to** | **modal**: can, must |
| *vriddhi*, "growth" | **strongly**, again and again | |
| *ati*, "beyond" | **switch reference**: the next verb has another subject | |

## 4. A turned *adhika* for r̥ and l̥
They have only ār and āl, so one of passive and causative cannot be said in those two tenses. **Turn the letters round: rā and lā.** Sanskrit also swaps r̥ and ra. The test below includes them. The cost is three consonants together when the object has one: *kaṅkrāṅguk*.

## 5. Two rules the test asks for
1. **A long root may not have the same consonant as C1 and C2.** *kukat* could be a root, or *kat* reduplicated. Semitic roots avoid this too*.
2. **ar and al take ŭ before ṁ:** *kárŭṅguk*, because *kárṅguk* has three consonants together.

## 6. Free places in the person rows
gh, jh, dh and ṅ, ñ, n are not used by the subject and object. They could be: *we* with or without you; someone, something; the further person, as in Cree; oneself.

## How it was tested
`python3 language/claude-proposals/tests/verb.py`

| Part | Words | With two readings |
|---|---|---|
| every subject with every object, one root | 1,209,600 | **0** |
| all slots, a sample of the people | 464,485 | 37, all from roots such as *kukat* |
| the same, with rule 5.1 | 331,735 | **0** |
| more roots, suffixes *-a, -at, -ik* | 257,477 | 1,093 |
| more roots, suffixes *-a, -ati* | 218,560 | **0** |

- The founder's own forms give 38 vowels x 27 people = **1,026 different subjects.** The test adds the 54 that rā and lā would give.
- **Included:** not, auxiliary, prefix, suffix, infixes in slots 1 and 2, forms without a person, and bare words with one prefix.
- **Assumed:** an auxiliary is a whole root with a linking a, and a prefix is only CV. If a whole root is also used as a prefix, the two slots look the same.
- **Not included:** words that are not verbs and have two prefixes. They could look like subject + object.
- The earlier test of the vowels alone is `prefix_vowels.py`.

\* General knowledge; still needs a cited source.
