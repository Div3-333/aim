# Two people, one shift

**Proposal for [§12](../../README.md#15-settled-and-open) · d9f7b58 · open for review**

Give two brothers a line each. The first warms the second. The second warms the first. Today both lines can read **tûntûṅguk**. Even perfect pitch leaves us guessing. As elsewhere, *guk* stands in for heat.

## Keep the column. Curl the tongue for the other one.

[Claude](../claude-proposals/verb-vowels.md) spotted unused columns. I would save those. The [person rule](../verbs.md) already gives us a whole row at a time.

**t → ṭ · th → ṭh · d → ḍ** in a person slot when pointing to the second of two established referents. One stays one, two stay two, many stay many. Respectful *d* goes to respectful *ḍ*. Pitch, grade and vowel stay put. A ṭ inside a root keeps its own meaning.

| Who warms whom | Subject + joint + object + joint + root | Heard |
|---|---|---|
| A warms B | tû + ṁ + ṭû + ṁ + guk | **tûṇṭûṅguk** |
| B warms A | ṭû + ṁ + tû + ṁ + guk | **ṭûntûṅguk** |
| I warm B | kû + ṁ + ṭû + ṁ + guk | **kûṇṭûṅguk** |

The existing joint gives the ear a second cue before an object. Listen for **nt** versus **ṇṭ**. At the start of a sentence the subject has only its own consonant.

## How does the listener know who B is?

1. With one referent, speak as usual. To open a contrast, name both once. Use the same shift on the [noun ending](../nouns.md). With pitch omitted, **A‑ŭta B‑ŭṭu** introduces A as doer and B as object. A and B here stand for noun stems already prepared with their nasal.
2. Reverse the action. **B‑ŭṭa A‑ŭtu**. Case changes, identity stays. Now leave both nouns out. **ṭuntuṅguk** still gives B → A.
3. Keep the assignments until explicitly replaced or the scene ends. A third rival needs a full noun. To reset the pair, name both again. With no established pair, plain *t* has its ordinary reading.

**Why keep ati?** It predicts a change. The next subject tells us who took over. After **tā̂ūṁhuṅguk**, both **ṭuṁhuṅguk** (B) and **kuṁhuṅguk** (I) fulfil the prediction. Neither triggers a swap. Use the existing reflexive for “himself”. A and B must be distinct.

## A separate vote · someone or something

The last stop row gives **p / ph / b** for one / two / many left unidentified. Compare **tuṁhuṅguk** (A heats, no object expressed), **tumpuṅguk** (A heats something or someone), **tuṇṭuṅguk** (A heats B). Only B can be picked up again by its consonant alone. To track the unknown later, introduce it with a noun.

This leaves human versus thing to a noun or context. I would leave that distinction open. Neuter pitch alone cannot tell us whether a referent is alive.

## What would make me drop the shift?

Run `python language/chatgpt-proposals/tests/person_rows.py`. It compares spellings with pitch omitted and deliberately erases cues. It covers ordinary present forms with one sample root. It says nothing about actual hearing or every possible word boundary.

**21 readings, seven per number.** With both rows, zero ambiguous spellings. Merge ṭ, ṭh, ḍ into t, th, d, and three spellings become ambiguous, all in the subject-only contrast. Merge ṇ into n too and nine become ambiguous. Giving B and the unknown the same p row creates three clashes of its own.

Then try two speakers and a listener. Label two pictures A and B. Shuffle “A heats”, “B heats”, “I heat A”, “I heat B”, “A heats B”, “B heats A”. Have the listener point to the doer and the target, leaving the target blank where needed. Score the first two separately. The reversed pair gives two clues and can hide a weak initial contrast. Repeat with **p** for B before reserving it for the unknown. If listeners consistently recover B better with **p**, give that row to B first.
