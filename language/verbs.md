# Verbs

**The founder's system, decided 27 and 28 December 2026.** Claude's readings of the founder's short notes were checked and accepted on 28 December 2026. What is still open is listed at the end.

## 1. The shape

**(front prefixes) - subject - object - (extra persons) - (prefix) - ro(infix)ot - (suffix)**

| Slot | Shape | Must it be filled? |
|---|---|---|
| **front prefixes** | ħ, q, γ, ġ, ʔ or ʕ + vowel; or vowel + ḥ | optional: how the speaker stands to what is said, "not" included (sections 7 to 9) |
| **subject** | consonant + vowel | **always**. An empty subject is not allowed. For let, may and should it is *ħi-* (section 8) |
| **object** | consonant + vowel | **always**. With no object, its consonant is h |
| **extra persons** | as the subject and object | optional, for poetry or emphasis (section 12) |
| **prefix** | as in sutra 3 | optional |
| **root** | CVC or CVCVC, with infixes (sutra 4), or a compound ([compounds.md](compounds.md)) | always. **Its vowels are never touched** here. A root in a person's place is different (section 12) |
| **suffix** | as in sutra 2; it ends in a vowel | optional |

- Each piece in front of the root is joined with ṁ (sutra 3), which takes the shape of the sound after it. Only the feeling prefix ends in ḥ and takes no ṁ (section 9).
- **An auxiliary is not part of the verb.** It is a form without a person, a word of its own in the same sentence (section 10).
- **The person stands in front of the root** (27 December 2026). A prefix leaves the root whole.
- A suffix keeps the last consonant too, since the second form of sutra 2: *guk* + *-a* = *guṅka*, *gug* + *-a* = *guṅga*.

## 2. Who: the consonant of the subject and object
**The row says the person. The column says the number.**

| | One | Two | Many | **All** |
|---|---|---|---|---|
| **I, we** | k | kh | g | **gh** all of us |
| **you** | c | ch | j | **jh** all of you |
| **he, she, it, they** | t | th | d | **dh** all of them |
| **who, which** | ṭ | ṭh | ḍ | **ḍh** who, all of them |
| **someone, any** | p someone, something | ph some two, any two | b anyone, anything | **bh** everyone, everything |
| **the other one** | ṯ | ṯh | ḏ | **ḏh** all the others |
| **lack of person** | h | | | |
| **negation** | ʕ, in front of any of them | | | |

Unvoiced, breathed, voiced, and voiced **with** breath: one, two, many, all. **The row is who, the column is how many, and the pitch is the gender (section 3). Each does one job, in every row** (the founder, 28 December 2026).

### All: the fourth column
**Voice and breath together leave no one out.**

| Word | Meaning |
|---|---|
| **dhûntu̱ṅguk** | they all heat her |
| **ghûntu̱ṅguk** | we all heat her |
| **kûmbhûṅguk** | I heat everyone, whoever they are |
| **ʕandhûntu̱ṅguk** | not all of them heat her |

- **dh is all of the ones meant, bh is everyone at all.** The row says which.
- **"Not all" and "no one" stay apart:** *ʕa-* over *all* is "not all", and *ʕa-* over *someone* (p) is "no one". The first piece takes in the rest.

### The other one: the ṯ row
**When two of the same kind are in the story, the second one takes the row at the gum.** Cree calls this the further person, or obviative\*. As a row it has every number and every gender, like the rest.

| Word | Pieces | Meaning |
|---|---|---|
| **tûṉṯûṅguk** | tû + ṁ + ṯû + ṁ + guk | he heats the other one |
| **ṯûntûṅguk** | ṯû + ṁ + tû + ṁ + guk | the other one heats him |
| **tûṉṯùṅguk** | tû + ṁ + ṯù + ṁ + guk | he heats the other thing |
| **kûṉḏhûṅguk** | kû + ṁ + ḏhû + ṁ + guk | I heat all the others |

- **Name each one once,** with the same consonants on the nouns: the first with t, the other with ṯ (*guṅkŭtâ, guṅkŭṯû*). After that the verb alone is enough.
- **A third, a fourth and more** are told apart by a pronoun beside the verb, with its last consonant ([pronouns.md](pronouns.md), section 5).
- **It works with *ati*.** *Ati* on the subject warns that the next verb has a new subject, and the ṯ row says who that is.
- **"Someone else" and "who else"** are pronouns of the ṯ row: *ṯâp, ṯâṭ* ([pronouns.md](pronouns.md), section 5).
- **Tested** with six rows and four columns ([gum_row.py](claude-proposals/tests/gum_row.py)): 5,378,444 verbs, 2,742,083 nouns, describers and affixes, and 2,246,136 with every pitch left out. None has two readings.
- **What this replaced:** the other one was the fourth column first. Then its pitch had to be the number, and living and not living needed a nasal in front. Now neuter is the thing, as everywhere ([history.md](history.md)).

