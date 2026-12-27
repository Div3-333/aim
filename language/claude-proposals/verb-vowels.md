# The verb: proposals for what is still open

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** What is decided is in [verbs.md](../verbs.md).

## 1. *Vriddhi* and *ati* on the object
On the subject the grades speak about the doer. On the object they can say the same things about the one it is done to:

| Grade | On the subject | So on the object |
|---|---|---|
| *vriddhi*, "growth" | the doer does it strongly | the object is affected **wholly**: eat *up*, burn *down* |
| *ati*, "beyond" | the action goes on to a new subject | the action goes on **to someone else**: for him, to her |

The second one fills a gap: "for someone" had no place in the verb ([verb-coverage.md](verb-coverage.md)). Zulu has *-el-* for it, Nahuatl *-lia*. The noun it is for then stands in the case of i, "for" ([nouns.md](nouns.md)).

## 1b. *Ati* for r̥ and l̥
*Ati* is long on both sides. For r̥ and l̥ that gives **ārā** and **ālā**: the long a of ār and the long a of rā at once. Then every vowel has all six forms, and no tense lacks a new subject. The tests below include them.

## 2. Free places in the person rows
gh, jh, dh and ṅ, ñ, n are not used by the subject and object. They could be: *we* with or without you; someone, something; the further person, as in Cree; oneself.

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
| the same, with ŭ in every compound (now the rule) | 394,452 | **0** |

- **Two grades at once, and nouns:** `python3 language/claude-proposals/tests/stacks_nouns.py`. 182 vowel forms (42 single, 140 double) give 4,914 different persons.

| Part | Words | With two readings |
|---|---|---|
| verbs | 372,812 | **0** |
| describers | 345,276 | **0** |
| nouns with a person as their suffix | 206,280 | **0** |

- **40 vowel forms x 27 people = 1,080 different subjects.** r̥ and l̥ have five forms each, the other vowels six.
- **Included:** not, auxiliary, prefix, suffix, infixes in slots 1 and 2, forms without a person, and bare words with one prefix.
- **Assumed:** an auxiliary is a whole root with a linking a, and a prefix is only CV. If a whole root is also used as a prefix, the two slots look the same.
- **Not included:** words that are not verbs and have two prefixes. They could look like subject + object.
- The earlier test of the vowels alone is `prefix_vowels.py`.

\* General knowledge; still needs a cited source.
