# The sutras

Places in a root are named **C1 V1 C2 V2 C3**.

## The three marks (decided 27 December 2026)
*The glottal stop ʔ, anusvara ṁ and visarga ḥ are forbidden in a root.*

So wherever one is heard, something has been joined:

| Heard | It marks |
|---|---|
| ṁ, in the shape of the next sound | a prefix (sutra 3) |
| ĭ, or the y it becomes | the edge of an infix (sutra 4) |

ḥ and ʔ marked infixes in earlier forms of sutra 4. In the current form they have no work there.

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

## Sutra 4. The infix (the founder's trace form, 27 December 2026)
*First give the infix a vowel at each end. Then put it in right after the layer it changes.*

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
**ĭ** is the kutriyalikaram, an i of half a beat. **ŭ** is the kutriyalugaram, a u of half a beat.

| Step | Do this | *tap* |
|---|---|---|
| 1 | **Give the infix a vowel at each end.** CVC becomes ĭCVCĭ. VCV already has them | ĭtapĭ |
| 2 | **Put it in its slot:** C(ĭCVCĭ)VC or CV(ĭCVCĭ)C | g + ĭtapĭ + uk, gu + ĭtapĭ + k |
| 3 | **Where ĭ meets a vowel,** it lengthens to i and then glides to y: ĭ + V = yV, V + ĭ = Vy | gĭtapyuk, guytapĭk |
| 4 | **If the word ends in ĭ and a consonant,** that syllable is heavy, so add ŭ | guytapĭkŭ |

**In a long root** the same steps hold for slots 3 and 4.

### Step by step

| Root | Slot | Infix | Put in | Word |
|---|---|---|---|---|
| guk | 1, body | tap | g + ĭtapĭ + uk | **gĭtapyuk** |
| guk | 2, breath | tap | gu + ĭtapĭ + k | **guytapĭkŭ** |
| gutak | 3, mind | kap | gut + ĭkapĭ + ak | **gutĭkapyak** |
| gutak | 4, wisdom | kap | guta + ĭkapĭ + k | **gutaykapĭkŭ** |
| guk | 1, body | tapal | g + ĭtapalĭ + uk | **gĭtapalyuk** |
| guk | 2, breath | tapal | gu + ĭtapalĭ + k | **guytapalĭkŭ** |

**What the listener hears:** ĭ and y stand at the two ends of the infix like a pair of brackets.

| First | Last | It changed |
|---|---|---|
| ĭ | y | the **consonant** before it (slot 1 or 3) |
| y | ĭ | the **vowel** before it (slot 2 or 4) |

### Infixes that start with a vowel
The founder's steps do not say what happens where *ata* meets the vowel of the root. Read with default Sanskrit sandhi, *ata* in guk gives *gatok* (slot 1) and *gvatak* (slot 2). This is the one open point: *gatok* could be a root. A proposal is in [claude-proposals/sutra-4-fixes.md](claude-proposals/sutra-4-fixes.md).

### Does it work?
**Yes for infixes that start with a consonant, short or long, in short and long roots.** Nothing has to be doubled, and no nasal, ḥ or ʔ is needed.
With *ata* read by sandhi, 131,088 of 2,712,768 test words had two readings, because sandhi melts the vowels together. With the proposal, none did.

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