### Who and which: the ṭ row
**ṭ points at someone the sentence is about to identify.** Alone it links, and with *qa-* in front it asks:

| | Links (relative) | Asks |
|---|---|---|
| as the subject | **ṭûntu̱ṅguk**, who heats her | **qaṇṭûntu̱ṅguk**, who heats her? |
| as the object | **kûṇṭûṅguk**, whom I heat | **qaṅkûṇṭûṅguk**, whom do I heat? |

- The founder left the choice between question and relative to Claude, and accepted this answer (28 December 2026). One row does both, as *who* does in English and *quis, qui* nearly do in Latin\*.
- "He who heated" can still be a describer: *tâguṅka* (section 10). The ṭ row is needed when the one described is not the doer.

### Someone and any: the p row

| Word | Meaning |
|---|---|
| **pûntu̱ṅguk** | someone heats her |
| **tûmpùṅguk** | he heats something |
| **phûntu̱ṅguk** | some two, any two, heat her |
| **bûntu̱ṅguk** | anyone heats her |
| **tûmbùṅguk** | he heats anything |
| **bhûntu̱ṅguk** | everyone heats her |
| **ʕampûntu̱ṅguk** | no one heats her (not + someone) |

- **The column tells some from any** (the founder, 28 December 2026): p, one, is someone; ph is some two or any two; b, many, is anyone, however many; bh, all, is everyone.
- Neuter pitch is a thing: something, anything, everything.
- p is a person of unknown name. **h is lack of person:** the place is empty. **ʕ is negation:** it stands in front and denies the person that is named ([front-prefixes.md](front-prefixes.md)).

### Respect: the plural for one person (28 December 2026)
**Use the "many" consonant for one person to honour the one you are talking about.** It works in the subject and in the object.

| | Plain | With respect |
|---|---|---|
| I (m.) heat him | kûntûṅguk | **kûndûṅguk** |
| you (f., one) heat it | cu̱ntùṅguk | **ju̱ntùṅguk** |

The ways to show respect:

| | Whom it honours |
|---|---|
| **pitch,** said and not left out (section 3) | **only the listener** (the founder, 28 December 2026) |
| **breath on the last consonant of a pronoun** ([pronouns.md](pronouns.md), section 4) | **the person involved:** *tâth*, he, honoured |
| **the plural for one,** inside a verb | the person involved, where no pronoun stands beside the verb |
| **a front prefix in *ati*** (section 9) | a king or a god, and the favour they grant |

*kûndûṅguk* can also mean "I heat them". The noun or the situation tells which.

## 3. Gender: the pitch of the vowel
Aim has grammatical tone, with the pitches of the Veda. **A person's vowel falls or is low. Every other vowel is raised.**

| | Pitch | Sound | Written | 3rd person, one, with u |
|---|---|---|---|---|
| **masculine** | *dirgha svarita* | the long fall | â | **tû** |
| **feminine** | *anudatta* | low | a̱ | **tu̱** |
| **neuter** | *svarita* | the fall | à | **tù** |
| **everything without gender** | *udatta* | raised | not marked | roots, prefixes, suffixes, h of "no object" |

- All six rows and all four columns take gender, so "I" can be masculine, feminine or neuter.
- **Gender may be left out** (28 December 2026), in verbs and in nouns, and in hollow roots, but not in describers (section 10) or extra persons (section 12), nor in pronouns ([pronouns.md](pronouns.md)). The vowel is then raised, like everything without gender: *kuntuṅguk*, I heat him, her or it.
- **But saying it is much preferred.** It is the mark of respectful and literary speech. **The respect is for the listener, and only the listener** (the founder, 28 December 2026), who need not have a part in the sentence. What each pitch means is still gender.
- **Why masculine is not *udatta*:** then *takanta* could be the root takat with a suffix, or a describer with "him" (section 10). Now a listener who hears a fall or a low pitch knows it is a person.
- *Dirgha svarita* is a kind of fall here, not extra length. A short vowel stays short, so *shunya* and *guna* stay apart.
- When a grade has two vowels, as in aha, the pitch is written on the first.
- The accent marks are Claude's choice.

**On a thing without life, the pitch is its size** (the founder, 28 December 2026):

| Pitch | A living being | A thing | |
|---|---|---|---|
| **masculine** | he | **big** | **rambŭtâ**, a big sun |
| **feminine** | she | **small** | **rambŭta̱**, a small sun |
| **neuter** | | **size not said** | **rambŭtà**, a sun |

Hindi does the same with some nouns: *ḍibbā*, a box, and *ḍibiyā*, a small box\*. In Aim it works on every thing, in nouns, verbs and pronouns: **tâk**, this big one. In the examples on these pages the pitch is there to show the form.

## 4. Tense: which vowel
The seven vowels a, i, u, r̥, l̥, ĕ, ŏ (the Semitic shift) are the seven tenses:

