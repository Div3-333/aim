# Sutra 4: small fixes

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The rule they fix is in [sutras.md](../sutras.md).

## What clashes as written

| Word | Could be | Or |
|---|---|---|
| gunnatak | *ata* in guk, slot 2 | the prefix *gu-* on natak |
| gunnatapak | *atapa* in guk, slot 2 | *ata* in gupak, slot 2 |
| gatapaʔak | *atapa* in gak, slot 1 | *apa* in gatak, slot 3 |
| gatapataḥk | *tapat* in gak, slot 2 | *pat* in gatak, slot 4 |
| tasnat (no infix) | tas + the suffix *-at* | the compound tas + nat |

## The fixes

| | Fix | Before | After |
|---|---|---|---|
| 1 | **Slots 2 and 4 always end in ḥ**, also when the infix starts with a vowel: CV(nnVCVḥ)C | gunnatak | gunnata**ḥ**k |
| 2 | **A long infix doubles its first inner consonant** | gatapaʔuk | ga**tt**apaʔuk |
| 3 | **ŭ comes before a root that starts with a nasal,** when a prefix or another root is joined in front of it | gunnatak (prefix), tasnat | gun**ŭ**natak, tas**ŭ**nat |
| 4 | **For the voice only:** a word that would end in two consonants takes ŭ | gutapuḥk | gutapuḥk**ŭ** |

With these, every sign has one job:

| Heard | It means |
|---|---|
| nn | an infix, and never a prefix |
| the infix ends in ḥ | it changed the **vowel** |
| the infix does not end in ḥ | it changed the **consonant** |

## A lighter choice: harden the front only
The founder's shape, C(VC[harden]CVC)VC, hardens only the first consonant. That gives *guttapuk* instead of *guttappuk*. It also reaches zero, with one more rule: ŭ also goes between two roots of a compound when the same consonant would meet itself, because *gut + tapuk* is *guttapuk* too. So it is a shorter word against one more rule.

## All forms with the fixes

| Root | Infix | Slot 1 | Slot 1, front only | Slot 2 |
|---|---|---|---|---|
| guk | tap | guttappuk | guttapuk | gutapuḥkŭ |
| guk | ata | gataʔuk | | gunnataḥkŭ |
| guk | tapal | guttappalluk | guttappaluk | gutappaluḥkŭ |
| guk | atapa | gattapaʔuk | | gunnattapaḥkŭ |

| Root | Infix | Slot 3 | Slot 3, front only | Slot 4 |
|---|---|---|---|---|
| gutak | kap | gutakkappak | gutakkapak | gutakapaḥkŭ |
| gutak | ata | gutataʔak | | gutannataḥkŭ |

## How it was tested
`python3 language/claude-proposals/tests/sutra4.py` tests this form and the two before it.

| Form | Words | With two readings | Hard to say |
|---|---|---|---|
| hardened, as written | 1,822,458 | 30,534 | 259,740 |
| hardened, with the fixes | 1,852,992 | **0** | 1,512 |
| hardened at the front only, with the fixes and the extra rule | 1,852,992 | **0** | 1,512 |

- **Sounds used:** t, s, v, and n at the start of roots and infixes; t, d, s at the end; six vowels for the root's first vowel and three for the others.
- **Words built:** roots, all four slots, all four infix shapes, every prefix of one consonant and one vowel, suffixes, a prefix with a suffix, compounds of two roots, and short infixes that also carry a prefix or a suffix.
- **Hard to say** means two consonants at the start or end, or three in a row. A y or v after another consonant is allowed. What is left is ḥ before a root that ends in s and carries a suffix, such as *tatataḥsna*.
- **Not tested:** two infixes in one word, an infix inside a compound, a hardened last consonant (the grammar shift) together with an infix, all 70 sounds, and people's ears.
