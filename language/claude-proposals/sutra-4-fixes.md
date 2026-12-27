# Sutra 4: what is left to settle

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The rule is in [sutras.md](../sutras.md).

## The one change: a vowel-first infix also gets ĭ, at its open end
A consonant-first infix has a mark at both ends. A vowel-first one has ʔ at one end and nothing at the other. Put ĭ there too. Beside a vowel it glides to y, by the founder's own step 3.

| Root | Slot | As written | With ĭ at the open end |
|---|---|---|---|
| guk | 1 | gataʔuk | **gyataʔuk** |
| guk | 2 | guʔatak | **guʔataykŭ** |
| gutak | 3 | gutataʔak | **gutyataʔak** |
| gutak | 4 | gutaʔatak | **gutaʔataykŭ** |

The last ŭ is the founder's step 4, used for *ayk* as well as *ĭk*.

**What it settles**

| Word as written | Could be | Or |
|---|---|---|
| gataʔatak | *ata* in gatak, slot 1: gyataʔatak | *ata* in gatak, slot 4: gataʔataykŭ |
| gatapaʔak | *atapa* in gak, slot 1: gyatapaʔak | *apa* in gatak, slot 3: gatyapaʔak |
| guʔatapak | *atapa* in guk, slot 2: guʔatapaykŭ | *ata* in gupak, slot 2: guʔataypak |

**The whole rule is then one line:** *an infix has ĭ at each end, but ʔ where two vowels would meet.*

## Two small limits

| | Limit | Why |
|---|---|---|
| 1 | **ĭ never stands in a root,** like ʔ, ṁ and ḥ | then ĭ always means an infix |
| 2 | **A compound takes ŭ before a root that starts with a nasal:** tasŭnat | *tasnat* could be tas + nat, or tas with the suffix *-at*. This has nothing to do with infixes |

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
| **as written, with ʔ** | 2,849,784 | 47,136 | 0 |
| **with ĭ at the open end, and the two limits** | 2,896,920 | **0** | 1,296 |
| for comparison: by Sanskrit sandhi (form 10) | 2,712,768 | 131,088 | 0 |

- **Sounds used:** t, s, y, and n at the start of roots and infixes; t, d, s, y at the end; a, i, u, ā, ai and o for the root's first vowel, and a, i, u for the others.
- **Words built:** roots, all four slots, all four infix shapes, **two infixes in one short root**, prefixes, suffixes, a prefix with a suffix, compounds of two roots, and short infixes that also carry a prefix or a suffix.
- **Hard to say** means two consonants at the start or end, or three in a row. A y or v after another consonant is allowed. What is left is a vowel-first infix in slot 2 or 4 of a root that ends in s or y and carries a suffix, such as *taʔataysna*.

**Several slots filled at once,** up to all four in a long root: `sutra4_slots.py` in the same folder, with a smaller set of sounds.

| Infixes | As written | With ĭ at the open end |
|---|---|---|
| all start with a consonant | 0 of 198,056 | 0 of 198,056 |
| all start with a vowel | 8,768 of 254,440 | **0** of 265,256 |
| mixed | 15,680 of 1,251,880 | **0** of 1,269,608 |

- **Not tested:** an infix inside another infix, an infix inside a compound, all the sounds, and people's ears.