| Vowel | It means | Tense | Sanskrit *lakara* |
|---|---|---|---|
| **a** | source, where it came from | **past** | *laṅ* |
| **u** | unfolding | **present** | *laṭ* |
| **i** | will | **future** | *lṛṭ* |
| **r̥** | a flash, all at once | **aorist**: it happened, once | *luṅ* |
| **l̥** | stillness | **perfect**: it is done and stands | *liṭ* |
| **ĕ** | a with i: the future (i) seen from the past (a) | **conditional**: would (28 December 2026) | *lṛṅ* |
| **ŏ** | a with u: from the past (a) into the present (u) | **continuing**: has been doing, keeps doing (28 December 2026) | none |

Nothing here has to be learned by heart: each tense is what its vowel already means. Six of Panini's ten *lakaras* are in this table. The command (*loṭ*) is *ħi-*, the wish and duty (*liṅ*) *ħĕ-* and *ħl̥-*, and the Vedic *leṭ* *ħa-* (section 8). *Luṭ*, the future on a set day, is the pair i, r̥ (below).

So five tenses are single vowels, and two are made from them: ĕ (a with i) and ŏ (a with u).

### Two vowels, two points in time
The vowels of the subject and object **need not agree.** The subject's vowel says **when, seen from now.** The object's vowel says **when, seen from that moment.**

| Subject | Object | Together |
|---|---|---|
| u, present | u, present | is doing |
| a, past | l̥, perfect | had done |
| i, future | l̥, perfect | will have done |
| a, past | i, future | was going to do |
| ĕ, conditional | ĕ, conditional | would do |
| ĕ, conditional | l̥, perfect | would have done |
| i, future | r̥, once | **shall do, on the day set** (*luṭ*, 28 December 2026) |

**This is the default set. Any other pair may be used too** (28 December 2026), and it means what its two halves say: r̥, u is "begins to do". A pair may be given a name, but never a meaning that its halves do not have. More in [vowel-pairs.md](vowel-pairs.md).

The same vowel twice means the plain tense. With no object, h still carries the vowel.

### Would, and if
- **ĕ is "would"** because that is what its two parts say: *he said he would come* is the future, seen from the past. Sanskrit builds its conditional the same way: the future stem with the past augment a-, *abhaviṣyat*, it would be\*.
- **For an "if" that is not real, both verbs take ĕ:** *if he would come, I would see him*. The first one is the condition.
- For an "if" that may really happen, *ġa-* is used (section 9).

| Word | Pieces | Meaning |
|---|---|---|
| **tĕ̂ṁhĕṅguk** | tĕ̂ + ṁ + hĕ + ṁ + guk | he would heat |
| **tĕ̂ṁhl̥ṅguk** | tĕ̂ + ṁ + hl̥ + ṁ + guk | he would have heated |
| **tŏ̂ṁhŏṅguk** | tŏ̂ + ṁ + hŏ + ṁ + guk | he has been heating |

## 5. The five grades
**One line builds them all: the vowel, short or long; then the same with a in front, short or long.**

| | *Shunya* | *Guna* | *Vriddhi* | *Adhika*, two forms | *Ati* |
|---|---|---|---|---|---|
| **a in front** | none | none | short | **long**, or short | long |
| **the vowel** | short | long | short | short, or **long** | long |
| **a** | a | ā | aha | āha, ahā | āhā |
| **i** | i | ī | ai | āi, aī | āhī |
| **u** | u | ū | au | āu, aū | āhū |
| **ĕ** | ĕ | e | ahĕ | āhĕ, ahe | āhe |
| **ŏ** | ŏ | o | ahŏ | āhŏ, aho | āho |
| **r̥** | r̥ | r̥̄ | ar | ār, rā | ārā |
| **l̥** | l̥ | l̥̄ | al | āl, lā | ālā |

- ***Ati* always has h in the middle:** ā + h + the long vowel (the founder, 28 December 2026; it was *āī, āū*). Only r̥ and l̥ use their own r and l.
- a, ĕ and ŏ would lose themselves beside the a, so h holds them apart in the other grades too. r̥ and l̥ become plain r and l beside a. Their second *adhika* turns the letters round, **rā, lā**, and their *ati* is long on both sides, **ārā, ālā** (28 December 2026).
- **ar, ār, al, āl take ŭ after them** before ṁ and before a root: *kârŭṅguk*. At the end of a word they take ă, as every consonant does: *hakantară*, and *hakantārră* where the vowel is long. The r and l then never crash into the next consonant.
- The founder's *e and *o are taken as ĕ and ŏ, and his iA as aī, to match his aU.
- These names are Aim's own. Sanskrit *guna* turns i into e; here it makes i long.

**What they mean**
- ***Adhika* on the subject is passive and causative** (28 December 2026):

| | Long part | a | i | u | ĕ | ŏ | r̥ | l̥ |
|---|---|---|---|---|---|---|---|---|
| **passive** | the a in front | āha | āi | āu | āhĕ | āhŏ | ār | āl |
| **causative** | the vowel | ahā | aī | aū | ahe | aho | rā | lā |

