# Tense and aspect in the vowel

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The founder's table is in [verbs.md](../verbs.md).

## One change, so that all 28 forms differ
Every *vriddhi* puts **a** in front of the vowel, and every *ati* puts **a** in front of the long one. i, u, r̥ and l̥ join with it. But a, ĕ and ŏ lose themselves when they join: a + a is only ā, and ĕ and i both give ai.

**So hold those three apart with ʔ,** as sutra 4 does wherever two vowels would meet.

| Vowel | Plain | *Guna* | *Vriddhi* | *Ati* |
|---|---|---|---|---|
| a | gak | gāk | **gaʔak** | **gaʔāk** |
| i | gik | gīk | gaik | gaīk |
| u | guk | gūk | gauk | gaūk |
| r̥ | gr̥k | gr̥̄k | garkŭ | gārkŭ |
| l̥ | gl̥k | gl̥̄k | galkŭ | gālkŭ |
| ĕ | gĕk | gek | **gaʔĕk** | **gaʔek** |
| ŏ | gŏk | gok | **gaʔŏk** | **gaʔok** |

It cannot be taken for an infix, because an infix with ʔ at one end always has y at the other.
The ŭ in the r̥ and l̥ rows is the founder's step 4 of sutra 4, used for any word that ends in two consonants.

## What each could mean
Nothing new to learn: each tense comes from what the vowel already means, and each grade from what is done to it.

| Vowel | It means | Tense |
|---|---|---|
| a | source | it came to be: **past** |
| u | unfolding | it unfolds: **present** |
| i | will | it will be: **future** |
| r̥ | a flash | **just now**, all at once |
| l̥ | stillness | **always** true |
| ĕ | a with i, will inside the past | **was going to** |
| ŏ | a with u, a past still unfolding | **since then**, up to now |

| Grade | What is done | Aspect |
|---|---|---|
| plain | nothing | the bare event, seen as a whole |
| *guna* | the vowel is held longer | it **goes on** |
| *vriddhi* | a, the source, stands behind it | it is **complete** |
| *ati* | the source stands behind a held vowel | it is complete and its **result lasts** |

## How it was tested
`python3 language/claude-proposals/tests/verb_vowels.py`

| | Different forms, of 28 | Words tested | With two readings |
|---|---|---|---|
| the founder's table | 23 | 207,424 | 58,144 |
| with ʔ for a, ĕ and ŏ | **28** | 272,704 | 128 |

- **The 128 left** all come from ar and al: *tarna* could be tar with a suffix, or tr̥t in *vriddhi* with a suffix; *tartat* could be the compound tar + tat, or the long root tr̥tat in *vriddhi*. Not settled.
- **Sounds used:** t, r, l, y for the consonants; all seven vowels in four grades for the first vowel, a and i for the second.
- **Words built:** short and long roots, one and two prefixes, one infix in any slot, a prefix with an infix, suffixes, and compounds of two short roots.
