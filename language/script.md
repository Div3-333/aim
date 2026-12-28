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
| **a stroke to the right** | at the top | **ā** |
| **the same, turned up** | at the top | **i**, and turned up twice **ī** |
| **a stroke to the left** | at the top | **e**, and two strokes **ai** |
| **left and right together** | at the top | **o**, and two at the left **au** |
| **a stroke to the right, or down** | at the foot | **u**, and two strokes **ū** |
| **a stroke to the left** | at the foot | **r̥**, and two strokes **r̥̄** |
| **a wave** | below | **l̥**, with a tail **l̥̄** |
| **the stroke of the vowel, ending in a point** | where the vowel has it | half a beat: **ĭ ŭ ĕ ŏ** |
| **two points** | below | **ă**, as a has no stroke |
| **a short bar** | above | no vowel. At the end of a word it is said ă |
| **two strokes, one stroke** | above | the pitch: masculine, neuter |
| **a line** | below | the pitch: feminine |
| **a dot** | upper right | **ṁ**: a root is still to come |
| **two dots** | right | **ḥ**: a feeling |

**Where a stroke joins follows the shape of the letter,** as in Brahmi:
- **u goes right from a straight leg** (k, g, t), **and down from a round or flat foot** (p, m, l, n).
- **e and ā join in the middle** where the top is taken or open (ṅ, ṭ, ṇ), and ā at the side of a round letter (th, dh).
- **r̥ joins the stem** where the foot is flat (n, ṇ, ṉ, v).

**So half a beat is one sign, and nothing new to learn:** the stroke is the one of the full vowel, and it stops at a point.

**A shadow is its partner in a mirror,** as its meaning is what the partner leaves out:

| Mirror | Letters |
|---|---|
| **left to right** | d and ḏ, dh and ḏh, ṣ and ẓ, s and z, γ and ġ |
| **upside down,** where left and right are the same | t and ṯ, ś and ž |
| **none:** a circle is its own mirror | th has a point inside, ṯh a line |

γ says that the speaker knows, and ġ that the speaker doubts. The other partners, ḻ ṟ ḷ and ṉ, have letters of their own. No letter has a dot under it.

**A vowel with no consonant before it** has a letter of its own. For half a beat that is the letter a with the sign.

**The eye sees what the ear works out.** The dot of ṁ means that a root is still to come. A full nasal letter with a bar means that an ending follows. And the eight consonants that are never in a root, ʔ q γ ġ ʕ h ħ v, have shapes of their own kind, so they stand out as grammar.

## Every letter with every sign

![Every letter with every sign](script-every-letter.png)

## Where the shapes come from
From northern Brahmi, Tamil Brahmi and Hebrew, drawn anew in one line width, so that they are one alphabet.

**Claude's choices, still to be checked by the founder:**
1. The half-beats have one sign that ends in a point. The founder left the choice open between two marks and one: "which ever is more usable". One mark is clearer in small print. The founder also named old Malayalam for ṯ. The mirror was taken for the whole row instead, as it is one rule and not one more shape to learn.
2. On n, the right stroke of ā, o and au is a little lower than in Brahmi. There, *no* looks like *ṇa*, and *nā* like *ṅr̥*.
3. r is a wavy line, so that *ru* is not the same as the letter u.

## Tested
- [test.py](../font/test.py) types 124,115 words in the font, with joined and with loose accents, and reads the letters back: every Aim word on the readme, the core lexis, numbers, persons, and every letter with every vowel, pitch, ṁ and ḥ. None is wrong, and no two are written alike.
- All 1,039 shapes were compared with each other. **Three pairs are still a little close:** *ṇā* and *no*, *ṇa* and *ne*, *ḍu* and *ḷu*.
- Every vowel sign on every Brahmi letter was laid beside the Brahmi letters that come with macOS, and corrected to match them.
- Not tested: writing by hand, very small print, and programs other than Chrome and HarfBuzz.

[build.py](../font/build.py) draws the font from lines and arcs. Nothing in it is copied from another font.
