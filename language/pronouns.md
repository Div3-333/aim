# Pronouns and pointing words
**Decided by the founder, 28 December 2026.** A pronoun is a word of its own. It is never part of a verb.

## 1. The shape
**person consonant + case vowel, with the gender pitch + last consonant = CVC**

| Piece | Says | The same as in |
|---|---|---|
| **first consonant** | who it is, and how many | the persons ([verbs.md](verbs.md), section 2) |
| **vowel** | the case | the noun ([nouns.md](nouns.md), section 3) |
| **pitch on that vowel** | the gender | the persons |
| **last consonant** | whose side it is on | the five rows of persons again |

**t + à + k = tàk,** this (neuter, the doer): it, at my side.

- **It ends like any word:** ă closes it. *Tàk* is said **tàkă** ([sutras.md](sutras.md)).
- **r and l take ŭ before the last consonant,** as before any piece: *tàl* + ṭ = **tàlŭṭ**.
- **The pitch is always kept,** as on describers, extra persons and hollow roots. *tâk* is a pronoun, *tak* is a root.

## 2. The last consonant: whose side
| Last | The row | At | Neuter, the doer | English |
|---|---|---|---|---|
| **k** | I | my side | **tàk** | this |
| **c** | you | your side | **tàc** | that, by you |
| **t** | he, she, it | neither of us | **tàt** | that, over there |
| **ṭ** | who, which | a side not known yet | **tàṭ** | which |
| **p** | someone, any | any side | **tàp** | any one, whichever |

- **Nothing new to learn:** the rows are the persons.
- **Languages do this:** Japanese *kore, sore, are, dore* (by me, by you, over there, which) and Latin *hic, iste, ille* (by me, by you, over there)\*. Sanskrit *tat* is also "that"\*.

## 3. The first consonant: who
**A plain pronoun is at its own side, so its consonant comes twice.**

| Plain | | Pointing | |
|---|---|---|---|
| **kâk** | I | **tâk** | this one (m.), he here |
| **câc** | you | **ta̱t** | that one (f.), she over there |
| **tât** | he | **thâk** | these two |
| **ṭâṭ** | who | **dâk** | these many |
| **pâp** | someone | **ṭâk** | who, of those here |

- **Number and "the other" show on the first consonant,** as in every person: **dhâk**, the other one, here. The last consonant stays plain.
- *tât* is both "he" and "that one over there", as *ille* became "he" in the languages that came from Latin\*.

## 4. The vowel: the case
| Case | I | this (n.) |
|---|---|---|
| **a**, the doer | **kâk** I | **tàk** |
| **u**, done to | **kûk** me | **tùk** |
| **i**, for | **kîk** for me | **tìk** |
| **r̥**, with | **kr̥̂k** with me | **tr̥̀k** |
| **l̥**, in | **kl̥̂k** in me | **tl̥̀k** here |
| **ĕ**, from | **kĕ̂k** from me | **tĕ̀k** hence |
| **ŏ**, of | **kŏ̂k** of me, my | **tŏ̀k** of this, its |

**Flavour works as on a noun** ([nouns.md](nouns.md), sections 4 and 5). So here, hence and thus need no words of their own:

| | by me, k | by you, c | over there, t | which, ṭ | any, p |
|---|---|---|---|---|---|
| **l̥**, in | **tl̥̀k** here | **tl̥̀c** there by you | **tl̥̀t** there | **tl̥̀ṭ** where | **tl̥̀p** anywhere |
| **ĕ**, from | **tĕ̀k** hence | **tĕ̀c** from there by you | **tĕ̀t** thence | **tĕ̀ṭ** whence | **tĕ̀p** from anywhere |
| **r̥**, in *guna*: manner | **tr̥̄̀k** thus | **tr̥̄̀c** in your way | **tr̥̄̀t** in that way | **tr̥̄̀ṭ** how | **tr̥̄̀p** in any way |
| **ĕ**, in *vriddhi*: just like | **tàhĕk** just like this | **tàhĕc** just like that, by you | **tàhĕt** just like that | **tàhĕṭ** like what | **tàhĕp** like anything |

This grid is not to be learned. Each cell is its row and its column.

## 5. In a sentence
- **Beside a noun** it has the same person, case and pitch as the noun: **tâk guṅkŭtâ**, this heat.
- **Beside a verb** it is only needed to point or to stress. The verb already holds its persons: *kûntu̱ṅguk* is a whole sentence, I heat her.
- **ṭ links, and *qa-* asks,** as in a verb: **tl̥̀ṭ**, where, the place in which; **qantl̥̀ṭ**, where?

## 6. Tested
`python3 language/claude-proposals/tests/pronouns.py PART`: every person, every vowel form and all 20 last consonants, against 6,882 roots, nouns, describers, verbs, prefixes, suffixes, infixes and compounds.

| Pitch on pronouns | Words | With two readings |
|---|---|---|
| **always kept** (the rule) | 3,755,180 | **0** |
| left out | 3,858,140 | 10,440, such as *tak* |

## Still open
- **"I" and "you" have to show a gender.** A way to leave it unsaid is not chosen.
- The last consonant could shift too, such as g for "at our side". It has no meaning yet.

\* General knowledge; still needs a cited source.
