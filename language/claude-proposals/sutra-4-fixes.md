# Sutra 4: two small fixes, and one for the voice

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The rule they fix is in [sutras.md](../sutras.md). The five fixes for the older sandhi form are in the git history as `a6281e6`; most are no longer needed.

## What clashes as written

| Word | Could be | Or |
|---|---|---|
| gaʔatapak | *atapa* in gak, slot 2 | *ata* in gapak, slot 2 |
| gatapaʔak | *atapa* in gak, slot 1 | *apa* in gatak, slot 3 |
| gatapataḥk | *tapat* in gak, slot 2 | *pat* in gatak, slot 4 |
| gataʔatak | *ata* in gatak, slot 1 | *ata* in gatak, slot 4 |

In each case one edge of the infix has no mark.

## The fixes

| | Fix | Before | After |
|---|---|---|---|
| 1 | **Slots 2 and 4 always end in ḥ**, also when the infix starts with a vowel: CV(ʔVCVḥ)C | guʔatak | guʔata**ḥ**k |
| 2 | **A long infix doubles its first inner consonant** | gatapaʔuk | ga**tt**apaʔuk |
| 3 | **For the voice only:** a word that would end in two consonants takes ŭ | gutapuḥk | gutapuḥk**ŭ** |

With fix 1 there is one thing to listen for: **if the infix ends in ḥ, it changed the vowel. If not, it changed the consonant.**

## What is no longer needed
- **A linking vowel in compounds.** *gutap + puk* = gutappuk no longer looks like an infix, because slot 1 now starts with ḥ.
- **The two banned combinations.** Sandhi no longer makes a false v or y.
- **A plain second vowel in roots.** That was needed only because *gatok* looked like a root.

## The clashes above, fixed

| Infix | Root and slot | Word |
|---|---|---|
| atapa | gak, 2 | gaʔattapaḥkŭ |
| ata | gapak, 2 | gaʔataḥpak |
| atapa | gak, 1 | gattapaʔak |
| apa | gatak, 3 | gatapaʔak |
| tapat | gak, 2 | gatappataḥkŭ |
| pat | gatak, 4 | gatapataḥkŭ |
| ata | gatak, 1 | gataʔatak |
| ata | gatak, 4 | gataʔataḥkŭ |

## All forms with the fixes

| Root | Infix | Slot 1 | Slot 2 |
|---|---|---|---|
| guk | tap | guḥtappuk | gutapuḥkŭ |
| guk | ata | gataʔuk | guʔataḥkŭ |
| guk | tapal | guḥtappalluk | gutappaluḥkŭ |
| guk | atapa | gattapaʔuk | guʔattapaḥkŭ |

| Root | Infix | Slot 3 | Slot 4 |
|---|---|---|---|
| gutak | sir | gutaḥsirrak | gutasiraḥkŭ |
| gutak | ata | gutataʔak | gutaʔataḥkŭ |

## How it was tested
`python3 language/claude-proposals/tests/sutra4.py`

| Sounds | Version | Words | With two readings | Hard to say |
|---|---|---|---|---|
| all vowels | as written | 1,985,721 | 37,179 | 244,053 |
| all vowels | with the fixes | 2,022,900 | **0** | 1,620 |
| with r | as written | 1,564,320 | 24,576 | 249,344 |
| with r | with the fixes | 1,588,896 | **0** | 2,304 |

- **Sounds used:** t, s, v (and r in the second set) inside words, and shifted endings. The first set has ten vowels for the root's first vowel, the second has six.
- **Words built:** roots, all four slots, all four infix shapes, prefixes, suffixes, compounds of two roots, and short infixes that also carry a prefix or a suffix.
- **Two readings** here also counts a lost vowel length.
- **Hard to say** means two consonants at the start or end, or three in a row. A y or v after another consonant is allowed.
- **What is still hard to say:** ḥ before a root that ends in s and carries a suffix, such as *tatataḥsna*.
- **Not tested:** two infixes in one word, an infix inside a compound, all 70 sounds, and people's ears.
