# Sutra 4: five small fixes

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The rule they fix is in [sutras.md](../sutras.md).

## What clashes as written

| Cause | Example | It could be |
|---|---|---|
| a long infix | gatapattak | *tapat* in gak, slot 1, or *pat* in gatak, slot 3 |
| vowel first, slot 2 | getak | *ita* in gak, or simply the root *getak*, if a root may have e |
| vowel first, slots 1 and 4 | gatātak | *ata* in gatak, slot 1, or *ata* in gatak, slot 4 |
| a compound | gatvak | *atu* in gak, slot 1, or gat + vak |

## The fixes

| | Fix | Before | After |
|---|---|---|---|
| 1 | **A long infix doubles its first inner consonant too** | gutapalluk | gu**tapp**alluk |
| | | gatapok | g**att**apok |
| 2 | **Slot 2 and slot 4 always close with ḥ**, also when the infix starts with a vowel | gvatak | gvata**ḥ**k |
| 3 | **A compound is always joined by ŭ** | tapguk | tap**ŭ**guk |
| 4 | **Two combinations are not allowed.** An infix that starts with a vowel does not go into slot 2 after e, o, ai or au; and v or y made by sandhi may not follow another v or y | go + ata + k = gavataḥk, which is also *vat* in gak | use an infix that starts with a consonant |
| 5 | **For the voice only:** a word that would end in ḥ and a consonant takes ŭ | gutapuḥk | gutapuḥk**ŭ** |

With fix 2 the rule becomes simple to hear:

| Heard | It means |
|---|---|
| the infix ends in **ḥ** | it changes the **vowel** before it |
| the infix ends in a **doubled** consonant, or runs into the root's vowel | it changes the **consonant** before it |

Fix 3 replaces the linking o suggested in [joining.md](joining.md).

## All forms with the fixes

| Root | Infix | Slot 1 | Slot 2 |
|---|---|---|---|
| guk | tap | gutappuk | gutapuḥkŭ |
| guk | ata | gatok | gvataḥkŭ |
| guk | tapal | gutappalluk | gutappaluḥkŭ |
| guk | atapa | gattapok | gvattapaḥkŭ |

| Root | Infix | Slot 3 | Slot 4 |
|---|---|---|---|
| gutak | sir | gutasirrak | gutasiraḥkŭ |
| gutak | ata | gutatāk | gutātaḥkŭ |

## How it was tested
`python3 language/claude-proposals/tests/sutra4.py`

| Version | Words | With two readings | Hard to say |
|---|---|---|---|
| as written | 1,833,009 | 53,109 | 244,053 |
| with the five fixes | 1,689,180 | **0** | 1,026 |

- **Sounds used:** t, s, v inside words; t, d, s at the end; the vowels a, i, u, with ā, ī, ū, e, o, ai and au for the root's first vowel.
- **Words built:** roots, all four slots, all four infix shapes, prefixes, suffixes, compounds, and short infixes that also carry a prefix or a suffix.
- **Hard to say** means two consonants at the start or end, or three in a row. A y or v after another consonant is allowed, as in *tvam* and *tattva*.
- **The last 1,026** all have ḥ before a root that ends in s and carries a suffix, such as *tatataḥsna*.
- **y was not tested** separately. It should behave as v does.
- **Not tested:** two infixes in one word, r̥ and l̥, all 70 sounds, and people's ears.

## Two things sandhi hides
1. **Length and grade.** g + ata + uk and g + ata + ūk both give *gatok*. When the infix starts with a vowel, a listener cannot always tell u from ū. Consonant-first infixes keep it.
2. **V2 has to stay simple.** *gatok* is clear only because no root has o as its second vowel. If roots may have e, o, ai, au or a long vowel there, vowel-first infixes in slot 1 will sound like roots.

## RUKI
In *gutapuḥ + t*, full Sanskrit sandhi can turn the s from ḥ into ṣ after u. The test keeps it as s, so that t does not turn into ṭ.
