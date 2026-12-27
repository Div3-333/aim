# Sutra 4: what is left to settle

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The rule is in [sutras.md](../sutras.md).

## The main one: every infix gets ĭ at both ends
**Step 1 becomes the same for all infixes:** put ĭ in front and ĭ behind, whether the infix starts with a consonant or a vowel. Steps 2 to 4 stay as they are.

*ata* becomes ĭataĭ, and ĭ beside a vowel glides to y, so it is said *yatay*.

| Root | Slot | Put in | By sandhi | With ĭ at both ends |
|---|---|---|---|---|
| guk | 1 | g + yatay + uk | gatok | **gyatayuk** |
| guk | 2 | gu + yatay + k | gvatak | **guyataykŭ** |
| gutak | 3 | gut + yatay + ak | gutatāk | **gutyatayak** |
| gutak | 4 | guta + yatay + k | gutātak | **gutayataykŭ** |

The last ŭ is the founder's step 4, used for *ayk* as well as *ĭk*.

**Why both ends?** With y only where two vowels meet (*gatayuk*, *guyatak*), one end has no mark, and 250,500 words had two readings.

## Three small limits

| | Limit | Why |
|---|---|---|
| 1 | **ĭ never stands in a root,** like ʔ, ṁ and ḥ | then ĭ always means an infix |
| 2 | **An infix that starts with a vowel has no y inside** (*aya* is out) | *tayayataykŭ* could be *ayata* in tak, or *ata* in tayak |
| 3 | **A compound takes ŭ before a root that starts with a nasal:** tasŭnat | *tasnat* could be tas + nat, or tas with the suffix *-at*. This has nothing to do with infixes |

With these, **a root may start with a nasal.** The idea of forbidding that is no longer needed.

## One thing to listen for
A y after ai or i, before a consonant, is hard to hear. So in slots 2 and 4 these sound the same or nearly so:

| Root | Word | Sounds like |
|---|---|---|
| gak, gaik | gaytapĭkŭ, gaiytapĭkŭ | both *gaitapĭkŭ* |
| gik, gīk | giytapĭkŭ, gīytapĭkŭ | both *gītapĭkŭ* |

In writing they are always different. In speech, roots that differ only by a and ai, or by i and ī, meet in these two slots.

## How it was tested
`python3 language/claude-proposals/tests/sutra4.py`

| Vowel-first infixes | Words | With two readings | Hard to say |
|---|---|---|---|
| by Sanskrit sandhi | 2,712,768 | 131,088 | 0 |
| y only where two vowels meet | 2,532,372 | 250,500 | 0 |
| ĭ at both ends | 2,884,776 | 12,144 | 1,296 |
| **ĭ at both ends, with the three limits** | 2,267,496 | **0** | 864 |

- **Sounds used:** t, s, y, and n at the start of roots and infixes; t, d, s, y at the end; a, i, u, ā, ai and o for the root's first vowel, and a, i, u for the others.
- **Words built:** roots, all four slots, all four infix shapes, **two infixes in one short root**, prefixes, suffixes, a prefix with a suffix, compounds of two roots, and short infixes that also carry a prefix or a suffix.
- **Hard to say** means two consonants at the start or end, or three in a row. A y or v after another consonant is allowed. What is left is a vowel-first infix in slot 2 or 4 of a root that ends in s or y and carries a suffix, such as *tayataysna*.
- **Not tested:** an infix inside another infix, an infix inside a compound, all the sounds, and people's ears.
