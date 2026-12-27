# The verb: proposals for what is still open

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** What is decided is in [verbs.md](../verbs.md).

## 1. Should the vowel at the end carry a grade too?
The founder asked whether the grade should agree on both vowels. **Proposal: no agreement, and one exception.**

- **With a person: no.** The person already carries the grade. Saying it twice adds nothing to hear and one more thing to get wrong.
- **Without a person: yes, there.** *kakanta* has no person, so "having **been** done" has nowhere else to put the passive:

| Form of *kat* | Vowel at the end | Meaning |
|---|---|---|
| kakanta | a | having done |
| kakant**āʔa** | a, passive | having **been** done |
| kakant**u** | u | while doing |
| kakant**āu** | u, passive | while **being** done |

One rule covers both: **the grade stands on the person; if there is no person, on the last vowel.**
Grades that end in r or l cannot stand there, so r̥ and l̥ have no passive at the end.

## 2. The other grades

| Grade | On the subject | On the object |
|---|---|---|
| *shunya* | plain | plain |
| *guna*, held longer | **wants to** | **modal**: can, must |
| *vriddhi*, "growth" | **strongly**, again and again | |
| *ati*, "beyond" | **switch reference**: the next verb has another subject | |

## 3. A turned *adhika* for r̥ and l̥
ār and āl are passive by their shape, so these two tenses have no causative. **Turn the letters round: rā and lā.** Now the vowel comes last, as in the other causatives. Sanskrit also swaps r̥ and ra. The test below includes them. The cost is three consonants together when the object has one: *kaṅkrāṅguk*.

## 4. ar and al before ṁ
They take ŭ: *kârŭṅguk*, because *kârṅguk* has three consonants together.

## 5. Free places in the person rows
gh, jh, dh and ṅ, ñ, n are not used by the subject and object. They could be: *we* with or without you; someone, something; the further person, as in Cree; oneself.

## How it was tested
`python3 language/claude-proposals/tests/verb.py`

| Part | Words | With two readings |
|---|---|---|
| every subject with every object, one root | 1,209,600 | **0** |
| all slots, a sample of the people | 454,037 | **0** |
| more roots and suffixes | 244,420 | **0** |
| roots and infixes with a nasal in the middle | 778,021 | **0** |
| describers against forms without a person, words with a suffix, and verbs | 198,580 | **0** |
| the same with the pitches taken away | 186,100 | 6,240: pitch is doing the work |
| `middle_nasal.py`: every small root, no verb slots, compounds without ŭ | 386,946 | 5,562, such as *kantak* |
| the same, with ŭ in every compound (now the rule) | 394,452 | **0** |

- The founder's own forms give 38 vowels x 27 people = **1,026 different subjects.** The test adds the 54 that rā and lā would give.
- **Included:** not, auxiliary, prefix, suffix, infixes in slots 1 and 2, forms without a person, and bare words with one prefix.
- **Assumed:** an auxiliary is a whole root with a linking a, and a prefix is only CV. If a whole root is also used as a prefix, the two slots look the same.
- **Not included:** words that are not verbs and have two prefixes. They could look like subject + object.
- The earlier test of the vowels alone is `prefix_vowels.py`.

\* General knowledge; still needs a cited source.
