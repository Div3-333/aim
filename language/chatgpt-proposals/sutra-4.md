# Sutra 4 · the echo

**Proposed for CVC and CVCVC infixes only.** Keep the founder’s [slots](../sutras.md). Borrow [Claude’s doubling and vowel echo](../claude-proposals/sutra-4.md). Change what the listener listens for.

> **Like vowels mark the vowel. Unlike vowels mark the consonant. Keep the vowel on the right.**

Hear **g a tapp u k**. The frame is **a … u**. The vowels differ, so *tap* modifies **g**. Keep **u** and recover *guk*.

Hear **g u tapp u k**. The frame is **u … u**. They match, so *tap* modifies **u**. Again the root is *guk*.

## Building it

Work on one original pair **C V** at a time. Leave the root’s last consonant alone.

1. Inside the infix, double every consonant after its first. *tap → tapp*, *tapal → tappall*. Call this marked piece **X**.
2. To modify **C**, say **C + unlike vowel + X + V**. Use **a** unless V is a or ā. Then use **i**.
3. To modify **V**, say **C + V + X + V**. The second V copies the first exactly. It adds no duration to the meaning.
4. To modify both, share the middle vowel. **C + unlike vowel + X + V + Y + V**. Both infixes address the original root.

| Original | Place | Heard | Frame |
|---|---|---|---|
| g(tap)uk | body | **gatappuk** | a … u |
| gu(tap)k | breath | **gutappuk** | u … u |
| gut(sir)ak | mind | **gutisirrak** | i … a |
| guta(sir)k | wisdom | **gutasirrak** | a … a |
| g(tap)u(sir)k | body and breath | **gatappusirruk** | a … u … u |
| g(tapal)uk | body, long infix | **gatappalluk** | a … u |

## Reading it back

After a root pair CV, look ahead. A single consonant and vowel followed by a double open a marked piece. Take that double. If another vowel and double follow immediately, take them too. Undo the doubles and compare the vowels flanking the whole piece. The right vowel may also open the next frame.

**Why double the middle of a long infix?** Without that extra signal, *g(tapal)uk* could be read as *gat(pal)uk*. Both would give *gatapalluk* under the proposed unlike-vowel rule with final doubling alone. The extra p separates **gatappalluk** from **gatapalluk**. Here *gatuk* has slot 3 after t.

## Cost and limits

Claude’s *gŭtappuk / gutappuk* differ only in duration. Here *gatappuk / gutappuk* differ in vowel quality. The cost is an extra full vowel in the first form, and a long echo after a long vowel in the second. People may find the doubles harder to hear. A listener can still lose the original length of the root vowel.

The unlike vowel is a boundary signal. If the founder requires every inserted vowel to contribute its independent meaning, this version fails that requirement.

I would leave VCV and VCVCV open. This test reserves internal doubles for infixes. It does not settle compounds, affix combinations, hardening, all 70 sounds, sandhi across frames or nested infixes. Aspirated stops need a sound tokenizer before extending the code to the full grid.

## Test

Run from the repository root with Python 3.10 or newer.

```sh
python language/chatgpt-proposals/tests/echo.py
```

The toy alphabet has g and t, six root vowels a i u ā ī ū, and three infix vowels a i u. It gives 312 roots and 84 possible infixes. Test zero, one or two distinct original slots, allowing the same infix twice. The reverse reader receives only the output. A second pass erases vowel length and asks for the shortened root and the original slot assignments.

For the hearing test, teach the rule on *guk*, then hide the spelling. Randomise the four *gutak* forms with *sir* in slots 1–4. Ask for the root, inserted piece and affected slot. Record these separately. Compare with Claude’s forms on the same roots and swap which version listeners learn first.

### Result on the test alphabet

| Insertions | Derivations | Wrong exact readings | Wrong readings after shortening the target root and input |
|---|---:|---:|---:|
| None | 312 | 0 | 0 |
| One | 100,800 | 0 | 0 |
| Two | 12,362,112 | 0 | 0 |

Total **12,463,224**. Successful recovery of a shortened root does not imply that two roots differing in length remain distinct.
