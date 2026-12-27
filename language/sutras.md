# The sutras

Places in a root are named **C1 V1 C2 V2 C3**.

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

## Sutra 4. The infix (the founder's second form, 27 December 2026)
*An infix goes in right after the layer it changes. It borrows the root's own vowel: before it for the consonant, after it for the vowel.*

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

| The infix starts with | Slot | Shape | What to do |
|---|---|---|---|
| a consonant | 1 | C(VCVCC)VC | put the root's vowel before the infix, and double the infix's last consonant |
| a consonant | 2 | CV(CVCVḥ)C | put the root's vowel after the infix, then add visarga |
| a vowel | 1 | C(VCV)VC | put it in; the two vowels that meet join by Sanskrit sandhi |
| a vowel | 2 | CV(VCV)C | the same |

**In a long root** the same rules hold. Slot 3 works like slot 1, and slot 4 like slot 2, with the vowel of their own pair (V2).

### Step by step, exactly as the rule is written

| Root | Slot | Infix | Steps | Word |
|---|---|---|---|---|
| guk | 1, body | tap | g + **u** + tap**p** + uk | **gutappuk** |
| guk | 2, breath | tap | gu + tap + **uḥ** + k | **gutapuḥk** |
| gutak | 3, mind | sir | gut + **a** + sir**r** + ak | **gutasirrak** |
| gutak | 4, wisdom | sir | guta + sir + **aḥ** + k | **gutasiraḥk** |
| guk | 1, body | ata | g + at**a + u**k | **gatok** |
| guk | 2, breath | ata | g**u + a**ta + k | **gvatak** |
| gutak | 3, mind | ata | gut + at**a + a**k | **gutatāk** |
| gutak | 4, wisdom | ata | gut**a + a**ta + k | **gutātak** |

ḥ sounds as the grid says: before k it is x, so *gutapuḥk* is said *gutapuxk*.

### Does it work?
**Yes for its heart:** a short infix that starts with a consonant (CVC) gave no word with two readings, in any slot.
**Not yet for the rest.** Of 1,833,009 test words, 53,109 had two readings. They come from long infixes, infixes that start with a vowel, and compounds. Five small fixes bring this to zero: see [claude-proposals/sutra-4-fixes.md](claude-proposals/sutra-4-fixes.md). They are not decided.

Earlier ideas: [Claude's two versions](claude-proposals/sutra-4.md) and [ChatGPT's echo](chatgpt-proposals/sutra-4.md), which led to this form. The founder's first form is in the git history.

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