The founder gave the passive, *tāu-*. The causative is then the other form.

- **The other grades** (decided 28 December 2026):

| Grade | On the subject | On the object |
|---|---|---|
| *shunya* | plain | plain |
| *guna*, held longer | **wants to** | **can**: ability only. "Must" is *ħai-* (section 8) |
| *vriddhi*, "growth" | **does it strongly**, again and again | it is affected **wholly**: eat *up*, burn *down* |
| *adhika*, long a | **passive** | **middle**: back to the doer's own good (28 December 2026) |
| *adhika*, long vowel | **causative** | **reflexive**: on the doer. With a real person as the object: **each other** |
| *ati*, "beyond" | **the next verb has a new subject** | the action goes on **to someone else**: for him, to her |

### Two grades at once
One vowel holds one grade. To say two things, such as "wants to" and passive, **use the vowel twice, joined by a glide** (28 December 2026):

**consonant + vowel in the first grade + glide + the same vowel in the second grade**

| Vowel | Its glide |
|---|---|
| a, i, ĕ | y |
| u, ŏ | w |
| r̥ | r |
| l̥ | l |

| Pieces | Subject | Meaning |
|---|---|---|
| k + ū + w + āu, with the long fall | **kū̂wāu-** | I (m.) want to be ...ed (present) |
| t + ī + y + aī, low | **tī̱yaī-** | she will want to make someone ... |

