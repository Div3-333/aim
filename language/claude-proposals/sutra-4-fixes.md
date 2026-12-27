# Sutra 4: what is left to settle

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The rule is in [sutras.md](../sutras.md). ĭ at the open end of a vowel-first infix was accepted on 27 December 2026 and is now part of it. So was the rule that ĭ never stands in a root.

## One small limit
**A better way, since sutra 2 changed (28 December 2026):** if every suffix ends in a vowel, *tasnat* can only be the compound, and this limit is not needed. See [verb-vowels.md](verb-vowels.md).

| Limit | Why |
|---|---|
| **A compound takes ŭ before a root that starts with a nasal:** tasŭnat | *tasnat* could be tas + nat, or tas with the suffix *-at*. This has nothing to do with infixes |

With this, **a root may start with a nasal.** The idea of forbidding that is no longer needed.

## One thing to listen for
A y after ai or i, before a consonant, is hard to hear. So in slots 2 and 4 these sound the same or nearly so:

| Root | Word | Sounds like |
|---|---|---|
| gak, gaik | gaytapĭkŭ, gaiytapĭkŭ | both *gaitapĭkŭ* |
| gik, gīk | giytapĭkŭ, gīytapĭkŭ | both *gītapĭkŭ* |

In writing they are always different. In speech, roots that differ only by a and ai, or by i and ī, meet in these two slots.

**Gemini's answer** ([sutra-4-ear.md](../gemini-proposals/sutra-4-ear.md), part 1): use ʔ instead of y after a front vowel (i, ī, e, ai) and before a consonant. Then *gak* gives *gaytapĭkŭ* and *gaik* gives *gaiʔtapĭkŭ*. Tested in the test below: still 0 words with two readings of 2,896,920, and ay and ai no longer meet. **The founder: not now** (27 December 2026). Aim is for people trained in languages, who can hear ay and ai + y apart.

## How it was tested
`python3 language/claude-proposals/tests/sutra4.py`

| Vowel-first infixes | Words | With two readings | Hard to say |
|---|---|---|---|
| with ʔ only (form 11) | 2,849,784 | 47,136 | 0 |
| with ĭ at the open end (now the rule) | 2,896,440 | 480, none with an infix | 1,296 |
| **and with this limit** | 2,896,920 | **0** | 1,296 |
| for comparison: by Sanskrit sandhi (form 10) | 2,712,768 | 131,088 | 0 |

- **Sounds used:** t, s, y, and n at the start of roots and infixes; t, d, s, y at the end; a, i, u, ā, ai and o for the root's first vowel, and a, i, u for the others.
- **Words built:** roots, all four slots, all four infix shapes, **two infixes in one short root**, prefixes, suffixes, a prefix with a suffix, compounds of two roots, and short infixes that also carry a prefix or a suffix.
- **Hard to say** means two consonants at the start or end, or three in a row. A y or v after another consonant is allowed. What is left is a vowel-first infix in slot 2 or 4 of a root that ends in s or y and carries a suffix, such as *taʔataysna*.

**Several slots filled at once,** up to all four in a long root: `sutra4_slots.py` in the same folder, with a smaller set of sounds.

| Infixes | With ʔ only (form 11) | With ĭ at the open end (now the rule) |
|---|---|---|
| all start with a consonant | 0 of 198,056 | 0 of 198,056 |
| all start with a vowel | 8,768 of 254,440 | **0** of 265,256 |
| mixed | 15,680 of 1,251,880 | **0** of 1,269,608 |

- **Not tested:** an infix inside another infix, an infix inside a compound, all the sounds, and people's ears.
