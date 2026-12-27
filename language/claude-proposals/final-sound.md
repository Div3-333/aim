# One sound for the end of a word

**Not accepted. This is Claude's idea, kept here until the founder says yes.** Decided: a word that ends in a consonant is said with ă ([sutras.md](../sutras.md)).

ŭ already helps the voice at the end of two kinds of word. **Now that ă does that job, let ă take them over:**

| Word | With ŭ, now | With ă |
|---|---|---|
| infix with a heavy ending (sutra 4, step 4) | guytapĭkŭ | **guytapĭkă** |
| a grade that ends in r or l, at the end of a word | kakantarŭ | **kakantară** |

- **One rule fewer.** Step 4 of sutra 4 goes, because ă comes anyway.
- **ŭ at the end of a word would then mean one thing only:** a noun without case, *guṅkŭtŭ*.
- Inside a word nothing changes: *kârŭṅguk* and *tapŭguk* keep ŭ.

## How it was tested
`python3 language/claude-proposals/tests/final_a.py KIND PART`, in the worst case: ă is heard as a full a.

| Part | Words | Two readings: ŭ kept | Two readings: ă takes over |
|---|---|---|---|
| verbs, all slots | 454,541 | **0** | **0** |
| more roots and suffixes | 245,284 | **0** | **0** |
| nasals in the middle | 779,101 | **0** | **0** |
| describers, all vowel forms at the end | 446,352 | **0** | **0** |
| nouns | 309,474 | **0** | **0** |
| verbs and nouns without pitch | 592,794 | **0** | **0** |
| extra persons and hollow roots | 1,572,528 | **0** | **0** |
