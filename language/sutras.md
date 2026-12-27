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

## Sutra 4. The infix (the founder is thinking it through again)
**The founder's rule so far: where an infix goes and what it changes.**

| Slot | In the root | It changes |
|---|---|---|
| 1 | C1 **(1)** V1 C2 | *annamaya* |
| 2 | C1 V1 **(2)** C2 | *pranamaya* |
| 3 | C1 V1 C2 **(3)** V2 C3 | *manomaya* |
| 4 | C1 V1 C2 V2 **(4)** C3 | *jnanamaya* |
| none | | *anandamaya* is restricted: no infix may change it |

- An infix may start with a consonant or a vowel: CVC or VCV, up to CVCVC or VCVCV.
- An infix may itself be a root. Roots can be joined by compounding, prefixing, suffixing and infixing, and each way adds its own flavour.

**The founder's first form** (27 December 2026): with a consonant, CC(VCh)V[remove]C; with a vowel, C(VCV)[sandhi]VC. Under test it gave words with two readings. The final form is open.
Proposals: two versions from Claude, in [claude-proposals/sutra-4.md](claude-proposals/sutra-4.md), and the echo from ChatGPT, in [chatgpt-proposals/sutra-4.md](chatgpt-proposals/sutra-4.md).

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
