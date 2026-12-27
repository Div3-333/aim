# Sutra 4: small fixes

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The rule they fix is in [sutras.md](../sutras.md). The same fixes also bring the founder's glottal stop form (`8393ac3`) to zero.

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
| 3 | **A compound takes ŭ when its second root starts with a nasal** | tasnat | tas**ŭ**nat |
| 4 | **For the voice only:** a word that would end in two consonants takes ŭ | gutapuḥk | gutapuḥk**ŭ** |

With fix 1 there is one thing to listen for: **if the infix ends in ḥ, it changed the vowel. If not, it changed the consonant.**
Fix 3 has nothing to do with infixes. The older tests missed it because they had no roots that start with n.

## All forms with the fixes

| Root | Infix | Slot 1 | Slot 2 |
|---|---|---|---|
| guk | tap | guntappuk | gutapuḥkŭ |
| guk | ata | gataʔuk | gunnataḥkŭ |
| guk | tapal | guntappalluk | gutappaluḥkŭ |
| guk | atapa | gattapaʔuk | gunnattapaḥkŭ |

| Root | Infix | Slot 3 | Slot 4 |
|---|---|---|---|
| gutak | kap | gutaṅkappak | gutakapaḥkŭ |
| gutak | ata | gutataʔak | gutannataḥkŭ |

## One thing to weigh: the nasal now does two jobs
In sutra 3, a nasal before a consonant tells the listener at once that a prefix has ended. In the nasal form of sutra 4 it can also open an infix, so the listener has to wait for the doubled consonant: *guntapuk* is a prefix, *guntappuk* is an infix. On paper it is always clear. By ear it rests on one sign, p or pp.

| | Nasal form | Glottal stop form |
|---|---|---|
| slot 1 | guntappuk | guḥtappuk, said *gustappuk* |
| slot 2, vowel first | gunnataḥk | guʔataḥk |
| easy to say | yes, very | a little less so |
| each mark has one job | no: the nasal has two | yes |

## How it was tested
`python3 language/claude-proposals/tests/sutra4.py`

| Form | Version | Words | With two readings | Hard to say |
|---|---|---|---|---|
| nasal | as written | 1,822,458 | 30,534 | 259,740 |
| nasal | with the fixes | 1,852,992 | **0** | 1,512 |
| glottal stop | as written | 1,814,844 | 38,148 | 259,740 |
| glottal stop | with the fixes | 1,852,992 | **0** | 1,512 |

- **Sounds used:** t, s, v, and n at the start of roots and infixes; t, d, s at the end; six vowels for the root's first vowel and three for the others.
- **Words built:** roots, all four slots, all four infix shapes, every prefix of one consonant and one vowel, suffixes, a prefix with a suffix, compounds of two roots, and short infixes that also carry a prefix or a suffix.
- **Hard to say** means two consonants at the start or end, or three in a row. A y or v after another consonant is allowed.
- **What is still hard to say:** ḥ before a root that ends in s and carries a suffix, such as *tatataḥsna*.
- **Not tested:** two infixes in one word, an infix inside a compound, all 70 sounds, and people's ears.
