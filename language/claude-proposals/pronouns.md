# Pronouns and pointing words

**Under discussion, 28 December 2026.** When it is decided it moves to the main pages.

## 1. What the founder decided
**person consonant + case vowel + last consonant = CVC.** It is a word of its own and never part of a verb.

| Piece | Says | From |
|---|---|---|
| **first consonant** | who it is, and how many | the persons ([verbs.md](../verbs.md), section 2) |
| **vowel** | the case | the noun ([nouns.md](../nouns.md)) |
| **pitch on that vowel** | the gender | the persons |
| **last consonant** | how far away, or which one | **open** |

## 2. Claude's proposal for the last consonant: the five persons again
**The last consonant says at whose side it is.** The rows are already known, so there is nothing new to learn.

| Last | The person's row | So it is at | *t-*, neuter, doer | English |
|---|---|---|---|---|
| **k** | I | my side | **tàk** | this |
| **c** | you | your side | **tàc** | that, by you |
| **t** | he, she, it | neither of us | **tàt** | that, over there |
| **ṭ** | who, which | a side not known yet | **tàṭ** | which |
| **p** | someone, any | any side | **tàp** | any one, whichever |

- **Languages do this:** Japanese *kore, sore, are, dore* (by me, by you, over there, which) and Latin *hic, iste, ille* (by me, by you, over there)\*. Sanskrit *tat* is also "that"\*.
- **A plain pronoun is at its own side,** so its consonant comes twice: **kâk** I, **câc** you, **tât** he, **ṭâṭ** who, **pâp** someone.
- **Two different consonants point:** **tâk** he here, this one; **ṭâk** who, of those here.
- **Number and "the other" work as before:** **thâk** these two, **dâk** these many, **dhâk** the other one, here. Only the first consonant shows them.
- **With a noun,** person, case and pitch are the same on both: **tâk guṅkŭtâ**, this heat.
- **Asking** is *qa-*, as in a verb: *tl̥̀ṭ* is "where" that links, **qantl̥̀ṭ** is "where?".

### The case gives here, hence and thus
| Case | by me, k | by you, c | over there, t | which, ṭ | any, p |
|---|---|---|---|---|---|
| **l̥**, in | **tl̥̀k** here | **tl̥̀c** there by you | **tl̥̀t** there | **tl̥̀ṭ** where | **tl̥̀p** anywhere |
| **ĕ**, from | **tĕ̀k** hence | **tĕ̀c** | **tĕ̀t** thence | **tĕ̀ṭ** whence | **tĕ̀p** from anywhere |
| **r̥**, in *guna*: in the manner of | **tr̥̄̀k** thus | **tr̥̄̀c** | **tr̥̄̀t** in that way | **tr̥̄̀ṭ** how | **tr̥̄̀p** in any way |
| **ĕ**, in *vriddhi*: just like | **tàhĕk** just like this | **tàhĕc** | **tàhĕt** just like that | **tàhĕṭ** like what | **tàhĕp** like anything |

This grid is not to be learned. Each cell is its row and its column.

## 3. Two other choices
| Choice | How | For | Against |
|---|---|---|---|
| **holders** | l near and firm (earth), w, r, y far and light (air) | distance follows the elements | "which" and "any" need something else, and the middle steps are hard to place |
| **the deep row** | γ the one we know, q which, ʕ none | never in a root, so pitch could be left out | it says what is known, not how far |

## 4. Test
`python3 language/claude-proposals/tests/pronouns.py PART`: every person, every vowel form and all 20 last consonants, against 6,882 roots, nouns, describers, verbs, prefixes, suffixes, infixes and compounds.

| Pitch on pronouns | Words | With two readings |
|---|---|---|
| **always kept** | 3,755,180 | **0** |
| may be left out | 3,858,140 | 10,440: *tak* is a pronoun or a root |

- **So the gender pitch is always needed on a pronoun,** as on describers, extra persons and hollow roots.
- **The cost:** "I" and "you" have to show a gender too. A way to leave it unsaid is open.

\* General knowledge; still needs a cited source.
