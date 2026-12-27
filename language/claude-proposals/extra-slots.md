# Extra persons and hollow roots: how they could work

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The founder decided that a verb may take extra persons, and that hollow roots may stand in a person's place ([verbs.md](../verbs.md), section 12).

## 1. The vowel of an extra person is its case
The subject's and object's vowels show time. An extra person has no time of its own, so **its vowel shows its case, exactly as in a noun** ([nouns.md](../nouns.md)). Nothing new to learn.

| Vowel | Role | Extra person, he |
|---|---|---|
| i | for, to | tî |
| r̥ | with, by means of | tr̥̂ |
| l̥ | in, on, at | tl̥̂ |
| ĕ | from | tĕ̂ |
| ŏ | of | tŏ̂ |

a and u are not used here, because they are the doer and the one it is done to. Those have their own places.

**kû + ṁ + tu̱ + ṁ + tî + ṁ + guk = kûntu̱ntîṅguk,** I (m.) heat her **for him**.

## 2. A hollow root joins as a noun does: with its nasal, and ŭ
*gak* becomes **gaṅkŭ-**, as *guk* becomes *guṅkŭ-* in a noun.

- With ŭ alone, *gârŭ-* has two readings, even with pitch: the hollow root g-r with a, or "we" (g) with *vriddhi* of r̥. The nasal keeps them apart: **gârnŭ-**.
- It is one rule for all roots, not an exception for r and l.

| Pieces | Word | Meaning, if g-k is heat and *kat* is to do |
|---|---|---|
| gâ + ṅk + ŭ + ṁ + ta̱ + ṁ + kat | **gâṅkŭnta̱ṅkat** | the heat did her |
| kû + ṁ + tu̱ + ṁ + gr̥̂ṅkŭ + ṁ + kat | **kûntu̱ṅgr̥̂ṅkŭṅkat** | I (m.) do her **with heat** |

- Only CVC roots for now. In CVCVC there are two vowels, and it is not clear which one should carry the tense.
- A hollow root is a third person. It does not show its number; a noun beside the verb can.

## 3. What a hollow root means
**This needs care.** Without its vowel, a root loses what made it different: *guk*, *gik*, *gāk* and all the rest become the same g-k. There are 16 vowels, so up to 16 roots share one hollow root.

**Proposal: a hollow root means what the whole family shares.** g-k is the idea made by g and k together. The vowel in a full root then makes that idea exact. This follows from Aim's own aim, that single sounds carry meaning, and it is how Semitic roots work\*: k-t-b is writing, and the vowels make a book or a writer.

- If the exact root matters, say it as a noun beside the verb.
- The cost: roots that share their consonants must share an idea. That is a promise to keep when roots are given meanings.

## How it was tested
`python3 language/claude-proposals/tests/extra_slots.py PART JOIN`. A sample of persons, 14 hollow roots, up to two extra persons, with prefixes, an auxiliary, a suffix and an infix. The prefixes include *ti-* and *ka-*, which look like persons.

| Pitch | Hollow root joins with | Words | With two readings |
|---|---|---|---|
| **kept** | **nasal + ŭ** | 1,572,528 | **0** |
| kept | ŭ alone | 1,556,976 | 15,552, such as *gârŭ-* |
| left out | nasal + ŭ | 1,380,720 | 19,008, all an extra person against a prefix |
| left out, and no prefix begins like a person | nasal + ŭ | 1,399,728 | **0** |

The test counts forms, not meanings: it does not see the problem in part 3.

\* General knowledge; still needs a cited source.
