# The sutras

Places in a root are named **C1 V1 C2 V2 C3**.

## The three marks (decided 27 December 2026)
*The glottal stop ʔ, anusvara ṁ and visarga ḥ are forbidden in a root.*

So wherever one is heard, something has been joined:

| Heard | It marks |
|---|---|
| ṁ, in the shape of the next sound | a prefix (sutra 3) |
| ḥ | an infix in slot 2 or 4 (sutra 4) |
| ʔ | an infix in slot 1 or 3 that starts with a vowel (sutra 4) |

## Sutra 1. The first words
See [README.md](README.md): a + i + ṁ, all at once, is **aiṁ**; a + u + ṁ is **auṁ**.

## Sutra 2. The suffix (decided 27 December 2026)
*In a root, a nasal never stands alone in the middle (C2 of C1V1C2V2C3). Before a suffix, the last consonant of the root becomes a nasal.*

| Root | Last consonant becomes | With a suffix, here -at |
|---|---|---|
| guk | guṅ | guṅ-at |
| gut | gun | gun-at |
| gup | gum | gum-at |

- **What the listener knows:** one nasal between two vowels means *this word has a suffix, and the root ends here*.

## Sutra 3. The prefix (decided 27 December 2026)
*A prefix joins its root through ṁ: prefix + ṁ + C1 + the rest of the root.*

| Prefix | Root | Word |
|---|---|---|
| sa | guk | saṅ-guk |
| sa | tap | san-tap |
| sa | rak | saṁ-rak |

- **What the listener knows:** a nasal followed by a consonant means *the root starts at that consonant*.
- **It agrees with the alphabet:** ṁ is joining, and it takes the shape of the row that follows, as in the grid.

## The two signals together

| Heard in the middle | It means |
|---|---|
| a nasal, then a consonant | a prefix ends here |
| a nasal, then a vowel | a suffix starts here |
| no nasal | a bare root |

Both at once: *sa + guk + at* = **saṅguṅat**.

## Roots that end in a holder or a hiss (decided 27 December 2026)
*They keep their sound and add n before a suffix. The n follows Sanskrit sandhi, such as RUKI.*

| Root ends in | Becomes | With -a |
|---|---|---|
| l | ln | kaln-a |
| s | sn | kasn-a |
| r | rṇ | karṇ-a |
| ṣ | ṣṇ | kaṣṇ-a |

## Sutra 4. The infix (the founder's hardened form, 27 December 2026)
*An infix goes in right after the layer it changes, and a mark at its edge shows which layer that is.*

### Where it goes

| Slot | In the root | It changes |
|---|---|---|
| 1 | C1 **(1)** V1 C2 | *annamaya* |
| 2 | C1 V1 **(2)** C2 | *pranamaya* |
| 3 | C1 V1 C2 **(3)** V2 C3 | *manomaya* |
| 4 | C1 V1 C2 V2 **(4)** C3 | *jnanamaya* |
| none | | *anandamaya* is restricted: no infix may change it |

### What it may be
- It may start with a consonant or a vowel: CVC or VCV, up to CVCVC or VCVCV.
- It may itself be a root. Roots can be joined by compounding, prefixing, suffixing and infixing, and each way adds its own flavour.

### How it is built
ḥ is visarga, ʔ is the glottal stop, and **hardening** is doubling a consonant.

| The infix starts with | Slot | Shape | What to do |
|---|---|---|---|
| a consonant | 1 | C(V**CC**VC**C**)VC | put the root's vowel before the infix, harden the infix's first consonant, and double its last |
| a consonant | 2 | CV(CVCV**ḥ**)C | put the root's vowel and ḥ after the infix |
| a vowel | 1 | C(VCV**ʔ**)VC | put ʔ after the infix |
| a vowel | 2 | CV(**nn**VCV)C | put a double nasal, nn, before the infix |

**In a long root** the same rules hold: slot 3 works like slot 1, and slot 4 like slot 2, with the vowel of their own pair (V2).

The founder's shape for the first line is C(VC[harden]CVC)VC, and his words add the doubling at the end, so both are kept here.

### Step by step

| Root | Slot | Infix | Steps | Word |
|---|---|---|---|---|
| guk | 1, body | tap | g + **u** + **tt**a**pp** + uk | **guttappuk** |
| guk | 2, breath | tap | gu + tap + **uḥ** + k | **gutapuḥk**, said *gutapuxk* |
| gutak | 3, mind | kap | gut + **a** + **kk**a**pp** + ak | **gutakkappak** |
| gutak | 4, wisdom | kap | guta + kap + **aḥ** + k | **gutakapaḥk**, said *gutakapaxk* |
| guk | 1, body | ata | g + ata + **ʔ** + uk | **gataʔuk** |
| guk | 2, breath | ata | gu + **nn** + ata + k | **gunnatak** |
| gutak | 3, mind | ata | gut + ata + **ʔ** + ak | **gutataʔak** |
| gutak | 4, wisdom | ata | guta + **nn** + ata + k | **gutannatak** |

### Sandhi
The rule mentions Sanskrit sandhi where two vowels meet. With ʔ or nn between them they never meet, so the length and grade of every vowel are kept.

### How it sits with sutras 2 and 3

| Heard in the middle | It means |
|---|---|
| a nasal, then a different consonant | a prefix |
| one nasal, then a vowel | a suffix |
| a hardened consonant | an infix |

The one overlap in short words is nn: **gunnatak** is *ata* in guk, or *gu-* on the root *natak*.

### Does it work?
**Yes for consonant-first infixes in short roots.** Of 1,822,458 test words, 30,534 had two readings: the overlap above, and words with a long infix or a long root. Small fixes bring this to zero: see [claude-proposals/sutra-4-fixes.md](claude-proposals/sutra-4-fixes.md). They are not decided.

**Every earlier form,** with the reason it was replaced, is in [history.md](history.md).

## How sutras 2 and 3 were tested
`python3 language/tests/word_edges.py` builds every root, prefixed word and suffixed word from a small set of sounds, and counts the words with two readings.

| Rules | Words | With two readings |
|---|---|---|
| no sutra 2 | 259,974 | 60,060 |
| sutras 2 and 3 | 193,050 | 42,900, all from roots ending in r, l or s |
| sutras 2 and 3, with n added after r, l and s | 321,750 | **0** |
| and a nasal infix, such as Javanese *-um-* | 321,926 | 22 |

The test uses 11 consonants, 3 vowels, 12 prefixes and 4 suffixes, with roots in their plain form.

It shows that the rules are clear on paper. It does not show what people can hear.
