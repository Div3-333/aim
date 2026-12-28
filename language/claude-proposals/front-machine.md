# The front prefixes as one machine

**The idea is the founder's (28 December 2026):** a front prefix should be built, not looked up. Consonant x vowel x grade, each with one fixed flavour, "such that every operation gives a regular meaning". **The flavours below are Claude's proposal, and are not accepted yet.**

## Three choices build every prefix

**consonant + vowel in a grade + ṁ**

### 1. The consonant: what the speaker does
| | Job | Today |
|---|---|---|
| **ħ** | presses a will | all seven vowels, all grades |
| **q** | asks | a, i, u |
| **γ** | says how it is known | a, i, u |
| **ġ** | doubts | a, i, u |
| **ʔ** | gives a reason | a, i, u |
| **ʕ** | says no | a only |

**ʕ joins the machine too.** Then "not" is no longer a special piece.

### 2. The vowel: from where, or which way
Each keeps the meaning it has everywhere in Aim.

| | Meaning | Flavour in front |
|---|---|---|
| **a** | source | **from what is there** |
| **i** | will | **towards what is ahead** |
| **u** | unfolding | **open**, still spreading |
| **r̥** | a flash | **all at once** |
| **l̥** | stillness | **settled**, it stands |
| **ĕ** | a with i | **only in the mind** |
| **ŏ** | a with u | **going on and on** |

### 3. The grade: how much, and to whom
These are the grades of ħ, said once for all six. They also match the adjectives: very, more, less, most.

| Grade | Flavour | With *qa*, is it so? |
|---|---|---|
| *shunya* | plain | **qa** |
| *guna* | softly | **qā**, might I ask if it is so |
| *vriddhi* | with force | **qaha**, is it really so? |
| *adhika*, long a | upwards, to someone honoured | **qāha**, is it so, sir? |
| *adhika*, long vowel | close, to a friend or a child | **qahā**, is it so, dear? |
| *ati* | beyond, to or from a god or a king | **qāhā**, asked of a god |

## What comes out
**This grid is not to be learned.** Every cell is the row's job with the column's flavour. The words in it are only the nearest English.

| | a, from what is there | i, ahead | u, open | r̥, at once | l̥, settled | ĕ, in the mind | ŏ, going on |
|---|---|---|---|---|---|---|---|
| **ħ** wills | I intend | do! | may | now! | should | if only | may it grow |
| **q** asks | is it so? | will you? | I wonder | what, really? | it is so, isn't it? | what if? | is it still so? |
| **γ** knows | I saw it | I expect | I am told | I just realised | it is well known | I picture it | I have long known |
| **ġ** doubts | if | in case | maybe | if ever, even once | no one can say | as if | as long as |
| **ʔ** reasons | because | so that | and so | as soon as | on the rule that | supposedly because | all along because |
| **ʕ** denies | not | will not, refuses | not yet | not once | never | only seemingly not | no longer |

The cells of ħ, and the a, i and u of q, γ, ġ and ʔ, are already accepted. Nothing there had to change: the flavours reproduce them.

**The weakest cells,** where the flavour gives a meaning but English has no close word: *ġr̥, ʔr̥, ʕĕ*. "No longer" for *ʕŏ* is "the not goes on".

| Word | Built from | Meaning |
|---|---|---|
| **ql̥ntûntu̱ṅguk** | asks + settled | he heats her, doesn't he? |
| **ʕl̥ntûntu̱ṅguk** | denies + settled | he never heats her |
| **ʕuntûntu̱ṅguk** | denies + open | he does not heat her yet |
| **ʕahantûntu̱ṅguk** | denies + from what is there + with force | he does **not** heat her |
| **ġĕntûntu̱ṅguk** | doubts + in the mind | as if he heats her |
| **ʔāhāntûntu̱ṅguk** | reason + from what is there + beyond | because, by a god's or a king's grace, he heats her |

Six consonants x seven vowels x six grade forms = **252 prefixes from 19 things**, and 13 of those (the vowels and the grades) are already known from the verb.

## One change it needs: ṁ after every prefix
Today *ʕa, q, γ, ġ* and *ʔ* stand straight before the word, and only *ħ* takes ṁ. With all the grades in use that breaks:

| Written | Could be |
|---|---|
| *ʔahaguṅka* | **ʔa** + haguṅka, because of having heated |
| *ʔahaguṅka* | **ʔaha** + guṅka, because (with force) of guṅka |

With ṁ they part: **ʔaṁhaguṅka** and **ʔahaṅguṅka**. It is also simpler: every piece in front of the root is then joined in the same way, with no exception.

| Now | With ṁ |
|---|---|
| ʕakûntu̱ṅguk | **ʕaṅkûntu̱ṅguk** |
| qakûntu̱ṅguk | **qaṅkûntu̱ṅguk** |
| γuʕatûntu̱ṅguk | **γuṁʕantûntu̱ṅguk** |
| ʕaħiñcu̱ṅguk | **ʕaṁħiñcu̱ṅguk** |

**Test** ([front_machine.py](tests/front_machine.py)): 294 prefixes (the six consonants and ḥ), alone before every kind of word and in every pair, about 2 million words. Straight on: 2,646 words with two readings. With ṁ: **none**, also with ă heard as a full a. The computer checks the words, not people's ears.

## More than one prefix: the first takes in the rest
This is the rule that two grades on one vowel already follow.

| Word | Order | Meaning |
|---|---|---|
| **qaṁγuntûntu̱ṅguk** | asks (told (he heats her)) | are you told that he heats her? |
| **γuṁʕantûntu̱ṅguk** | told (not (he heats her)) | I am told that he does not heat her |
| **ʕaṁγuntûntu̱ṅguk** | not (told (he heats her)) | I am not told that he heats her |

So no fixed order has to be remembered.

## Two things it could settle
- **Royal and divine favour** was to have a suffix of its own. *Ati* is already "beyond, a god or a king", so *ʔāhā-*, "because of what is beyond", says it. No suffix is needed.
- **ḥ, release,** is the last free sound. It could be a seventh consonant: the speaker **lets a feeling out** (*how she heats it!*). It passed the same test.

## Number for "the other one": the pitch
**Also the founder's idea (28 December 2026).** In the fourth column the consonant says "the other", so it cannot say how many. The pitch can.

**One rule covers both: the pitch says what the consonant has not said.** In the first three columns the consonant has said the number, so the pitch is the gender. In the fourth it has not, so the pitch is the number.

| Pitch | First three columns | Fourth column |
|---|---|---|
| long fall, â | masculine | **one**: tûndhûṅguk, he heats the other one |
| low, a̱ | feminine | **two**: tûndhu̱ṅguk, he heats the other two |
| fall, à | neuter | **many**: tûndhùṅguk, he heats the others |
| raised, unmarked | gender not said | number not said: tûndhuṅguk |

- **What it costs:** "the other" no longer shows gender in the verb. Its noun can: *the other* only works once the person has been named. *Someone else* and *something else* also become one form.
- **What it does not cost:** no new sounds and no new words, so the earlier clash test still holds.
- Respect still works: "many" for one honoured person, *dhù*.
