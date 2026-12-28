# A script: extended Devanagari, a trial

**Not chosen: Aim has [its own script](../script.md).** A trial by Claude, 28 December 2026. The founder: "use the extended devanagari script as a trial and show me".

![Every letter, the pitch marks, one verb taken apart, and words and sentences](script-devanagari.png)

## The signs
**The Sanskrit sounds keep their Sanskrit letters.** Only the added ones need a choice:

| Sounds | Signs | Why |
|---|---|---|
| **ṯ ṯh ḏ ḏh ṉ** | त़ थ़ द़ ध़ ऩ | the t row with a dot, as the gum row is the shadow of the t row |
| **ḻ ṟ ḷ** | ऴ ऱ ळ | already on the [alphabet](../alphabet.md) page |
| **ž ẓ z** | श़ ष़ ज़ | the hiss with a dot. z is ज़, already on the alphabet page |
| **q γ ġ** | क़ ग़ घ़ | the k row with a dot. Hindi writes q and gh of Arabic words as क़ and ग़\* |
| **ʔ, ʕ** | ॽ, अ़ | ॽ is Unicode's glottal stop. अ़ is used for Arabic ayin\* |
| **ħ, v** | ह़, व़ | h and w with a dot |
| **ĕ ŏ** | ऎ ऒ, on k: कॆ कॊ | already on the alphabet page |
| **ĭ ŭ** | ऍ ऑ, on k: कॅ कॉ | the half-moon, for half a beat |
| **ă** | ऽ | *avagraha*, which Sanskrit writes where an a was swallowed\* |

**Pitch has the Vedic marks,** as its names are Vedic already: two strokes above for *dirgha svarita* (masculine), a line below for *anudatta* (feminine), one stroke above for *svarita* (neuter), and nothing for *udatta*.

## How it is written
- **A consonant alone holds a,** as in every Indian script: क is *ka*. A consonant with no vowel has the stroke below: गुक् is *guk*. At the end of a word that stroke is also the closing ă, so it needs no sign.
- **ṁ and ḥ are written as themselves,** ं and ः, and the reader gives them the shape of the next sound. The nasal of a root is written in full: गुङ्कॉत॑. **So the eye sees what the ear has to work out:** a dot means that a root is still to come, and a full nasal that an ending follows.

## Tested
[devanagari.py](tests/devanagari.py) writes Aim in this script and reads it back: 113,832 words, among them every Aim word on the readme, and none came back wrong. No two words are written alike.

## Weak points
1. **A low pitch under u is crowded:** both marks sit below the letter, as in *tu̱*.
2. **ĭ and ĕ look close:** कॅ and कॆ. So do ŭ and ŏ: कॉ and कॊ.
3. **The two strokes of the masculine pitch are one sign in Unicode, U+1CDA,** and the Devanagari fonts of a Mac do not have it. The picture draws it as two single strokes, in the font ITF Devanagari.
4. Nobody has read or written it by hand yet.

\* General knowledge; still needs a cited source.
