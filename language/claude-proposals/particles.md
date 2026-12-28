# The pronoun machine: pronouns, pointing words, particles and clauses

**Slots 1 and 3 and the cases are accepted ([pronouns.md](../pronouns.md)). The rest is not accepted yet.** The founder asked for one machine, person + [case x ablaut] + side, in which every form is worked out and none is remembered (28 December 2026).

## 1. The rule
**person (X) + tie (colour x grade) + side**

> **Meaning = how the sentence is tied to X + who or what X is + whose side X is on.**

Each slot does one job and never changes the job of another. So a form is read slot by slot, and there is no list of words.

## 2. Slot 1, the first consonant and the pitch: what X is

| Choice | Options | What it does |
|---|---|---|
| **row** | k | X is the speaker |
| | c | X is the listener |
| | t | X is neither of them |
| | ṭ | X is still to be named |
| | p | X is anyone or anything |
| **column** | plain, breath, voice | X is one, two, many |
| | voice with breath | X is the other one |
| | the same with a nasal in front | X is the other one, not living |
| **pitch** | long fall, low, fall | X is masculine, feminine, neuter. In the other's columns: one, two, many |

## 3. Slot 2, the vowel: how the sentence is tied to X
**Colour is which tie. Grade is how much of it.**

| Colour | The tie | What a grade measures on it |
|---|---|---|
| **a** | X brings it about | power |
| **u** | it reaches X | extent |
| **i** | it is for X | enough or not |
| **r̥** | it goes with X | manner |
| **l̥** | it is at X | position |
| **ĕ** | it starts from X | likeness |
| **ŏ** | it belongs to X | quality |

| Grade | What it does to any tie |
|---|---|
| ***shunya*** | the bare tie |
| ***guna*** | the tie becomes a lasting quality, and so a new word: the thing, kind or manner that has this tie to X |
| ***vriddhi*** | **fully**: the measure is met, all of it |
| ***adhika*,** long a | **over**: the measure is passed |
| ***adhika*,** long vowel | **under**, its mirror: the measure is not reached |
| ***ati*** | **beyond**: far past the measure |

**The product.** This grid is only the two tables above multiplied. Nothing in it is new:

| | bare | *guna* | fully | over | under | beyond |
|---|---|---|---|---|---|---|
| **a** power | X does it | what does X | by X's full power | X has more than the power for it | X has too little power for it | X above all powers |
| **u** extent | reaches X | what X acts on | all the way to X | further than X | only part of the way to X | far past X |
| **i** enough | for X | what is for X | just enough for X | more than enough for X | not enough for X | far past X's need |
| **r̥** manner | with X | in X's manner | exactly in X's manner | more so than X | less so than X | most of all in X's manner |
| **l̥** position | at X | what lives in X | all through X | above X | below X | on the far side of X |
| **ĕ** likeness | from X | what comes from X | just as X | more than X | less than X | beyond compare with X |
| **ŏ** quality | of X | of X's kind | wholly of X's kind | more of X's kind | less of X's kind | most of X's kind |

## 4. Slot 3, the last consonant: whose side X is on

| Side | X is a thing: where it is | X is a clause: where it is in the talk |
|---|---|---|
| **k**, mine | here, by me | still with me: I am about to say it |
| **c**, yours | there, by you | you said it |
| **t**, neither | over there | out between us: already said |
| **ṭ**, still to be named | which | the next clause names it |
| **p**, any | any place | whatever clause it may be |

## 5. When X is a clause
Three steps, always the same:

1. **A clause is one not-human thing,** so it is always t, one, neuter. Only slots 2 and 3 are left to choose.
2. **It is a clause when no noun or person fits it:** with ṭ, a clause follows; with t, a clause came before.
3. **A thing has a place, and an event has a time.** So l̥, position, is place for a thing and time for a clause: at it, all through it, under it (not reached yet, before), over it (already passed, after), beyond it (long after).

**A person inside a clause is not this machine.** That is the ṭ row in the verb ([verbs.md](../verbs.md), section 2). ṭ **in the verb** is a thing or person in the clause. ṭ **at the end of a pronoun outside it** is the whole clause.

**Front prefixes** say how the speaker stands to one verb. A pronoun says how two clauses are tied. "If", "maybe" and "not" are no tie, so they stay prefixes.

## 6. Is it really worked out?
`python3 language/claude-proposals/tests/derive.py` knows only the options above. It has no list of words. It builds every form and its literal meaning, and reads any form back.

| | |
|---|---|
| pieces, all known before | 5 rows + 4 columns + not living + 3 pitches + 7 colours + 6 grades = **26** |
| forms built | 5 x 5 x 3 x 42 x 5 = **15,750** |
| forms with two meanings | **0** |
| meanings with two forms | **0** |
| clash with other words, pitch kept ([pronouns.py](tests/pronouns.py)) | **0** of 3,755,180 |

The program gives the literal meaning. Which English word is nearest is a matter of translation, not of Aim.

## 7. What did not pass
The first version of this page (`4aaaec0`) gave English words and then found a grade for each. Read by the rule, these fail, and are withdrawn:

| Word | Why it fails |
|---|---|
| **when, then** as *guna* of l̥ | *guna* makes a new word, "what lives in X". Time is plain l̥ on a clause |
| **although** as i, under | it runs backwards: "not enough **for** X". It is a, under: X has too little power to decide it |
| **after** as l̥, beyond; **besides** as l̥, over | before is *under*, so after is its mirror, *over*. Beyond is long after. "Besides" is r̥, with X |
| **only** as u, under; **even** as u, beyond | they say how far something reaches, not that nothing else does. "Only" can be said as "no other": ʕa- and the other |
| **but** and **or** from "the other" | "in the other manner" is only "differently". "But" is a, under, looking back: that has too little power to stop this |

**No tie gives "or" and "even".** They need another machine.

## 8. For the founder to decide
**On a noun, a u i stay nouns in the higher grades** (a strong heater). **Here they measure the tie instead** (by X's full power), as l̥ and ĕ already do on a noun. The reason: a noun has a root that can be done more or less strongly. A pronoun has none, so only its tie can be measured. That leaves one rule for all seven vowels: *guna* makes a new word, and every other grade is a tie.
