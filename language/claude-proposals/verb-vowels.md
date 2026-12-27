# The verb: proposals for what is still open

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** What is decided is in [verbs.md](../verbs.md).

## 1. Free places in the person rows
gh, jh, dh and ṅ, ñ, n are not used by the subject and object. They could be: *we* with or without you; someone, something; the further person, as in Cree; oneself.

## 2. h in place of ʔ
**The founder is considering this (28 December 2026):** ʔ sounds choppy, so h would take over all its work, and h would be forbidden in roots.

| Where | With ʔ, now | With h |
|---|---|---|
| no object | kûṁʔuṅguk | **kûṁhuṅguk** |
| two vowels held apart | aʔa, āʔa | **aha, āha** |
| the edge of an infix | gyataʔuk, guʔatayk | **gyatahuk, guhatayk** |

- **It works.** *hi-* and the other willing forms stand where the subject goes, and "no object" stands where the object goes. They never meet. Tested in `moods.py` with every ʔ said as h: 804,912 words, **0** with two readings.
- **The condition:** no root may hold h.
- **The cost:** h is *release*, and a root could no longer say it. Its partner ħ, *constriction*, would stay in roots alone. ḥ is release too, but it is also kept for grammar.
- ʔ would then be free.

## How it was tested
`python3 language/claude-proposals/tests/verb.py`

| Part | Words | With two readings |
|---|---|---|
| every subject with every object, one root | 1,209,600 | **0** |
| all slots, a sample of the people | 454,541 | **0** |
| more roots and suffixes | 244,420 | **0** |
| roots and infixes with a nasal in the middle | 778,021 | **0** |
| describers against forms without a person, words with a suffix, and verbs | 343,060 | **0** |
| the same, with all 40 vowel forms at the end | 446,352 | **0** |
| an earlier, smaller run with the pitches taken away | 186,100 | 6,240: pitch is doing the work |
| `middle_nasal.py`: every small root, no verb slots, compounds without ŭ | 386,946 | 5,562, such as *kantak* |
| the same, with ŭ in every compound (the rule before ă) | 394,452 | **0** |

- **Two grades at once, and nouns:** `python3 language/claude-proposals/tests/stacks_nouns.py`. 182 vowel forms (42 single, 140 double) give 4,914 different persons.

| Part | Words | With two readings |
|---|---|---|
| verbs | 372,812 | **0** |
| describers | 345,276 | **0** |
| nouns with a person as their suffix, with and without pitch | 309,474 | **0** |
| verbs and nouns all without pitch, nouns with ŭ and ĭ, describers with pitch | 592,794 | **0** |
| the same, with describers without pitch too | 611,781 | 21, all describers, such as *takanta* |

- **Extra persons and hollow roots:** `python3 language/claude-proposals/tests/extra_slots.py PART JOIN`. A sample of persons, 14 hollow roots, up to two extra persons, and prefixes that look like persons (*ti-*, *ka-*).

| Pitch | Hollow root joins with | Words | With two readings |
|---|---|---|---|
| **kept** | **nasal + ŭ** (the rule) | 1,572,528 | **0** |
| kept | ŭ alone | 1,556,976 | 15,552, such as *gârŭ-* |
| left out | nasal + ŭ | 1,380,720 | 19,008, all an extra person against a prefix |

- **The half-beat ă:** `python3 language/claude-proposals/tests/final_a.py`, with every root of a small alphabet. `verb.py`, `stacks_nouns.py` and `extra_slots.py` now use the rule too. With `HEARD=a` in front they test the worst case, where ă is heard as a full a.

| Part | Words | ă heard as itself | ă heard as a |
|---|---|---|---|
| every small root, bare, hardened, with a suffix and in compounds | 136,032 | 72, all heavy roots with hardening | 5,128 of 130,936, mostly heavy roots that end in a nasal, such as *gānnă* and *gānna* |
| verbs, all slots | 454,541 | **0** | **0** |
| nasals in the middle | 779,101 | **0** | **0** |
| describers, all vowel forms at the end | 446,352 | **0** | **0** |
| nouns | 309,474 | **0** | **0** |
| verbs and nouns without pitch | 592,794 | **0** | **0** |
| extra persons and hollow roots | 1,572,528 | not run | **0** |

- **Willing:** `python3 language/claude-proposals/tests/moods.py`. All 40 vowel forms on h, every person after it, with and without a second person, and with prefixes that look like persons (*ti-*, *tu-*): 804,592 words, **0** with two readings, also when ă is heard as a full a.
- **40 vowel forms x 27 people = 1,080 different subjects.** r̥ and l̥ have five forms each, the other vowels six.
- **Included:** not, auxiliary, prefix, suffix, infixes in slots 1 and 2, forms without a person, and bare words with one prefix.
- **Assumed:** an auxiliary is a whole root with a linking a, and a prefix is only CV. If a whole root is also used as a prefix, the two slots look the same.
- **Not included:** words that are not verbs and have two prefixes. They could look like subject + object.
- The earlier test of the vowels alone is `prefix_vowels.py`.

\* General knowledge; still needs a cited source.
