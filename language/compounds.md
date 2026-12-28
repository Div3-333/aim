# Compounds: a root with a root
**The founder's rules, 28 December 2026.** Everything about joining two whole roots is on this page. *guk* stands in for "heat", *tap* for "stone", *kat* for "deed", *gam* for "go". None of them is a chosen root.

## 1. The form
**root + ă + root, and the consonant after ă is doubled.**

| Roots | Compound |
|---|---|
| tap + guk | **tapăgguk** |
| guk + tap | **gukăttap** |
| kan + tak | **kanăttak** |
| tas + nat | **tasănnat** |
| tap + khat, with breath | **tapăkkhat** |

- **It is the only way to put one whole root before or after another.** There is no root used as a prefix or as a suffix.
- **ă has no meaning.** It is half a beat of a, there so that the word can be said. It is forbidden in a root, so between two roots it can only be this join.
- **Why the doubling:** the consonants of two roots never crash, and the listener hears where the second root begins.
- **At the end of the word** ă comes as after every consonant: *tapăggukă* ([sutras.md](sutras.md)).

## 2. The meaning: the last root leads
**The last root says what the thing is. The one before it says which kind.**

| Compound | Reads as |
|---|---|
| **tapăgguk** | heat of the stone kind |
| **gukăttap** | stone of the heat kind |

- **Why the last:** the rest of the word already works so. A prefix sets the scene for what follows, and the endings stand on the last root.
- **English and Sanskrit agree:** a *houseboat* is a boat, a *boathouse* is a house. In Sanskrit this is the *tatpurusha*, whose second part is the head ([1]).
- **Three roots or more:** each one says which kind of the next. **tapăggukăkkat** is a deed of the stone-heat kind.

## 3. What goes where
**Once joined, a compound is treated as one root.** Everything that a root can carry stands at its outer edges.

| What | Where | Example | Meaning |
|---|---|---|---|
| **number, gender, case** | on the last root, once for the whole | **tapăgguṅkŭdû** | many stone-heats, done to |
| **a new word class** (*guna*) | the same | **tapăgguṅkŭto** | of the stone-heat kind, an adjective |
| **a further ending** | v, as on any noun | **tapăgguṅkŭtovŭtû** | the one that is so, done to |
| **a short suffix** | on the last root, with its nasal | **tapăgguṅkati** | |
| **a short prefix** | in front of the whole, with ṁ | **santapăgguk** | |
| **not, asks** | in front of the whole | **ʕantapăgguṅkŭpâ** | no stone-heat |
| **in a verb** | in the root's place, after the persons | **kûntu̱ntapăgguk** | I stone-heat her |
| **a describer** | in the root's place | **tâtapăgguṅka** | he who stone-heated |

- **The first root takes no ending.** Its number and gender are not said.
- **The vowels of both roots stay as they are,** and each root keeps its own set, chosen by its own first consonant ([sets.md](sets.md)).
- **Either root may shift** inside its own family, which changes its element ([shifts.md](shifts.md)).
- **A compound is never hollow.** Only a single CVC root can be ([verbs.md](verbs.md), section 12).

## 4. What is not a compound

| | Form | Why it is different |
|---|---|---|
| **an infix** | gĭtapyuk | the inner root changes one layer of the outer one (sutra 4) |
| **a prefix or suffix** | saṅguk, guṅkati | a short piece, not a whole root (sutras 2 and 3) |
| **an auxiliary** | hugammu kûntu̱ṅguk, going, I heat her | a second verb without a person, a word of its own. It never joins the main verb ([verbs.md](verbs.md), section 10) |
| **a hollow root in a verb** | gâtakŭnta̱ṅkat, the heat did her | the root stands as a person (section 12 there) |
| **two things side by side** | guṅkŭtâ tr̥̀ṭ tampŭtâ | neither leads, so they are two words with *and* ([pronouns.md](pronouns.md)) |

## 5. Tested
[compounds.py](claude-proposals/tests/compounds.py): every small root with every other, three roots, long roots, prefixes, suffixes, nouns, describers, hollow roots and verbs. 2,132,837 words, **none** with two readings, also when ă is heard as a full a. An infix inside one root of a compound is not tested yet.

## 6. Still to decide
**The founder wants compounding to rest on the richer forms of Proto-Indo-European.** How Aim can build each of them is proposed in [compound-ties.md](claude-proposals/compound-ties.md).

[1] [Sanskrit compound](https://en.wikipedia.org/wiki/Sanskrit_compound), Wikipedia, which cites Burrow, *The Sanskrit Language*, and Whitney. The books themselves were not checked.
