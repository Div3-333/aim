# Meanings for the verb's vowels

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** The forms are decided: see [verbs.md](../verbs.md).

## *Adhika*: which way the force goes
**The founder has not decided yet** (28 December 2026).

*Adhika* has a heavy side, and the heavy side can swap. So let it show **which way the action's force runs**:

| Form | Heavy side | Force | Covers |
|---|---|---|---|
| āi | **a**, the source | runs **out** from this person | does it to another, causes it (transitive, causative) |
| aī | **the vowel**, away from the source | runs **in** to this person | it is done to them, it happens to them (passive, intransitive) |

- One contrast covers valency, transitivity and causing. Nothing else has to be listed.
- It comes from what is already decided: a is the source.
- Cree does the same with its direct and inverse marks: *ki-wâpam-in*, you see me; *ki-wâpam-iti-n*, I see you.

## The other grades

| Grade | What is done | Aspect |
|---|---|---|
| *shunya* | nothing | the bare event, seen as a whole |
| *guna* | the vowel is held longer | it goes on |
| *vriddhi* | the source stands behind it, in balance | it is complete |
| *ati* | both sides are heavy | it goes both ways: each other, or oneself |

## Tense, from what each vowel means

| Vowel | It means | Tense |
|---|---|---|
| a | source | it came to be: past |
| u | unfolding | it unfolds: present |
| i | will | it will be: future |
| r̥ | a flash | just now, all at once |
| l̥ | stillness | always true |
| ĕ | a with i | was going to |
| ŏ | a with u | since then, up to now |

## Three things to settle
1. **ar and al before ṁ.** Three consonants would meet (*sarṅguk*), so the half-beat ŭ goes in: *sarŭṅguk*. The test uses this.
2. **The object's place must always be filled in a verb,** even when there is no object. Otherwise *subject + prefix* and *subject + object* look the same. It also gives the second vowel somewhere to stand. The filler could be a consonant that means "no one".
3. **r̥ and l̥ have no turned *adhika*,** so in those two the direction cannot be shown.

## How it was tested
`python3 language/claude-proposals/tests/prefix_vowels.py`

| Part | Words | With two readings |
|---|---|---|
| verbs, with and without a third prefix | 285,960 | 8 |
| verbs with an infix in the root | 470,792 | 8 |
| verbs with a suffix or a compound | 193,544 | 8 |

- **The 8 are the same in each part and have no prefix at all:** *tasnit*, the clash between a compound and a suffix that is already noted in [sutra-4-fixes.md](sutra-4-fixes.md). No verb had two readings, and no word had three consonants in a row.
- **Sounds used:** t and s for the persons, all 38 vowel forms on both, in every mix; t, n, s, r and a, ā, i, u, r̥ in the roots.
- **Not tested:** a verb with its object left out, all the sounds, and people's ears.
