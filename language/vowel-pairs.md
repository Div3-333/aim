# Vowel pairs: custom tenses, stems and participles

**Decided (28 December 2026).** The idea is the founder's: use the empty places in the vowels, keep the current tenses as the default, and let anyone build more, as the Semitic *binyanim* do. The founder accepted which pair and which grade does what. The basic rules are in [verbs.md](verbs.md).

*guk* stands in for "heat". Items marked * are general knowledge and still need a cited source.

## The machine
A verb already has two vowels, and each one has a **quality** (a i u r̥ l̥ ĕ ŏ) and a **grade**.

| | On the subject | On the object |
|---|---|---|
| **quality: time** | when, seen from now | when, seen from that moment |
| **grade: stem** | who drives the action | where the action lands |

7 x 7 = **49 tenses**, and 6 x 6 = **36 stems**. Nothing is listed: each one is read from its two halves.

## 1. *Luṭ* is i + r̥
i is the future, and r̥ is once, at a stroke: **it will happen, at its set moment.** In Sanskrit *luṭ* is the future that is not today, often with a day named\*.

**kîntr̥̱ṅguk**, I shall heat her (on the day set). It needs no suffix.

## 2. Middle and reflexive fill the object's empty *adhika*

| Grade | On the subject: who drives it | On the object: where it lands |
|---|---|---|
| *shunya* | the subject | on the object |
| *guna* | wants to | can |
| *vriddhi* | strongly | wholly |
| *adhika*, long a | **passive** | **middle**: back to the doer's good |
| *adhika*, long vowel | **causative** | **reflexive**: on the doer |
| *ati* | the next verb has a new subject | on to someone else |

Middle ("for myself") then mirrors *ati* ("for someone else").

| | Word | Meaning |
|---|---|---|
| **middle** | kûntā̱uṅguk | I heat her, for my own good |
| | kûṁhāuṅguk | I heat, for my own good |
| **reflexive** | kûṁhaūṅguk | I heat myself |
| **each other** | kûnta̱ūṅguk | she and I heat each other: reflexive, with a real person as the object |

**Each other** then needs no word of its own, and the auxiliary is left for motion and the like.

**Stems mix:** kâūṁhaūṅguk, I have myself heated (causative + reflexive). kū̂ṁhaūṅguk, I want to heat myself (desiderative + reflexive).

## 3. Custom tenses
The default set stays as it is. Any other pair is free to use, and says what its halves say:

| Pair | Read as | Meaning | Example |
|---|---|---|---|
| a, u | past, going on then | was doing | kântu̱ṅguk |
| i, u | future, going on then | will be doing | kîntu̱ṅguk |
| u, i | now, still to come | is about to do | kûnti̱ṅguk |
| a, ŏ | past, going on up to then | had been doing | kântŏ̱ṅguk |
| r̥, u | a flash, then unfolding | **begins to do** | kr̥̂ntu̱ṅguk |
| ŏ, r̥ | going on, one stroke at a time | **does again and again**, a habit | kŏ̂ntr̥̱ṅguk |
| l̥, u | it stands, and unfolds | **always does**, a lasting truth | kl̥̂ntu̱ṅguk |

**One guard:** a speaker may give a pair a name, but not a meaning that its halves do not have. Otherwise it would have to be memorised.

## 4. Participles for every stem and tense
**person + root with its nasal + vowel.** The person's vowel is the subject's vowel. **The last vowel is the object's vowel.** So a participle holds everything a verb holds.

| Stem | Person, last vowel | Word | He who ... |
|---|---|---|---|
| active | a, a | tâguṅka | heated |
| passive | āha, a | tā̂haguṅka | was heated |
| middle | a, āha | tâguṅkāha | heated for his own good |
| reflexive | a, ahā | tâguṅkahā | heated himself |
| causative | ahā, a | tâhāguṅka | had someone heated |
| causative + reflexive | ahā, ahā | tâhāguṅkahā | had himself heated |
| desiderative | ū, u | tū̂guṅku | wants to heat |
| active, past perfect | a, l̥ | tâguṅkl̥ | had heated |
| passive, past perfect | āha, l̥ | tā̂haguṅkl̥ | had been heated |
| active, *luṭ* | i, r̥ | tîguṅkr̥ | shall heat, on the day set |

**What this changed.** Before, the last vowel repeated the person's grade (passive with passive). Now each vowel does its own work, as in a verb. The founder's first passive form, *tā̂uguṅka*, is right again: u with the passive, then a.

## 5. With no person: both vowels at the end
There is no person to carry the subject's vowel. **So both vowels stand at the end, joined by a glide** (the founder, 28 December 2026):

**copied syllable + root with its nasal + subject's vowel + glide + object's vowel**

| Vowels | Word | Meaning |
|---|---|---|
| a | kakanta | having done |
| āha | kakantāha | having been done |
| a, āha | **kakantayāha** | having done it for one's own good |
| a, ahā | **kakantayahā** | having done it to oneself |
| u, āu | **kakantuvāu** | while doing it for one's own good |
| a, l̥ | **kakantayl̥** | having already done it by then |
| r̥, u | **kakantr̥ru** | on beginning to do it |

- **The glide comes from the first vowel,** as everywhere: y after a i ĕ, v after u ŏ, r after r̥, l after l̥.
- **One vowel alone is the subject's.** It is enough when the object's vowel would add nothing.
- **After a glide, the last vowel is always the object's.** Two grades of the subject therefore need a third vowel after them: *kakantūvāuvu*, while wanting to be done to (ū wants, āu passive, u the object's plain vowel). Without this rule 700 test forms had two readings.
- **With a person** nothing is added: the person carries the subject's vowel already.

## Beside the binyanim\*

| In Hebrew | In Aim |
|---|---|
| a vowel pattern that is passive (*puʕal, hofʕal*) | the subject's grade |
| *hit-*, reflexive | the object's grade |
| *hi-*, causative | the subject's grade |
| a doubled middle consonant | hardening, still without a meaning |

## How it was tested
`python3 language/claude-proposals/tests/pairs.py describers`, `verbs` or `noperson`. All 42 vowel forms (7 vowels, 6 grades).

| Part | Words | With two readings |
|---|---|---|
| participles: every person form with every last vowel, 7 roots, against nouns, verbs, suffixes and forms without a person | 412,489 | **0** |
| verbs: every subject form with every object vowel, one root, a quarter of the object persons | 369,684 | **0** |
| no person: one, two or three vowels at the end, 5 roots, against suffixes and participles | 186,760 | **0** |

The first two are also 0 when ă is heard as a full a. The third then has 50, all from r̥ and l̥ with a long a, such as *guguṅkārră* and *guguṅkārra*. The test checks that words differ. It cannot check that the meanings feel right.
