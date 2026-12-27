# Sutra 4: a form that can be said

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** When one is accepted it moves to the main page and leaves this one.

The slots and the layers are accepted: see [sutras.md](../sutras.md).

*An infix goes in right after the layer it changes. Its last consonant is doubled.*

### Where it goes

| Slot | In the root | It changes |
|---|---|---|
| 1 | C1 **(1)** V1 C2 | body (*annamaya*): what the thing is |
| 2 | C1 V1 **(2)** C2 | breath (*pranamaya*): how it moves in time |
| 3 | C1 V1 C2 **(3)** V2 C3 | mind (*manomaya*): how the mind takes it |
| 4 | C1 V1 C2 V2 **(4)** C3 | wisdom (*jnanamaya*): how it is known |
| none | after C3 | bliss (*anandamaya*) is **closed to infixes** |

A CVC root has slots 1 and 2 only. After its C2 comes a suffix, not an infix.

### What it may be
- **CVC**, in any slot. Any CVC root can be an infix.
- **CVCVC**, in slots 1 and 3 only.
- **VCV**, in slots 1, 2 and 3 only.

### How it is built

| Case | Steps | Example |
|---|---|---|
| consonant first, slots 1 and 3 | C + **ŭ** + infix, last consonant **doubled** + the rest | g(tap)uk: g + ŭ + tapp + uk = **gŭtappuk** |
| consonant first, slots 2 and 4 | CV + infix, last consonant **doubled** + **echo** of that vowel + the rest | gu(tap)k: gu + tapp + u + k = **gutappuk** |
| vowel first, slots 1 and 3 | C + infix + **ʔ** + the rest | g(ata)uk: g + ata + ʔ + uk = **gataʔuk** |
| vowel first, slot 2 | CV + **ʔ** + infix + the rest | gu(ata)k: gu + ʔ + ata + k = **guʔatak** |

With a long root, *gutak*, and *sir*: slot 3 gives **gutŭsirrak**, and slot 4 gives **gutasirrak**.

- **The doubled consonant closes the infix.** No root has a doubled consonant inside it.
- **ŭ opens it** after a consonant. It is the half-beat Tamil vowel, and again it carries no meaning of its own. It is what makes the cluster sayable.
- **The echo** is the short partner of the vowel before it: a for ā; i for ī, e and ai; u for ū, o and au.
- **ʔ keeps two vowels apart**, so neither is lost. This is the one common use of ʔ inside a word.
- **The root loses nothing:** its vowel, and so its time, always stays.

### Why it changed twice

| Version | Example | Problem |
|---|---|---|
| 1. cluster, ḥ, root vowel removed | gtapḥk | the root's vowel and time are lost; many words fall together |
| 2. cluster, ḥ, root vowel kept | gtapuxk | clear on paper, but very hard to say |
| 3. **now:** ŭ and a doubled consonant | gŭtappuk | |

The doubling keeps the spirit of the visarga. When Sanskrit passed into the Prakrits, ḥ before a consonant often became a doubled one: *duḥkha*, pain, became *dukkha*\*.

## How it was tested
`python3 language/claude-proposals/tests/infixes.py` builds infixed words together with prefixes, suffixes, compounds, and infixes that also carry a prefix or a suffix. It counts the words with two readings, and the words that are hard to say: two consonants at the start or the end, or three in a row.

| Version | Words | With two readings | Hard to say |
|---|---|---|---|
| 2, clusters and ḥ | 916,896 | 640 | 619,520 |
| 3, as written above | 1,017,632 | **0** | **0** |

It uses 4 inner consonants, 5 last consonants and 4 root vowels, and one infix per word. Two infixes in one word are not tested, and neither is hardening together with an infix.

**What the tests cannot show:** whether people hear the difference. The pair to try first is *gŭtappuk* (slot 1) and *gutappuk* (slot 2), which differ only in ŭ and u.
