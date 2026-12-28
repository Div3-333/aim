# Vowel pairs: custom tenses, stems and participles

**Decided (28 December 2026).** The idea is the founder's: use the empty places in the vowels, keep the current tenses as the default, and let anyone build more, as the Semitic *binyanim* do. The founder accepted which pair and which grade does what. The basic rules are in [verbs.md](verbs.md).

*guk* stands in for "heat". Items marked * are general knowledge and still need a cited source.

## The machine
A verb already has two vowels, and each one has a **colour** (which vowel: a i u r̥ l̥ ĕ ŏ) and a **flavour** (its grade). See [colour-and-flavour.md](colour-and-flavour.md).

| | On the subject | On the object |
|---|---|---|
| **colour: time** | when, seen from now | when, seen from that moment |
| **flavour: stem** | who drives the action | where the action lands |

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

**Each other** then needs no word of its own, and an auxiliary, a second verb without a person ([verbs.md](verbs.md), section 10), is left for motion and the like.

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

## 5. With no person: h stands there
**One shape for all of them** (the founder, 28 December 2026). The person carries the subject's vowel, the last vowel is the object's, and where there is no person, h takes the place:

**h + subject's vowel + root with its nasal + object's vowel**

| Vowels | Word | Meaning |
|---|---|---|
| a, a | hakanta | having done |
| āha, a | hāhakanta | having been done |
| a, āha | **hakantāha** | having done it for one's own good |
| a, ahā | **hakantahā** | having done it to oneself |
| u, āu | **hukantāu** | while doing it for one's own good |
| a, l̥ | **hakantl̥** | having already done it by then |
| r̥, u | **hr̥kantu** | on beginning to do it |

So nothing is special about these forms: *tâkanta*, he who did; *hakanta*, having done. There is no copied syllable, and no glide between the two vowels. A glide keeps its one job, two grades in one place.

## Beside the binyanim\*

| In Hebrew | In Aim |
|---|---|
| a vowel pattern that is passive (*puʕal, hofʕal*) | the subject's grade |
| *hit-*, reflexive | the object's grade |
| *hi-*, causative | the subject's grade |
| a doubled middle consonant | hardening, still without a meaning |

## How it was tested
`python3 language/claude-proposals/tests/pairs.py describers`, `verbs` or `empty`. All 42 vowel forms (7 vowels, 6 grades).

| Part | Words | With two readings |
|---|---|---|
| participles: every person form with every last vowel, 7 roots, against nouns, verbs, suffixes and forms without a person | 412,489 | **0** |
| verbs: every subject form with every object vowel, one root, a quarter of the object persons | 369,684 | **0** |
| no person: h with every pair of vowels, 8 roots, also with a prefix, or an auxiliary inside the word as it was then, against everything else | 282,248 | **0** |

All three are also 0 when ă is heard as a full a. The test checks that words differ. It cannot check that the meanings feel right.
