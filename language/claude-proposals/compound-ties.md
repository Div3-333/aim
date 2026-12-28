# Compounds with a tie, after Proto-Indo-European

**Not accepted. These are Claude's ideas, kept here until the founder says yes.** When one is accepted it moves to [compounds.md](../compounds.md) and leaves this one.

The founder: compounding should be based on the richer PIE forms (28 December 2026).

## The idea in one line
**ă leaves the tie between two roots unsaid. Any of the seven case vowels in its place says it.**

> root + **tie vowel** + root, with the next consonant doubled

The seven colours and six grades are those of every noun and pronoun ([nouns.md](../nouns.md), [pronouns.md](../pronouns.md)). Nothing new is learned.

## Slot by slot
**Colour: how the last root is tied to the one before it.** *tap* is "stone", *guk* "heat".

| Link | Tie | Word | Reads as |
|---|---|---|---|
| **ă** | not said | **tapăgguk** | stone-heat, of whatever kind |
| **a** | the first does it | **tapagguk** | heating done by stone |
| **u** | it is done to the first | **tapugguk** | the heating of stone |
| **i** | it is for the first | **tapigguk** | heat for stone |
| **r̥** | it goes with the first | **tapr̥gguk** | heat by means of stone |
| **l̥** | it is in the first | **tapl̥gguk** | heat in stone |
| **ĕ** | it comes from the first | **tapĕgguk** | heat out of stone |
| **ŏ** | it belongs to the first | **tapŏgguk** | the stone's heat |

**Grade: how much of the tie,** with the same four words as on a noun: fully, over, under, beyond.

| Example | Grade | Reads as |
|---|---|---|
| **tapahĕgguk** | ĕ, *fully*: just as | heat just like stone's: a simile in one word |
| **tapālŭgguk** | l̥, *over* | heat above the stone |
| **taplāgguk** | l̥, *under* | heat below the stone |

*Guna* on the link is left out: it makes a new word, and that is done at the end of the whole.

## The PIE types, and how each comes out

| Type | What it is | In Aim | Example |
|---|---|---|---|
| **determinative** (*tatpurusha*) | the first narrows the last | a link, said or unsaid | **tapl̥gguk**, heat in stone |
| **descriptive** (*karmadharaya*) | the first describes the last | ŏ, or ă | **gukŏttap**, stone of heat, hot stone |
| **possessive** (*bahuvrihi*) | not the last thing, but one who **has** it: *redhead* | the compound as an adjective, the *guna* of ŏ at its end | **gukăttampŭto**, having hot stones |
| **verb last** (*cowherd*) | the last root is an act, the first is what it is done to | u, and *guna* of a for the doer | **tapugguṅkŭtā**, a stone-heater |
| **verb first** (*pickpocket*) | the act comes first | not needed: the last root always leads, so it is the row above | |
| **with a preposition** | *above X, like X* | a grade on the link | **taplāgguk** |
| **with "not"** (PIE *n̥-*) | *un-* | *ʕa-* in front | **ʕaṅguṅkŭto**, not hot |
| **with a number** | *three-footed* | waits for number roots | |
| **repeated** (*amredita*, day after day) | the same twice | one root twice, tied by ĕ | **gukĕgguk**, heat after heat |
| **side by side** (*dvandva*) | both lead | two words with **tr̥̀ṭ**, and | |

- **Vedic tells the first kind from the third by accent:** *indra-śatrú*, Indra's killer, and *índra-śatru*, one whose killer is Indra ([1]). Aim's pitch only says gender, so the ending says it.

## What the sources say
- A compound takes the bare stem of its first part, under one accent, "in Sanskrit, as in Proto-Indo-European" ([1]). That is ă.
- **A first part with a real case is old too.** In the Rigveda some compounds must have it: *agnim-indhá-*, fire-kindling, with fire in the accusative ([2]). Sanskrit also has *yudhi-ṣṭhira*, firm **in** battle ([1]). That is the tie.
- **Possessive and verbal compounds may be the oldest.** Some scholars doubt that PIE had determinative ones ([3], [4]).
- Dvandva and avyayibhava are called Indian inventions, though that page has no citation for it ([1]).
- **Not found yet:** a source for the PIE linking vowels -o- and -i-.

## Does it cost anything?
- **Tested** ([compound_ties.py](tests/compound_ties.py)): with all 42 vowel forms and ă as links, 3,682,169 words, **none** with two readings.
- **ă and a are close:** *tapăgguk* and *tapagguk* differ by half a beat. If ă is heard as a full a, 10,479 of 460,101 words have two readings, in the test with the seven plain vowels.
- **No overlap with the unsaid link:** ă is for when the tie is plain or does not matter, the vowel for when it does.

[1] [Sanskrit compound](https://en.wikipedia.org/wiki/Sanskrit_compound), Wikipedia, citing Burrow and Fortson. [2] [Catt 2023](https://doaj.org/article/80a76ff05cc24d61b1d8fd7b364eea98), *Bhasha*; only the summary was read. [3] [Proto-Indo-European nominals](https://en.wikipedia.org/wiki/Proto-Indo-European_nominals), Wikipedia, citing Meier-Brügger and Fortson. [4] [Indo-European negative composition](https://www.cambridge.org/core/journals/language/article/indoeuropean-negative-composition/9999A5BD30A352751F7F3233F84E0FD3), *Language*; seen in a search summary only.
