# Shifts: one root, many essences

**Decided by the founder, 28 December 2026.** *Every consonant of a root may move across its row. The row's idea stays, and the element changes.*

**Since later that day a shift is an operation on a pure root** ([roots.md](roots.md)): breath, voice, both, or nose, starting from the plain stop of column 1.

## The machine
Each consonant of a root answers three questions, and each answer comes from a chart that is known already:

| | It says | Does a shift change it? |
|---|---|---|
| **place** in the root | which layer, and which member of the set ([sets.md](sets.md)) | no |
| **row** | the idea: things, qualities, doing, sensing, the inner person | no |
| **column** | the essence: earth, water, fire, air, space | **yes, and nothing else** |

| Move to | k things | c qualities | ṭ doing | t sensing | p the inner person |
|---|---|---|---|---|---|
| **earth,** plain | k solid | c a smell | ṭ bring forth | t to smell | p mind |
| **water,** breath | kh liquid | ch a taste | ṭh let out | th to taste | ph the sense of "I" |
| **fire,** voice | g heat | j a form | ḍ go | d to see | b understanding |
| **air,** voice and breath | gh wind | jh a texture | ḍh grasp | dh to feel | bh nature |
| **space,** nose | ṅ space | ñ a sound | ṇ speak | n to hear | m the person |

This is the grid of [alphabet.md](alphabet.md), read downwards. The p row is a ladder and not the elements, so there a shift moves along the ladder.

## A family
**All the forms made by shifting are one pure root.** Its rows hold it together. For k-k with one vowel, here u:

| First, then last | k | kh | g | gh | ṅ |
|---|---|---|---|---|---|
| **k** | kuk | kukh | kug | kugh | kuṅ |
| **kh** | khuk | khukh | khug | khugh | khuṅ |
| **g** | guk | gukh | gug | gugh | guṅ |
| **gh** | ghuk | ghukh | ghug | ghugh | ghuṅ |
| **ṅ** | ṅuk | ṅukh | ṅug | ṅugh | ṅuṅ |

- **Down the table** the essence of the first layer changes. **Across,** that of the last. So *guk* and *kug* are never the same thing.
- With the vowels kept the same, CVC has 5 x 5 = **25** members, and CVCVC has 5 x 5 x 5 = **125.** All are worked out, none is learned.
- **The set never changes,** because the row of the first consonant chooses it and a shift stays in its row.
- **A vowel is an operation of its own.** Another vowel is the same pure root, seen another way.
- **The dictionary lists the pure root.** A member never gets a meaning that its place, row and column do not give.

## What a shift does not do
**It is not grammar.** It does not say who, when, or for whom. More exact meanings come from the parts that do that already:

| For | Use |
|---|---|
| case, and new nouns, adjectives, adverbs | the noun's ending: colour and grade ([nouns.md](nouns.md)) |
| time, voice, wanting, being able | the vowels of the subject and object ([verbs.md](verbs.md)) |
| more ideas | stacking: compound, prefix, suffix, infix ([sutras.md](sutras.md)) |

**In a person the column counts:** one, two, many, all. Persons and roots stand in different places, so the two never meet. In a hollow root the person stands in the middle, and the root's own consonants stay free to shift ([verbs.md](verbs.md), section 12).

## Tested
[root_family.py](claude-proposals/tests/root_family.py): 345 roots, with whole families of the k, t and p rows, as nouns, verbs, describers and compounds, with prefixes, suffixes and infixes.

| | Words | With two readings |
|---|---|---|
| pitch kept | 5,705,379 | **0** |
| pitch left out (without describers, which always keep it) | 5,145,099 | **0** |

## Still open
- **The gum row** shifts as the others do, inside sensing within: ṯ to remember, ṯh to crave, ḏ to imagine, ḏh to be moved, ṉ to intuit.
- **Holders and hisses** have no columns. Voice gives y r l and ś ṣ s their partner, the shadow ([roots.md](roots.md)). Breath and nose do not work on them.
- **Hardening** (doubling the last consonant) has no job now. It is free.
