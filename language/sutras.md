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
- **It agrees with the shifts:** the nasal already means "becomes a thing". So a suffix is always added to the thing form. Doing, being done to and making another do are shown by the shifts, on a word without a suffix.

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

## Proposed additions
1. **Roots that end in a holder or a hiss** (r, l, s and so on). They have no nasal of their own row. If each took the nearest nasal, *kar, kal, kas* and *kat* would all become *kan-*. Proposal: they keep their sound and add n after it: *karn-a, kaln-a, kasn-a*. The nasal comes second, so it is not taken for a prefix.
2. **Infixes.** A nasal infix, such as Javanese *-um-*, breaks sutra 2: *k-um-at* is also *kup + at*. Proposal: an infix is a holder placed right after C1, as in *g-r-uk*. A root never starts with two consonants, so it is clear.

## How it was tested
`python3 language/tests/word_edges.py` builds every root, prefixed word and suffixed word from a small set of sounds, and counts the words with two readings.

| Rules | Words | With two readings |
|---|---|---|
| no sutra 2 | 259,974 | 60,060 |
| sutras 2 and 3 | 193,050 | 42,900, all from roots ending in r, l or s |
| sutras 2 and 3, with addition 1 | 321,750 | **0** |
| and a nasal infix | 321,926 | 22 |
| and addition 2 instead | 322,146 | **0** |

The test uses 11 consonants, 3 vowels, 12 prefixes and 4 suffixes, with roots in their plain form. It shows that the rules are clear on paper. It does not show what people can hear.