- The first grade takes in the second: *wants* (*to be heated*). The other order says that the wanting itself is passive.
- The glides follow Sanskrit, where i becomes y, u becomes व (Aim's w), r̥ becomes r and l̥ becomes l. a takes y.
- The pitch is written once, on the first vowel.

## 6. Voice

| | How |
|---|---|
| **passive** (*karmani*) | *adhika* with the long a. The object moves up to the subject's place. In the object's place stands **h if no doer is named, or the doer** (28 December 2026) |
| **causative** | *adhika* with the long vowel |
| **middle** | *adhika* with the long a, on the object: **kûṁhāuṅguk**, I heat for my own good |
| **reflexive** | *adhika* with the long vowel, on the object: **kûṁhaūṅguk**, I heat myself |
| **each other** | the reflexive, with a real person as the object: **kûnta̱ūṅguk**, she and I heat each other |
| **motion and others** | a second verb without a person, beside this one (section 10) |

**Who did it, in a passive** (28 December 2026). The place that the object left is free, so the doer can take it:

| | Pieces | Word | English |
|---|---|---|---|
| no doer named | tā̱u + ṁ + hu + ṁ + guk | **tā̱uṁhuṅguk** | she is heated |
| the doer named | tā̱u + ṁ + tû + ṁ + guk | **tā̱untûṅguk** | she is heated **by him** |
| and with what | tā̱u + ṁ + tû + ṁ + tr̥̀ + ṁ + guk | **tā̱untûntr̥̀ṅguk** | she is heated by him **with it** |
| the thing as a hollow root | tā̱u + ṁ + tû + ṁ + gr̥̂tr̥kŭ + ṁ + kat | **tā̱untûṅgr̥̂tr̥kŭṅkat** | she is done by him **with heat** |

- The long a on the subject says that it is a passive, so the second person cannot be taken for the object.
- **By him and with it stay apart:** the doer is the second person. The means is an extra person with r̥ (section 12), or a noun in r̥ beside the verb.
- The second vowel keeps its colour and flavour, as in every verb: **tā̱untū̂ṅguk**, she can be heated by him.
- The same words would be active without the long a: *tu̱ntûṅguk*, she heats him.

The subject's grade says who drives the action, and the object's grade says where it lands. The two mix freely: 6 x 6 = 36 stems ([vowel-pairs.md](vowel-pairs.md)). **How several grades work together** is in [colour-and-flavour.md](colour-and-flavour.md): each works on its own place, the subject takes in the object, and each happens at the time of its own vowel.

## 7. Not
**ʕ at the very front,** like the Sanskrit augment *a-*: ʕa + ṁ + the whole verb, *ʕaṅkûntu̱ṅguk*, I do not heat her. It takes all seven vowels and every grade, as the other front prefixes do (section 9): *ʕu-*, not yet; *ʕl̥-*, never.

**On the verb it denies what happens. On a pronoun beside the verb it denies the person,** for stress: **ʕantât tûntu̱ṅguk**, it is not he who heats her. On both, the two cancel, for wordplay in poetry ([front-prefixes.md](front-prefixes.md)).

## 8. Willing: let, may, should
**ħi- stands in the subject's place and does the willing. Whoever should act stands right after it, in the object's place** (28 December 2026). English does the same: in "let *him* go", *him* is the object of "let".

**ħi + ṁ + who should act + (ṁ + what it is done to) + ṁ + root**

| Who should act | Pieces | Word |
|---|---|---|
| you (f., one) | ħi + ṁ + cu̱ + ṁ + guk | **ħiñcu̱ṅguk**, heat! |
| you (f., many) | ħi + ṁ + ju̱ + ṁ + guk | **ħiñju̱ṅguk**, heat! |
| we (m., many) | ħi + ṁ + gû + ṁ + guk | **ħiṅgûṅguk**, let us heat |
| he | ħi + ṁ + tû + ṁ + guk | **ħintûṅguk**, let him heat |
| you (f., one), it | ħi + ṁ + cu̱ + ṁ + tù + ṁ + guk | **ħiñcu̱ntùṅguk**, heat it! |
| not | ʕa + ṁ + ħi + ṁ + cu̱ + ṁ + tù + ṁ + guk | **ʕaṁħiñcu̱ntùṅguk**, do not heat it! |

- **Every person, number and gender** can stand there, so one form does the work of let, may and should.
- **Why ħi-:** ħ is constriction and i is will: the will is pressed on someone, and binds them. (It was *hi-* first; h now marks an empty place.) Sanskrit has the close sound *-hi* for commands, as in *śṛṇuhi*, hear!\*
- **ħi- has no pitch of its own.** It is not a person. The person after it has one, and keeps it when a second person follows.
- **What it is done to** comes next, as an extra person with the vowel u, which is "what it is done to" in a noun too. Unlike the other extra persons, this one is everyday speech.

### The vowel of ħ: which kind of willing (decided 28 December 2026)
Each kind follows from what the vowel already means.

| | The vowel means | Kind | English | In Sanskrit\* |
|---|---|---|---|---|
| **ħi** | will | command | do! let him | *loṭ* |
| **ħu** | opening out | permission | may, is allowed to | *loṭ*, *liṅ* |
| **ħl̥** | stillness, what stands | duty, a standing rule | should | *vidhi-liṅ* |
| **ħĕ** | will at its source | wish | would that, if only | *liṅ* |
| **ħŏ** | growth | blessing | may you prosper | *āśīr-liṅ* |
| **ħa** | source | intention, from the speaker | shall | *leṭ* |
| **ħr̥** | a flash | at once, with no time said | now! | the injunctive |

### The grade of ħ: how strongly, and with how much respect
**The five grades show degree, respect, or both** (28 December 2026).

| Grade | It shows | From *ħi* | Use |
|---|---|---|---|
| *shunya* | plain | **ħi** | do |
| *guna* | force: gently | **ħī** | please do |
| *vriddhi* | force: firmly | **ħai** | you must |
| *adhika*, long a | respect: upwards | **ħāi** | to someone above you: I ask you, sir |
| *adhika*, long vowel | its mirror: downwards | **ħaī** | to a child or a close friend: go on, do it |
| *ati* | respect: beyond | **ħāhī** | to a king or a god: a prayer |

- Every vowel of ħ has these forms: *ħŏ*, may you prosper; *ħāho*, the same as a prayer.
- ***ħāhī* is what you ask of a god. *ʔāhā-* (section 9) is what they give.**

### The person after it keeps its own tense and voice

| Word | Pieces | Meaning |
|---|---|---|
| **ħl̥ntuṅguk** | ħl̥ + ṁ + tu + ṁ + guk | he, she or it should heat |
| **ħl̥ntâṅguk** | ħl̥ + ṁ + tâ + ṁ + guk | he **should have** heated |
| **ħŏntā̂uṅguk** | ħŏ + ṁ + tā̂u + ṁ + guk | may he **be heated** |

### Three kinds of wanting, kept apart
| | Who wants it | How | Example |
|---|---|---|---|
| **wants to** (desiderative) | the one who acts | *guna* on the subject (section 5) | tū̂ṁhuṅguk, he wants to heat |
| **if only** (wish) | the speaker | ħĕ | ħĕntûṅguk, if only he would heat |
| **let him** (command) | the speaker, and expects it to happen | ħi | ħintûṅguk, let him heat |

## 9. The front prefixes: one machine (28 December 2026)
**consonant + vowel in a grade + ṁ** (for a feeling, **vowel + ḥ**). Three choices build every front prefix, and each choice has one fixed meaning. The full page is [front-prefixes.md](front-prefixes.md).

| Choice | What it says |
|---|---|
| **consonant** | what the speaker does: ħ wills, q asks, γ knows, ġ doubts, ʔ gives a reason, ʕ says no, ḥ lets a feeling out |
| **vowel** | which way: a from what is there, i ahead, u open, r̥ all at once, l̥ settled, ĕ only in the mind, ŏ going on |
| **grade** | how much, and to whom: plain, softly, with force, to someone honoured, to someone close, to or from a god or king |

| Word | Meaning |
|---|---|
| **qaṅkûntu̱ṅguk** | do I heat her? |
| **qahaṅkûntu̱ṅguk** | do I *really* heat her? |
| **γuntûntu̱ṅguk** | he heats her, I am told |
| **ġantûntu̱ṅguk** | if he heats her |
| **ġuntûntu̱ṅguk** | maybe he heats her |
| **ʔantûntu̱ṅguk** | because he heats her |
| **ʔintûntu̱ṅguk** | so that he heats her |
| **ʕl̥ntûntu̱ṅguk** | he never heats her |
| **astûntu̱ṅguk** | how he heats her! (aḥ + tû) |
| **ogûntu̱ṅguk** | how we heat her! (aḥ + gû) |
| **ʔaṁhaguṅka** | because of having heated |

- **A word that opens with a vowel is a feeling:** ḥ stands after its vowel, since at the start of a word it would only be heard as h. It takes the shape of the next sound, so it needs no ṁ.
- **They may be stacked. The first takes in the rest:** *γuṁʕantûntu̱ṅguk*, I am told that he does not heat her; *ʕaṁγuntûntu̱ṅguk*, I am not told that he heats her.
- **Why in front:** everything the speaker adds is in one place, and the listener knows from the first sound that a question is coming.
- **Royal and divine favour** needs no suffix of its own: it is *ʔāhā-*, "because of what is beyond".
- For an "if" that is not real, both verbs take ĕ (section 4).

## 10. Forms without a person
For "having done", "while doing" and the like. **They are participles with h in the person's place** (28 December 2026): h is lack of person, as it is for an empty object.

**h + the subject's vowel + root with its nasal + the object's vowel**

The two vowels show tense and stem as in any verb. The same vowel twice is the plain tense.

| Form of *kat* | Vowels | Meaning |
|---|---|---|
| **hakanta** | a, a: past | having done |
| **hukantu** | u, u: present | while doing |
| **hikanti** | i, i: future | about to do, in order to do |
| **hr̥kantr̥** | r̥, r̥: aorist | on doing it, once |
| **hl̥kantl̥** | l̥, l̥: perfect | once it is done |
| **hĕkantĕ** | ĕ, ĕ: conditional | if one did it |
| **hŏkantŏ** | ŏ, ŏ: continuing | having been doing |
| **hāhakanta** | a passive, a | having been done |
| **hahākanta** | a causative, a | having made someone do |
| **hāukantu** | u passive, u | while being done |
| **hakantāha** | a, a middle | having done it for one's own good |
| **hakantahā** | a, a reflexive | having done it to oneself |

- **No ṁ after h here.** With ṁ it would be the object of a whole verb.
- **A whole verb still needs a subject.** h in the person's place makes a form without a person, never a sentence. **Such a form always leans on a whole verb in the same sentence** (the founder, 28 December 2026): *having heated it, he goes*.
- The rule is the founder's. The English meanings are Claude's glosses of it.
- Not, prefix and suffix still work.
- **Copying a syllable has no job now.** It made these forms until this rule, and is free for something else. *kakat* is an ordinary root.

### Auxiliaries: a second verb without a person
**An auxiliary never joins the main verb. It is a form without a person, in the same sentence** (the founder, 28 December 2026). *guk* is heat, and *gam* an example for "go" (the real word is *yuk*):

| Sentence | Meaning |
|---|---|
| **hugammu kûntu̱ṅguk** | going, I (m.) heat her: I heat her on the way |
| **hagamma kûntu̱ṅguk** | having gone, I heat her |
| **higammi kûntu̱ṅguk** | about to go, or in order to go, I heat her |

- **Nothing new is needed.** Its two vowels say when, and which voice and stem, as in the table above. The main verb holds the persons.
- **Any root can be one,** so there is no list of auxiliaries to learn. More than one may stand in a sentence.

### Describers: adjectives and participles
**These belong to the higher register.** Everyday speech uses a noun as an adjective or adverb instead ([nouns.md](nouns.md)).

**The same shape, with a real person in place of h.**

**person + root with its nasal + vowel**

| Pieces | Word | It goes with |
|---|---|---|
| ha + kant + a | **hakanta** | lack of person: having done |
| kâ + kant + a | **kâkanta** | me (m.) |
| jâ + kant + a | **jâkanta** | you, many (m.) |
| tu̱ + kant + u | **tu̱kantu** | her |
| dà + kant + i | **dàkanti** | them (n.) |

- **A describer goes with the doer,** unless its person carries the passive:

| Word | Pieces | Meaning, if *guk* is "to heat" |
|---|---|---|
| **tâguṅka** | tâ + guk + a | he who **heated** |
| **tā̂haguṅka** | t + āha with the long fall + guk + a | he who **was heated** |

- The consonant agrees with the noun in person and number, and the pitch in gender.
- The person is joined **without ṁ**. With ṁ it would be part of a whole verb.
- **A describer always keeps its pitch** (28 December 2026). So do extra persons (section 12). Without it, *takanta* is both a describer and the root takat with *-a*.
- **A describer never takes a second person and case,** and nor does a verb or a form without a person ([nouns.md](nouns.md), section 7).
- *takanta*, the root takat with the suffix *-a*, and *tâkanta*, a describer, differ only in pitch.
- **The person's vowel is the subject's vowel, and the last vowel is the object's** (28 December 2026). So a describer has every tense and stem that a verb has: *tâguṅkl̥*, he who had heated; *tâguṅkahā*, he who heated himself ([vowel-pairs.md](vowel-pairs.md), section 4).

## 11. Built step by step
The prefix *pa-* is only an example.

| Who and what | Pieces | Word |
|---|---|---|
| I (m.), her, present | kû + ṁ + tu̱ + ṁ + guk | **kûntu̱ṅguk** |
| I (m.), her, had done | kâ + ṁ + tl̥̱ + ṁ + guk | **kântl̥̱ṅguk** |
| the same, not | ʕa + ṁ + kû + ṁ + tu̱ + ṁ + guk | **ʕaṅkûntu̱ṅguk** |
| I (m.), no object | kû + ṁ + hu + ṁ + guk | **kûṁhuṅguk** |
| you two (f.), them (n.) | chu̱ + ṁ + dù + ṁ + guk | **chu̱ndùṅguk** |
| the same, with a prefix | chu̱ + ṁ + dù + ṁ + pa + ṁ + guk | **chu̱ndùmpaṅguk** |
| she, passive, no object | tā̱u + ṁ + hu + ṁ + guk | **tā̱uṁhuṅguk** |
| no person | ha + guk + a | **haguṅka** |
| a describer, for him | tâ + guk + a | **tâguṅka** |

## 12. Extra persons, and roots as persons (28 December 2026)
**For poetry and emphasis.** Plain speech keeps to a subject and an object, and puts the rest in nouns.

### Extra persons
**A verb may take more persons after the object, where it makes sense.** The subject's and object's vowels show time. **An extra person's vowel shows its case, exactly as in a noun** ([nouns.md](nouns.md)):

| Vowel | Role | He, as an extra person |
|---|---|---|
| i | for, to | tî |
| r̥ | with, by means of | tr̥̂ |
| l̥ | in, on, at | tl̥̂ |
| ĕ | from | tĕ̂ |
| ŏ | of | tŏ̂ |

**Its grade works as on a noun** (28 December 2026): *guna* makes a quality, so an adverb or adjective can stand inside the verb: **kûntu̱ṅgr̥̄̂tr̥̄kŭṅkat**, I do her hotly ([colour-and-flavour.md](colour-and-flavour.md), section 5). The higher grades say fully, over, under and beyond ([nouns.md](nouns.md), section 5).

a and u are not used, because the doer and the one it is done to have their own places. The one exception is u after *ħi-* (section 8).

**kû + ṁ + tu̱ + ṁ + tî + ṁ + guk = kûntu̱ntîṅguk,** I (m.) heat her **for him**.

### Roots as persons
**A hollow root may stand in a person's place.** Take the two consonants of a CVC root, such as g-k, and leave the middle open. **The person goes in the middle, with the vowel of the place on both sides of it** (the founder, 28 December 2026):

**C + vowel + person + the same vowel + C**

| Part | It says | Example, g-k |
|---|---|---|
| **the two consonants** of the root | which idea | **g**ata**k** |
| **the consonant in the middle** | who, and how many: any of the 24 persons | ga**t**ak one, ga**th**ak two, ga**d**ak many, ga**dh**ak all |
| **the pitch,** on the first vowel | gender | g**â**tak, g**a̱**tak, g**à**tak |
| **the vowel,** its colour | time, or case for an extra person | g**a**t**a**k past, g**u**t**u**k present, g**i**t**i**k future |
| **the vowel,** its grade | as on any person | g**a**t**a**k plain, g**ā**t**ā**k wants to, g**āha**t**āha**k passive |

- So the thing itself becomes the subject or the object, with its own number, gender, time and grade. This is a noun's ending, moved inside.
- **Every row works,** as on a noun: with k it is "I, the heat", with p "some heat", with b "any heat", with ṯ "the other heat".
- **Every CVC root can do it,** whatever it ends in. Its own consonants are not touched, so each shifted form of a pure root ([shifts.md](shifts.md)) keeps its own hollow form.
- **CVCVC roots can never be hollow** (the founder), as a hollow root has that shape itself. Nor can a compound.
- **The pitch may be left out,** as on verbs and nouns: *gatakŭ-*, gender not said. Saying it is preferred (the founder, 28 December 2026). The person in the middle already shows what it is. An extra person has no such sign and keeps its pitch: without it, *ti* could be "for him" or a prefix.
- This does not break the rule that a root's vowels are never touched. That rule is about the root the verb is built on. A hollow root has no vowel of its own.
- **It means the root before any vowel narrows it.** *guk*, *gik* and *gāk* are one pure root ([roots.md](roots.md)), and all become g-k. If the vowel matters, say the root as a noun beside the verb.
- **This is for poetry, metre and literature only.** That is why a wider meaning is no problem: everyday speech uses the full noun, which is exact.

**It joins with ŭ alone** (the founder, 28 December 2026). *gâtak* becomes **gâtakŭ-**. A nasal before the last consonant says that something comes after the root. Here nothing does, as the person is inside.

| Pieces | Word | Meaning, if g-k is heat and *kat* is to do |
|---|---|---|
| gâtakŭ + ṁ + ta̱ + ṁ + kat | **gâtakŭnta̱ṅkat** | the heat did her |
| kû + ṁ + tu̱ + ṁ + gr̥̂tr̥kŭ + ṁ + kat | **kûntu̱ṅgr̥̂tr̥kŭṅkat** | I (m.) do her **with heat** |

- **Tested** ([hollow_middle.py](claude-proposals/tests/hollow_middle.py)): 34 roots, 24 persons and 42 vowel forms give 34,272 hollow forms, all different. In 7,550,720 words, with long roots that look the same (*gatak, gutuk*), none has two readings. With every pitch left out, none of 7,339,040.

## 13. To be, to have, to become
**Decided by the founder, 28 December 2026.**

**The standard way has no verb.** A noun already holds its person, so it can be a whole sentence:

| | Aim | Word by word |
|---|---|---|
| **I am the heat** | **guṅkŭkâ** | heat-I |
| **I am not the heat** | **ʕaṅguṅkŭkâ** | not heat-I |
| **the sun is hot** | **rambŭtà guṅkŭtò** | sun, hot one |
| **there is a sun** | **rambŭtà** | a sun |
| **I have a sun** | **kŏ̂k rambŭtà** | of me, a sun |

**There are also three verbs,** for stress, for poetry, for time, and as auxiliaries. *lul* be, l-l, a hold of holding; *luk* have, l-k, a hold of matter; *ruk* become, r-k, a change of matter ([core-words.md](core-words.md)).

| | Aim | |
|---|---|---|
| **be** | **kûṁhuṁlul** | I am, I do exist |
| **be,** past | **guṅkŭkâ kâṁhaṁlul** | I was the heat |
| **have** | **rambŭtù kûntùṁluk** | I have a sun, I hold it |
| **become** | **guṅkŭkâ kûṁhuṁruk** | I become the heat |
| **as auxiliaries** (section 10) | **hululnu, huluṅku, huruṅku** | being, having, becoming |

**Other ways to say it are allowed,** each with its own colour of meaning:

| Pattern | Aim | Word by word |
|---|---|---|
| Malayalam *ennidam X uṇṭŭ* | **kl̥̂k rambŭtà tùṁhuṁlul** | at me a sun is: I have it with me |
| Malayalam *ennāl Y iyalum* | **kr̥̂k tā̀uṁhūṅkat** | by means of me it can be done: I am able to |
| Sanskrit *mama kr̥te X vartate* | **kîk rambŭtà tùṁhuṁlul** | for me a sun is: it is there for my sake |

**A subject may stand in another case than the doer's** (the founder, 28 December 2026). This is how Aim says what happens to someone without their doing it. The case keeps its usual meaning, so the seven need no list:

| Case | The person is | Example | |
|---|---|---|---|
| **a** | the doer | **kâk** | I do it |
| **i** | the one it comes to | **kîk guṅkŭtà** | to me, heat: I feel hot (*mujhe garmī lagtī hai*) |
| **ĕ** | where it came from, unmeant | **kĕ̂k tàṁhaṅguk** | from me it heated: I did not mean to |
| **r̥** | the means | **kr̥̂k tā̀uṁhūṅkat** | by me it can be done: I am able to (*ennāl*) |
| **l̥** | where it is | **kl̥̂k rambŭtà** | at me, a sun: I have one with me (*ennidam*) |
| **ŏ** | the owner | **kŏ̂k rambŭtà** | of me, a sun: I have one |

## 14. The order of words
**Aim has no fixed order. The neutral one is subject, object, verb. Every other order is allowed, and is emphatic** (the founder, 28 December 2026).

| Order | Aim | |
|---|---|---|
| **neutral** | **rambŭtâ guṅkŭtu̱ tûntu̱ṅkat** | the sun does the heat |
| **emphatic** | **guṅkŭtu̱ rambŭtâ tûntu̱ṅkat** | the *heat* is what the sun does |
| **emphatic** | **tûntu̱ṅkat rambŭtâ guṅkŭtu̱** | the sun *does* it, the heat |

- **The endings carry the roles,** so no order is unclear.
- **What does not move:** the pieces inside a word; *even, only* and the closing of a quotation, which follow their word; and the words that open a clause.

## 15. Still open
Nothing in the verb itself. Tests and older problems found in testing are in [claude-proposals/verb-vowels.md](claude-proposals/verb-vowels.md).

How other languages build a verb: [verb-templates.md](verb-templates.md).

\* General knowledge; still needs a cited source.
