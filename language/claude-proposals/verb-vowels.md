# The verb: proposals for what is still open

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** What is decided is in [verbs.md](../verbs.md).

## 1. Which vowel is which tense
Each tense is matched to what its vowel already means, so there is nothing to memorise.

| Vowel | It means | Tense | Sanskrit *lakara* |
|---|---|---|---|
| **a** | source, where it came from | **past** | *laṅ* |
| **u** | unfolding | **present** | *laṭ* |
| **i** | will | **future** | *lṛṭ* |
| **r̥** | a flash, all at once | **aorist**: it happened, once | *luṅ* |
| **l̥** | stillness | **perfect**: it is done and stands | *liṭ* |
| **ĕ** | a with i, will at the source | **optative**: may it be. Sanskrit has e here too: *bhavet* | *liṅ* |
| **ŏ** | a with u, unfolding from a source | **periphrastic** | *luṭ*, if the periphrastic future is meant |

**It fits Panini.** Of his ten *lakaras*, seven are these tenses. The command (*loṭ*) is Aim's prefix, and the conditional (*lṛṅ*) is a suffix. The Vedic *leṭ* is the one left out.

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

## 6. Watch: suffixes and the last consonant
A suffix turns the last consonant into a nasal, so *guk*, *gug* and *gukh* fall together before a question or an "if". This matters only if the shifts of the last consonant get a job. Passive and causative no longer need them.

## 7. Free places in the person rows
gh, jh, dh and ṅ, ñ, n are not used by the subject and object. They could be: *we* with or without you; someone, something; the further person, as in Cree; oneself.

## How it was tested
`python3 language/claude-proposals/tests/verb.py`

| Part | Words | With two readings |
|---|---|---|
| every subject with every object, one root | 1,209,600 | **0** |
| all slots, a sample of the people | 309,697 | 27, all from roots such as *kukat* |
| the same, with rule 5.1 | 221,165 | **0** |

- The founder's own forms give 38 vowels x 27 people = **1,026 different subjects.** The test adds the 54 that rā and lā would give.
- **Included:** not, auxiliary, prefix, suffix, infixes in slots 1 and 2, forms without a person, and bare words with one prefix.
- **Assumed:** an auxiliary is a whole root with a linking a, and a prefix is only CV. If a whole root is also used as a prefix, the two slots look the same.
- **Not included:** words that are not verbs and have two prefixes. They could look like subject + object.
- The earlier test of the vowels alone is `prefix_vowels.py`.

\* General knowledge; still needs a cited source.
