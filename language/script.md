# The script

**One alphabet for Aim** (the founder, 28 December 2026: "this is now the unified aim alphabet"). It has its own font: [Aim-Regular.ttf](../font/Aim-Regular.ttf).

![The Aim alphabet](script.png)

## How to type it
**Install the font and type Aim in Roman letters.** The font turns them into the script: *kûṁtu̱ṁguk* becomes three letters, two dots, two pitch marks and a closed k. The text stays Roman underneath, so it can be searched, copied and read by a program. Change the font, and it is Roman again.

- **Type words as they are built,** with ṁ and ḥ: *kûṁtu̱ṁguk*, not *kûntu̱ṅguk*.
- **For γ, type the Latin letter ɣ** (U+0263). Most programs cut a word in two at a Greek letter, and the vowel then falls off.
- Full stops, commas and digits come from the reader's other font.

## How to write it
**From left to right. One rule: a letter alone holds a.** Everything else is a sign on the letter.

| Sign | Where | It says |
|---|---|---|
| **nothing** | | a |
| **one stroke with a turned end** | top right **ā**, top left **e**, both **o**; foot right **u**, foot left **r̥** | the vowel |
| **the same, turned up** | top right | **i** |
| **a second stroke** | beside the first | the longer vowel: **ī ū r̥̄ ai**, and **au** at the left |
| **a wave** | below | **l̥**, with a tail **l̥̄** |
| **two points, and one more shape at their left** | below | half a beat |
| **a short bar** | above | no vowel. At the end of a word it is said ă |
| **two strokes, one stroke** | above | the pitch: masculine, neuter |
| **a line** | below | the pitch: feminine |
| **a dot** | upper right | **ṁ**: a root is still to come |
| **two dots** | right | **ḥ**: a feeling |

**Half a beat is two points, with the shape of the vowel at their left:** a line for **ă**, one point for **ĭ**, three in a slope for **ŭ**, three in a triangle for **ĕ**, a line with a stem for **ŏ**.

**A dot under a letter makes its shadow:** t and ṯ, d and ḏ, s and z.

**A vowel with no consonant before it** has a letter of its own. For half a beat that is the letter a with the points.

**The eye sees what the ear works out.** The dot of ṁ means that a root is still to come. A full nasal letter with a bar means that an ending follows. And the eight consonants that are never in a root, ʔ q γ ġ ʕ h ħ v, have shapes of their own kind, so they stand out as grammar.

## Every letter with every sign

![Every letter with every sign](script-every-letter.png)

## Where the shapes come from
From northern Brahmi, Tamil Brahmi and Hebrew, drawn anew in one line width, so that they are one alphabet. The points of the half-beats are the Hebrew *hataf*, a *shva* beside a vowel point. ă, ĕ and ŏ have it in Hebrew. ĭ and ŭ are made in the same way, from the points of i and u.

**Claude's choices, still to be checked by the founder:**
1. ĕ and ŏ have the points too, so that all five half-beats follow one rule. Before, they had the dot of Tamil Brahmi.
2. The strokes have a turned end. In Brahmi they are plain, but on a letter that already has a stroke there, such as n, a plain one only made it longer: *no* looked like *ṇa*.
3. r is a wavy line, so that *ru* is not the same as the letter u.

## Tested
- [test.py](../font/test.py) types 124,115 words in the font, with joined and with loose accents, and reads the letters back: every Aim word on the readme, the core lexis, numbers, persons, and every letter with every vowel, pitch, ṁ and ḥ. None is wrong, and no two are written alike.
- All 1,039 shapes were compared with each other. **The closest pair is ĕ and ŏ,** which differ only in the small shape below.
- Not tested: writing by hand, very small print, and programs other than Chrome and HarfBuzz.

[build.py](../font/build.py) draws the font from lines and arcs. Nothing in it is copied from another font.
