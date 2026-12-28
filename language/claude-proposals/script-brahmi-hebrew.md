# A script: Brahmi and Hebrew, a trial

**Not accepted. A trial by Claude, 28 December 2026.** The founder: "can we try brahmi (both northern and tamil) + aramaic combined ?", then "actually swap the aramaic with hebrew", then "can we make hebrew letters recieve brahmi diacritics".

![Every letter, the pitch marks, one verb taken apart, and words and sentences](script-brahmi-hebrew.png)

## The idea
**Brahmi is the root, and Hebrew is the grammar.** Aim keeps thirteen sounds out of every root ([alphabet](../alphabet.md)). Eleven of them are written in Hebrew. The other two, ṁ and ḥ, keep their Brahmi dots. So a Hebrew letter always means grammar, and can never be a part of a root.

Persons are the exception to a clean split: they are grammar too, but use the same sounds as roots, so they are in Brahmi.

## The signs

| Sounds | Signs from | Why |
|---|---|---|
| **the Sanskrit sounds,** without h | northern Brahmi | its own letters |
| **ḷ** | northern Brahmi | its own letter |
| **ḻ ṟ ṉ** | Tamil Brahmi | its own letters for these sounds |
| **ĕ ŏ** | Tamil Brahmi | e and o with a dot, which makes them short |
| **ṯ ṯh ḏ ḏh, ž ẓ z** | Brahmi with a dot below | the shadow of the plain letter |
| **ʔ, ʕ, q** | alef, ayin, qof | their old sounds\* |
| **h, ħ** | he, het | their old sounds\* |
| **γ, v** | gimel, bet | without a dot inside, the old reading was γ and v\* |
| **ġ** | ayin with a geresh | how Hebrew writes Arabic ghayn\* |
| **ă** | alef with *hataf patah* | the Hebrew point for a very short a\* |
| **ĭ, ŭ** | yod, vav with *shva* | the letters that stand for i and u, with the point for a hurried vowel\* |

**Pitch** is marked with the Vedic strokes: two above for masculine, one above for neuter, a line below for feminine.

## How it is written
- **From left to right,** the Hebrew letters too.
- **A Brahmi consonant alone holds a.** A bar above takes the vowel away. A half-beat after it takes the place of the a.
- **A Hebrew consonant works in the same way.** Alone it holds a, and it takes the Brahmi vowel signs, the bar, ṁ, ḥ and the pitch marks. So *ʕaṁ-* (not) and *qaṁ-* (question) are one letter with a dot each. In a first version (commit `2e05fc5`) it held no vowel, and a full Brahmi vowel followed. That made two rules where one is enough, and longer words.
- **ṁ is a dot at the upper right:** a root is still to come. The nasal of a root is a full letter: an ending follows.

## Tested
[brahmi.py](tests/brahmi.py) writes Aim in this script and reads it back: 113,838 words, none wrong, and no two written alike. No single core word or digit has a Hebrew letter in it.

## Weak points
1. **Many small dots and strokes.** ṁ, the dot of ĕ ŏ, the bar and the pitch marks all stand above the letter.
2. **Some signs only make a line longer:** r̥ on ʕ, whose foot already points left.
3. **l̥ and l̥̄ look almost the same** under a consonant.
4. **It cannot be typed well yet.** The letters are all in Unicode, but Hebrew runs from right to left on a computer, and no font puts Brahmi signs on Hebrew letters or pitch marks on Brahmi. The picture draws them by hand. It would need a font of its own. The Hebrew letters are plain in shape there, so that the strokes of Brahmi join them.
5. **ŭ and r are both one upright line.** Only the two points under ŭ tell them apart when all is in one colour.

## Beside the Devanagari trial

| | [Devanagari](script-devanagari.md) | Brahmi and Hebrew |
|---|---|---|
| **can be typed today** | nearly all | no, needs its own font |
| **known to readers** | many | few |
| **shows root and grammar apart** | by ṁ and the nasal | also by the letters themselves |
| **shapes** | dense, many parts joined | simple strokes, one after the other |

\* General knowledge; still needs a cited source.
