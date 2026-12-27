# Vowel pairs: custom tenses, stems and participles

**The idea is the founder's (28 December 2026).** Use the empty places: *luṭ* as one pair of vowels; a grade each for middle and reflexive; the current tenses as the default, with room for anyone to build more, as the Semitic *binyanim* do; and participles for every stem in every tense.
**Not accepted yet: which pair and which grade.** Those are Claude's proposals, kept here until the founder says yes. Today's rules are in [verbs.md](../verbs.md).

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

**kîntr̥̱ṅguk**, I shall heat her (on the day set). It would no longer need a suffix on a noun.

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

**What this changes.** Today the last vowel repeats the person's grade (passive with passive). It would carry the object's grade instead. The passive participle gets shorter: the founder's first form, *tā̂uguṅka*, would be right again.

**With no person** there is one vowel only, and it does the subject's work, as now: *kakantāha*, having been done.

## Beside the binyanim\*

| In Hebrew | In Aim |
|---|---|
| a vowel pattern that is passive (*puʕal, hofʕal*) | the subject's grade |
| *hit-*, reflexive | the object's grade |
| *hi-*, causative | the subject's grade |
| a doubled middle consonant | hardening, still without a meaning |

## Limits
- "Having done it for oneself" has no form without a person yet, because there is one vowel and the middle needs two.
- To put two grades in one place, use the glide ([verbs.md](../verbs.md), section 5).

## How it was tested
`python3 language/claude-proposals/tests/pairs.py describers` and `verbs`. All 42 vowel forms (7 vowels, 6 grades).

| Part | Words | With two readings |
|---|---|---|
| participles: every person form with every last vowel, 7 roots, against nouns, verbs, suffixes and forms without a person | 412,489 | **0** |
| verbs: every subject form with every object vowel, one root, a quarter of the object persons | 369,684 | **0** |

Both are also 0 when ă is heard as a full a. The test checks that words differ. It cannot check that the meanings feel right.
