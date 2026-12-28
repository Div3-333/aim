# History: every version, and why it changed

Nothing is thrown away. The code beside each version is a commit that holds it. To see it in full, open `https://github.com/Div3-333/aim/commit/` followed by the code.
All of this happened on 27 December 2026, unless a row says otherwise.

## Sutra 4, the infix
Shown with *tap* and *ata* in the root *guk*. "Clashes" are test words with two readings. The tests grew stricter over time, so compare counts only inside one row.

| | Whose | Slot 1, slot 2 | Vowel first | Clashes | Why it was replaced | Commit |
|---|---|---|---|---|---|---|
| 1 | founder | gtapḥk, gutapḥk | gatok, by sandhi | 206,656 of 894,752 | the root's vowel was removed, so *guk* and *gak* fell together; ḥ had no vowel to carry it; *gatok* looked like a root | `0247299` |
| 2 | Claude | gtapuḥk, gutapuḥk | gataruk | 0 of 483,360 | the founder: "it produces unpronounceable words" | `0247299` |
| 3 | Claude | gŭtappuk, gutappuk | gataʔuk, guʔatak | 0 of 1,017,632 | never accepted; slots 1 and 2 differ only in ŭ and u | `e24475d` |
| 4 | ChatGPT | gatappuk, gutappuk | left open | 0 of 1,212,704 | it inspired form 5; the borrowed vowel, a, is not the root's own | `53328b1` |
| 5 | founder | gutappuk, gutapuḥk | gatok, gvatak | 53,109 of 1,833,009 | long roots and infixes clashed, and vowels melted together | `a6281e6` |
| 6 | founder | guḥtappuḥk, guḥtapuḥk | gaḥtoḥk, gḥvaḥtak | 21,789 of 1,869,351 | without the doubling, slots 1 and 2 were the same word (481,059 clashes); ḥ stood after a consonant; the founder had a better idea before it was written up | this page only |
| 7 | founder | guḥtappuk, gutapuḥk | gataʔuk, guʔatak | 37,179 of 1,985,721 | replaced by the founder's nasal form, which had fewer clashes on the same test (30,534 against 38,148) | `8393ac3` |
| 8 | founder | guntappuk, gutapuḥk | gataʔuk, gunnatak | 30,534 of 1,822,458 | a nasal before a consonant already marks a prefix (sutra 3), so it had two jobs | `7e69f78` |
| 9 | founder | guttappuk, gutapuḥk | gataʔuk, gunnatak | 30,534 of 1,822,458 | the founder: "getting too complicated". Each case had its own mark, and long roots and infixes needed more fixes | `1f964e6` |
| 10 | founder | gĭtapyuk, guytapĭkŭ | gatok, gvatak, by sandhi (not spelled out) | 131,088 of 2,712,768 | the founder added ʔ for infixes that start with a vowel, so that vowels no longer melt together | `6991926` |
| 11 | founder | gĭtapyuk, guytapĭkŭ | gataʔuk, guʔatak | 47,136 of 2,849,784 | a vowel-first infix had a mark at one end only, so *gataʔatak* had two readings | `e9a325f` |
| **12** | **founder, with Claude's ĭ at the open end** | **gĭtapyuk, guytapĭkŭ** | **gyataʔuk, guʔataykŭ** | 480 of 2,896,440, none with an infix | **current** | see [sutras.md](sutras.md). Now **guytapĭkkă, gyatahuk, guhataykkă**: see "The ending" below |

**The shapes, as the founder wrote them** (h is visarga, ? the glottal stop, n a nasal)

| | Consonant first: slot 1, slot 2 | Vowel first: slot 1, slot 2 |
|---|---|---|
| 1 | CC(VCh)V[remove]C | C(VCV)[sandhi]VC |
| 5 | C(VCVCC)VC, CV(CVCVh)C | C(VCV)VC, CV(VCV)C |
| 6 | C(VhCVC)VhC, CV(hCVCVh)C | C(VhCV)VhC, ChV(VhCV)C |
| 7 | C(VhCVC)VC, CV(CVCVh)C | C(VCV?)VC, CV(?VCV)C |
| 8 | C(VnCVC)VC, CV(CVCVh)C | C(VCV?)VC, CV(nnVCV)C |
| 9 | C(VC[harden]CVC)VC, CV(CVCVh)C | C(VCV?)VC, CV(nnVCV)C |
| 10 | C(iCVCi)VC, CV(iCVCi)C, where i is the half-beat ĭ | already VCV; not spelled out |
| 11 | the same | C(VCV)?VC, CV(?VCV)C |
| 12 | the same | C(iVCV?)VC, CV(?VCVi)C |

**The ending (28 December 2026).** Form 12 closed a heavy last syllable with ŭ (*guytapĭkŭ*). The founder changed it to a doubled consonant and ă (*guytapĭkkă*): easier to say, and ŭ is kept for grammar. Last page with the old ending: `cfeb0f2`. The same day h took the place of ʔ (*gyatahuk*, *guhataykkă*): `828ae48`.

What never changed: the four slots, the layer each one changes, and that bliss is closed to infixes.

## Sutra 1

| Version | Why it changed | Commit |
|---|---|---|
| any one-syllable word closed by ṁ takes the full vowel (*kaiṁ* too) | the founder: not when it starts with a consonant or has a single vowel | `4a09030` |
| only words that begin with a joined vowel | the founder: only when a, i or u, and ṁ join all at once, so that *eṁ* and *oṁ* can exist | `13731f5` |
| ai and au exist nowhere else, so a + e = e | Claude went too far; the founder kept Sanskrit's a + e = ai | `f318b8e` |
| **current** | | `e1d35de` |

## Sutra 2

| Version | Why it changed | Commit |
|---|---|---|
| the last consonant **becomes** the nasal: guk and gug both give guṅ- | the shift on the last consonant was lost before a suffix. The founder put the nasal in front of it instead | `63b1a81` |
| a suffix may end in a consonant | *guṅkat* had two readings; the founder accepted that every suffix ends in a vowel | `bb160e9` |
| a nasal may not stand alone in the middle of a root | the founder lifted the ban, after a test: a lone nasal no longer marks a suffix | `bb160e9` |
| every root takes the nasal before a suffix, so kan gives *kanna* | the founder: not when the last consonant is a nasal. *kanna* was too close to a doubled *kannă* | `2b8b07f` |
| a root that ends in a nasal takes no second one: *kana* | the founder brought the nasal back. Once *kan* alone became *kană*, *kana* was too close to it | `59aaf14` |
| **current:** guk gives guṅk-, gug gives guṅg-, kan gives kann- | | see [sutras.md](sutras.md) |

## Sounds and vowels

| Version | Why it changed | Commit |
|---|---|---|
| i is creation and expansion | expansion was given to u, so that each vowel has its own work | `13731f5` |
| a long vowel stays whole before another vowel, with a glide (ā + i = āyi) | the founder: not needed | `fd7f68f` |
| ĕ and ŏ one beat, e and o two | the founder: half a beat, one beat, and ai and au two | `c648842` |
| x and f are letters | the founder: they are shapes of ḥ | `c648842` |
| the deep row q, ħ, ʕ, ʔ; the gum row ṟ, ṉ | the founder set new rows: ʔ q γ ġ ʕ, and ṯ, ḏ, ṉ; ħ moved to the hisses and ṟ to the holders | `c648842` |
| two gaps in the gum row, no partner for v, none for ṣ | the founder asked for a full grid: ṯh, ḏh, w and ẓ were added | `f4ffb5c` |
| kṣ counted as a letter | the founder: it is a joined pair | `f4ffb5c` |
| 70 sounds | the founder added ĭ, so that infixes can be joined | `1f964e6` |
| ĭ allowed in a root | the founder forbade it, so that ĭ always means an infix | `944b707` |
| q, γ, ġ, ʕ and ŭ allowed in a root | the founder keeps them for grammar, with ʔ, ṁ, ḥ and ĭ | `953563f` |
| y allowed as C2 of CVCVC | the founder: not there, as y marks the edge of an infix | `953563f` |
| h means being, presence; ħ has no meaning | the founder: h is release, ħ is constriction | `953563f` |
| Claude's idea to ban long and joined vowels, and shifted last consonants, in roots | the founder: not needed, as a shifted form means the same however it is made | never on a page |
| only a root's last consonant shifts, and a shift is a grammatical operation (meaning open) | the founder: any consonant of a root shifts. The row keeps its one idea, and the column changes the element. All members are one root. Exact meanings come from case, the grades and stacking | `4f55694` |
| Claude's proposal for shifts: voice = does it, breath = another is involved, nose = a thing, hardening = fully | the same decision: the grid already gives each column its meaning, and the vowels of the persons already do voice and causative, so these would have been second meanings. The page is removed | `4f55694`, claude-proposals/shifts.md |
| Gemini's idea: ʔ in place of y after a front vowel | the founder: not now, as trained speakers can hear the difference | in [gemini-proposals](gemini-proposals/sutra-4-ear.md) |
| Claude's ideas for the added sounds, never accepted: the gum row as the five limits (how much, how, when, why, where), ḻ winding, ṟ a cycle, ḷ carrying, ž illusion, ẓ working out, z commanding | the founder set rules: a sound with a Sanskrit pair is its inverse or shadow, a half-beat vowel is a flicker of its full one, and the rest is from Dravidian or the grid. The limits do not follow the elements, and the partners were not inverses | `e02dac8`, claude-proposals/added-sounds.md |
| the gum row, the partners, ĕ and ŏ have no meaning in a root; ă has none at all | the founder accepted the meanings worked out from his rules: partners and gum row by shadow, half-beats by flicker ([alphabet.md](alphabet.md)) | `834a850` |
| a root is CVC or CVCVC with its vowels: each vowel makes another root, and only the consonants shift (5,776 short roots, 1,663,488 long) | the founder: a pure root is C-C or C-C-C, its grid consonants are column 1 stops, and vowels, voicing and breath are separate operations. 361 short roots and 6,498 long ones now give the same forms ([roots.md](roots.md)) | `899a2f4` |
| all 13 holders and hisses stand in a pure root, and no operation works on them (361 short and 6,498 long pure roots) | the founder: the operation switches them to their partner, where there is one. So ḻ ṟ ḷ ž ẓ z are made and not chosen, and 169 short and 2,197 long pure roots give the same forms ([roots.md](roots.md)) | `7127df9` |
| Claude's first glosses for a vowel in a root, some of them things: "the source of heat" | the founder: consonants are strictly the what, and vowels the how. Now "heat arising" | `7127df9` |
| the two consonants of a short root have no rule for how they go together | the founder accepted: C1-C2 is a C1 of C2 ([roots.md](roots.md)) | `51b8b0b` |
| Claude's proposal: the column of a pronoun's last consonant says how many are at that side (*tàg*, this by us) | the founder: not a useful feature. The last consonant stays a plain stop | `c2f0fe6` |
| the last consonant of a pronoun says whose side X is on: mine, yours, neither, the other's | the founder: it says where X is: right here, in front of my eyes, yonder, out of sight, which, any ([pronouns.md](pronouns.md)) | `f0911fd` |
| that consonant is always plain | the founder: breath honours the person involved, and voice counts the listener in | `f0911fd` |
| *gâṯ, pâṯ, ṭâṯ*, the others of us, someone else, who else; *tùc*, you said this | they rested on the old sides. Now *ṯâp, ṯâṭ*, and *tùc* is "said in front of me" | `f0911fd` |
| pitch honours those in the sentence and the listener | the founder: only the listener | `f0911fd` |
| no rule for *to be*, *to have*, the order of words and stress | the founder decided all four ([verbs.md](verbs.md), sections 13 and 14; [alphabet.md](alphabet.md)) | `f0911fd` |
| pitch is gender only, also on a thing | the founder: on a thing masculine is big, feminine small, neuter not said ([verbs.md](verbs.md)) | `4b45d1d` |
| *when?* is two words, *qantl̥̀ṭ yurṇŭtl̥̀* | the founder: the root for time with the usual *qa-*, one word, *qaṁyurṇŭṭl̥̀* | `4b45d1d` |
| nine small gaps against the Grammar Atlas | the founder answered all nine; most were covered already ([the list](claude-proposals/catalogue-gaps.md)) | `4b45d1d` |
| no word for *just, the very same*, *yes*, *no*, *the more ... the more* | the founder accepted *tàrŭt*, *auṁ*, *ʕaṁ*, and the pair said twice ([pronouns.md](pronouns.md)) | `4687c01` |
| the plain words for the 169 core roots are Claude's proposal | the founder accepted all. The page moved to [core-roots.md](core-roots.md). Fourteen glosses were made fuller or narrower the same day, so that *time, day* and *number* each have one home | `559e281` |
| *lul, luk, ruk, yur, yus* are stand-ins; no root for *again*, day, year, directions | the founder: make roots for the missing core words, accepted without asking. The five fit the rule and are kept. The rest are on [core-words.md](core-words.md) | `559e281` |
| numbers count in tens, and have no words | the same. Claude built them from t-s, to count: the column is the finger, voice the second hand, the vowel the place | `559e281` |
| no rule for the nasal after a partner, ḻ ṟ ḷ ž ẓ z | *naz* and *ruḻ* needed one. Claude: a partner does as its plain sound ([sutras.md](sutras.md)) | `559e281` |
| the examples use *kat, rab, lod, tap, gam, kap*, made before the roots had meanings | the founder: swap them for real ones. *ṭuṭ* do, *gūk* sun, *gl̥c* iron (new, k-c), *kl̥k* stone, *yuk* go, and *kl̥k* for *kap*. Shapes without a meaning (*gutak, takat, tapal, ata*) stay. This page and the older proposals keep the old words | `8b16c84` |
| ʔ may start a root | the founder: ʔ, ṁ and ḥ are forbidden in a root | this page only |

## Grammar and joining (all Claude's proposals)

| Version | Why it changed | Commit |
|---|---|---|
| a, i and u swap to show past, future and present | the founder prefers ablaut here; to be rebuilt | `d3aab20` |
| a compound joins with o when two consonants are the same | ŭ was clearer in the test of form 5 | `e24475d` |
| every compound joins with ŭ | not needed after form 7; then only beside a nasal | `a6281e6` |
| ŭ only after a nasal (Claude) | the founder: always, on 28 December. One rule instead of a special case | `d97b7de` |
| ŭ in every compound | the founder: ă, with the next consonant doubled, so that one rule covers joins and endings and ŭ is kept for grammar | `2b8b07f` |
| ṁ is joining, with no closer meaning | the founder asked whether the joining nasal could have a case. Three ways were compared: one fixed meaning; five nasals for five cases (they are lost, as ṁ takes the row of the next sound); ṁ and ḥ as two joiners (2,778 of 2,352,918 words with two readings). The founder chose one fixed meaning: *what comes before reaches into what comes next* | `e60ea57` |
| **current:** ă in a compound, or a case vowel that says the tie; ṁ has one meaning | | see [sutras.md](sutras.md) |

## Verbs

| Version | Why it changed | Commit |
|---|---|---|
| the root's first vowel shows tense, and its grade shows aspect; seven vowels, four grades (the founder) | five pairs of forms fell together, and the root's vowel lost its own meaning. On 28 December the founder moved the vowels to the subject and object, and added *adhika* | `a62d213` |
| the vowels of the subject and object, five grades, with no meanings yet | the founder added the whole system around it: persons, number, gender by pitch, tenses, voice, not, auxiliaries, forms without a person | `80e67f3` |
| the seven tenses, not yet matched to vowels | the founder accepted the pairs | `63b1a81` |
| Claude's reading: the copied syllable takes a tense vowel (*kat*, *kukat*), and long roots may not repeat their first consonant | the founder: it copies the root's own vowel (*kakat*), and a root built that way simply means the same | `d97b7de` |
| masculine is *udatta* | the founder: *kakanta* would be both "having done" and a describer. Masculine became *dirgha svarita*, and everything without gender is *udatta* | `7486c5e` |
| Claude's proposals: a plain describer goes with the one it happens to, and the passive is the *adhika* with the long vowel | the founder: a plain describer goes with the doer, and the passive has the long a (*tāu-*) | `33dcf66` |
| r̥ and l̥ have one *adhika*, so no causative | the founder accepted rā and lā | `1969064` |
| the vowel at the end shows only tense; Claude proposed a grade there only without a person | the founder: always. One exception less | `1969064` |
| one grade on each vowel | the founder: two are possible, joined by a glide | `68de7b0` |
| feminine is *svarita*, neuter is *anudatta* | the founder swapped them | `496b181` |
| r̥ and l̥ have no *ati* | the founder accepted ārā and ālā | `496b181` |
| gender must be said | the founder: optional, but much preferred, and a sign of respect | `5a837bb` |
| the founder's question: gender in the consonant and number in the pitch, so that nouns need no pitch | not needed: a noun can leave its pitch out as things are | written up in `5a837bb` |
| respect is one of the optional suffixes | the founder: pitch honours everyone, the plural honours the one talked about, and the suffix is kept for royal and divine favour | `1a9a2c0` |
| a verb takes a subject and an object only, each a consonant and a vowel | the founder: extra persons and hollow roots are allowed, for poetry and emphasis | `1a9a2c0` |
| ʔ marks an empty place, *hi-* wills, and h and ħ are allowed in roots | the founder: ʔ is too choppy. h takes its work, ħ wills, and both are kept out of roots | `828ae48` |
| 71 sounds, and a word may end in a bare consonant | the founder: that sounds abrupt. ă, an a of half a beat, is added, so 72 sounds | `6d911b5` |
| a closing ă always doubles the consonant before it: *gukkă* | the founder: only in a heavy syllable, so that hardening can stay | `ca5a951` |
| ă doubles only a heavy ending: *gukă*, but *guytapĭkkă* | the founder: one rule for all. A closing ă doubles the consonant before it, a joining ă the one after it | `2b8b07f` |
| ar, ār, al and āl take ŭ at the end of a word | ă does this now, and ŭ is kept for grammar | `cfeb0f2` |
| a command is a prefix beside a full subject | the founder: the subject of a command is always "you", so *hi-* takes its place | `df407dc` |
| *hi-* takes the subject's place and always means "you" | the founder: any person may stand after it, so that one form does let, may and should | `bcb2483` |
| ĕ on a person is the optative, and *guna* on the object is "can, must" | *hĕ-* now wishes and *hai-* means must. ĕ is free for a new use, and *guna* on the object is ability only | `f2f5208` |
| ĕ on a person has no use | the founder: it is the conditional, "would" | `a5611ce` |
| the grades of h show only force: *hi*, *hī*, *hai* | the founder added respect: *hāi*, *haī*, *hāī* | `ccc6769` |
| ŏ is read as *luṭ*, a second future (Claude's guess) | the founder: ŏ is "has been doing", and *luṭ* is a suffix on a noun | `66eebc3` |
| *luṭ* is a suffix on a noun; middle and reflexive are auxiliaries; only the default tenses are used | the founder: put them in the empty places of the vowels, and let any pair be used. *luṭ* is i, r̥; middle and reflexive are *adhika* on the object | `9a4b2ad` |
| the last vowel of a describer repeats the person's grade (*tā̂uguṅkāha*) | it is the object's vowel now, so that every stem and tense has a participle (*tā̂haguṅka*) | `9a4b2ad` |
| a form without a person has one vowel | the founder: both, joined by a glide (*kakantayāha*) | `9a4b2ad` |
| a form without a person copies the first syllable (*kakanta*), and joins two vowels with a glide (*kakantayāha*) | the founder: put h in the person's place (*hakanta*, *hakantāha*). One shape for every participle, and the copied syllable and two extra rules are gone | `4bbfad3` |
| *ati* of i and u is *āī, āū* | the founder: put h inside it (*āhī, āhū*), so every *ati* sounds alike and stands clear of *adhika* | `f568ce8` |
| question, maybe, how I know, because and if are suffixes, with no sounds yet | the founder left the four free deep sounds to Claude. They stand in front, beside ʕ and ħ, each with a vowel | `f568ce8` |
| three person rows and three columns | the founder: voice with breath is "the other one", the ṭ row is who (relative, or question with *qa-*), the p row is someone or any. ChatGPT had proposed the ṭ row for "the other" and p for someone; Gemini had proposed q or ḥ in front | `f568ce8` |
| the front prefixes are a list: *ʕa-*, and q γ ġ ʔ with a, i, u | the founder: every consonant takes all seven vowels and every grade, each with one fixed flavour, so a prefix is built and not looked up. ḥ joins as the seventh | `4714391` |
| *ʕa-, q, γ, ġ, ʔ* stand straight before the word (*ʕakûntu̱ṅguk*) | with all the grades in use, *ʔahaguṅka* had two readings. Now every one takes ṁ (*ʕaṅkûntu̱ṅguk*) | `4714391` |
| "the other one" does not show number; its pitch is gender | the founder: its pitch is number, because its consonant cannot say it | `4714391` |
| royal and divine favour has a suffix | *ati* on *ʔa-* already says it | `4714391` |
| the feeling prefix is ḥ + vowel + ṁ (*ḥantûntu̱ṅguk*) | the founder: at the start of a word ḥ sounds like h. It is now vowel + ḥ, with no ṁ (*astûntu̱ṅguk*) | `324f270` |
| āḥ before a voiced sound is ār (*ārgûntu̱ṅguk*); ḥ before a hiss and the gum row is open | the founder: the same visarga sandhi as Sanskrit. āḥ loses ḥ (*āgûntu̱ṅguk*), a hiss is the same hiss. Before h, r is kept, because losing it gave 298 test words two readings | `d3b4f84` |
| "the other" shows number only, and its gender nowhere | the founder: it is living or not living. Plain is living, and a nasal before the consonant is not living (*guṅkŭdhâ*, *guṅkŭndhâ*) | `d3b4f84` |
| v is a holder, flowing (water), with w as its partner; v is the glide of u and ŏ (*kū̂vāu-*) | the founder: v is kept only for an ending on an ending. The Sanskrit sound is w, and stays with y, r and l; the glide is w too (*kū̂wāu-*). Roots have 43 sounds at their edges, not 44 | `f664d3a` |
| only ŏ and r̥ have grades on a noun; the grades of a, i, u, l̥ and ĕ are free | *guna* turns every case into a quality (*guṅkŭtā*, a heater), one rule for all seven | `f664d3a` |
| an extra person has a case but no grade | its grade works as on a noun, so an adverb can stand in the verb | `f664d3a` |
| after v comes only a vowel, on any word (*guṅkŭtāvu*, *tâguṅkavu*) | the founder: *guṅkŭtā* is a noun by then, so a new person and case may follow (*guṅkŭtāvŭtû*). They may not on a verb or a participle | `0848b44` |
| the higher grades of every noun vowel are degree: *guṅkŭtāha*, more of a heater | the founder: that makes little sense on a noun. Fully, over, under and beyond now measure power (a), extent (u), enough (i), place (l̥) and likeness (ĕ). The first idea, all five as similes, was turned down: only one vowel should mean that | `d5611bf` |
| "flavour" is used for the vowel and for the grade | the founder: **colour** is the vowel, **flavour** is the grade | `f664d3a` |
| in a passive, h always fills the object's place | the founder: h when no doer is named, or a normal person, who is then the doer (*tā̱untûṅguk*, she is heated by him) | `707eb04` |
| the other one is the fourth column; its pitch is number, and a nasal in front is not living | the founder: the fourth column (depressed consonants) is **all**, and the other one is a row of its own, at the gum. The columns are now one, two, many, all, and pitch is only gender. Neuter is the thing, so the five nasal consonants and the living rule are gone. A pronoun's last consonant tells several others apart. (Claude had offered the gum row for "every one"; ChatGPT had once offered a row for the other one.) | `cb02129` |
| the gum row and the deep row are free for persons | the founder asked if they could be someone and no one. Both can be said already: p, and *ʕa-* over p. The gum row became the other one. **The deep row was not used:** as persons it did test clean (47,214,196 words, none with two readings, pitch kept; the run without pitch did not finish), but then hearing one would no longer tell the listener that it is a front prefix | `cb02129` |
| "no one" and "not all" only on a verb | the founder: *ʕa-* stands before a noun or a pronoun too, and the row and column tell no one (p) from not one (t) | `6495d3e` |
| h is called "no one"; "some" and "any" are one form, p | the founder: h is **lack of person**, and ʕ is **negation**, so the two are not mixed up. The p row reads by its columns: someone, any two, anyone, everyone | `838f9be` |
| a hollow root joins with its nasal and ŭ: *gâtaṅkŭ-* | the founder: drop the nasal. The person in the middle removed the confusion it was there for (*gârŭ-*, g-r or "we"). 7,550,720 words, none with two readings | `838f9be` |
| a hollow root always keeps its pitch | the founder: optional but preferred, as on verbs and nouns. 7,339,040 words with no pitch at all, none with two readings | `838f9be` |
| if the verb holds the person, *ʕa-* goes only on the verb (Claude's rule, to avoid two ways to say one thing) | the founder: it may stand on the verb or on the pronoun, as its place is the stress, so the two are not the same. On both it is positive, for wordplay in poetry | `5e389c5` |
| how "I" and "you" can leave their gender unsaid is open; "or" and "even" need another machine | the founder: the two keep their gender, and "or" and "even" are particles | `cda80ed` |
| a whole root is linked with a full a: *tapaṅguk, guṅkatapa* (Claude's proposal) | the founder: the half-beat ă, as in compounds and wherever a word only needs help to be said: *tapăṅguk, guṅkăttap* | `1dc504b` |
| a root in front is *tapăṅguk*, a root behind *guṅkăttap*, and a compound *tapăgguk*: three ways (Claude's reading) | the founder: putting a root before or after a root is compounding, so it is always *tapăgguk* or *gukăttap*. It also removes the one clash, *kakănnak* (1,125 words) | `6a1799f` |
| an auxiliary is a root inside the verb, between the persons and the main root | the founder: it does not join the main verb. It is a non-finite verb in the same sentence: *hugammu kûntu̱ṅguk*, going, I heat her. The verb has one slot less, and there is no list of auxiliaries | `6a1799f` |
| which root of a compound leads was open; before that, a compound was "two ideas side by side" | the founder: the last root leads. Two ideas side by side are two words with *and* | `a8e574c` |
| the link of a compound is always ă, without meaning | the founder: compounds should rest on the richer PIE forms. ă stays for a tie that is not said, and a case vowel in its place says it (Claude's proposal, accepted) | `cff276a` |
| *guna* on the link of a compound is left out, and the higher grades are only "fully, over, under, beyond" | the founder asked for a more precise use of ablaut for each vowel. *Guna*: the tie holds by nature. Higher: seven scales, one for each vowel (Claude's proposal, accepted) | `d33baf8` |
| forms for *or, even, and, only* were a proposal | accepted by the founder, built by the pronoun machine | `1dc504b` |
| a hollow root shows one, two or many | the founder: all too, as in every other form (*gâṅghŭ-*) | `653e85b` |
| a hollow root shows number on its own last consonant: *gâṅkŭ-, gâṅkhŭ-, gâṅgŭ-, gâṅghŭ-* | any consonant of a root can now shift, so 135 of 225 forms had two readings. The founder put the person in the middle, with the vowel on both sides: *gâtaṅkŭ-*. It now shows any person, and works for every CVC root. CVCVC roots are never hollow | `253f331` |
| **current** | | see [verbs.md](verbs.md) |

## Settled on 28 December 2026, after a full reread

| Version | Why it changed | Commit |
|---|---|---|
| Sanskrit sandhi with RUKI for the added n | the founder: leave s as it is; the rule adds little value here | `28a8e16` |
| the flavours of the four ways to join roots were Claude's proposal | the founder accepted them | `28a8e16` |
| some lines were marked "(reading)", to be checked | the founder: the readings are correct | `28a8e16` |
| a hollow root does not show number | the founder: voice or breath can show it. Which consonant is open | `28a8e16` |
| the speaker says which set a root is read by, or the topic does (Claude's proposal) | the founder: the row of the first consonant decides, so nothing has to be said or added | `8b4cf19` |
| number on a hollow root's first consonant (the founder's first thought) | *g-k* would also be many k-k: 468 of 1,144 forms had two readings. The founder chose the last consonant, with none | `f867a0c` |

## Nouns

| Version | Why it changed | Commit |
|---|---|---|
| the person as a suffix, then a second suffix for case (the founder's plan) | the founder agreed that the person's vowel can carry the case, so one suffix is enough | `496b181` |
| calling someone is the bare root (Claude's reading) | the founder: it takes ĭ | `20969bc` |
| comparison uses the higher grades, but which is which was open. A simpler choice (*vriddhi* more, *ati* most) was offered | the founder chose the full set, because it covers both comparison and degree | `bc0c0e3` |
| *as hot as* puts the other thing in the case of r̥, "with" (Claude's suggestion, never a rule) | the founder wanted something more elegant. It is ĕ in *vriddhi*, "just as": *rambŭtahĕ guṅkŭto*. The group in "hottest of all" was accepted in l̥ | `1f4dc8c` |
| no pronouns or pointing words | the founder: person consonant + case vowel with the gender pitch + a last consonant, as a word of its own. For the last consonant Claude compared the five persons (whose side it is on), the holders (l near to y far, but no "which" or "any") and the deep row (what is known, not how far). The founder chose the persons | `b9e69f4` |
| particles from pronouns, as two lists of English words, each with a grade found for it (Claude) | the founder: give the machine, not examples. Read strictly, some words did not follow: "when" as *guna* of l̥ (that makes a noun), "although" as i, under (it ran backwards; it is a, under), "after" as l̥, beyond (it is *over*, the mirror of before), "only", "even", "but" and "or" | `4aaaec0` |
| the grades on a pronoun work as on a noun, where a u i stay nouns | the founder accepted that they measure the tie, as a pronoun has no root. *Guna* makes a new word on all seven | `cb02129` |
| no quotation mark | the founder: a clause that ends in ṯ, what another said, can be a quotation particle. Claude added that ṭ may open it, as ṭ already means "the next clause names it" | `653e85b` |
| ṭ may open a quotation; other cases of ṯ after the words; nested quotations close from the inside out (all Claude's) | the founder: no particles with overlapping uses, no needless complication. ṭ already means "that ...", and "going by what was said" came close to *γu-*. Only *tùṯ* (and *tùc*) quotes | `bf6c7d9` |
| **current** | | see [nouns.md](nouns.md) and [pronouns.md](pronouns.md) |

## The script (28 December 2026)

| Version | Whose | Why it was replaced | Commit |
|---|---|---|---|
| extended Devanagari | the founder's idea, Claude's signs | the founder wanted to try Brahmi. The page is kept: [script-devanagari.md](claude-proposals/script-devanagari.md) | `4401f2a` |
| Brahmi with Aramaic | founder | the founder: "actually swap the aramaic with hebrew" | never drawn |
| Brahmi for roots, Hebrew for grammar. A Hebrew letter held no vowel | founder, with Claude's signs | the founder: "can we make hebrew letters recieve brahmi diacritics" | `2e05fc5` |
| the same, with the Brahmi signs on Hebrew letters; ă ĭ ŭ were letters of their own; ĕ ŏ had the Tamil dot | founder | the founder: "can you make the brahmi take the hebrew diacritics too", and one alphabet, not two | `8f4f779` |
| one Aim alphabet, with its own font. A dot under a letter made its shadow, and a half-beat was two points beside a vowel point | founder, drawn by Claude | the founder: "remove the nuktas", and the vowel point with the shva "is over crowding" | `ca6a4dd` |
| shadows as mirrors, and one sign for each half-beat. The strokes of the vowels had turned ends, and stood in the same place on every letter | founder, drawn by Claude | the founder: "some of your brahmi matras are wrong, like for u, *r, e, ai, o, au. look at the original brahmi" | `cd4144b` |
| **the same, with the vowel signs of Brahmi, letter by letter** | founder, drawn by Claude | **current.** The founder accepted it on 28 December 2026 | see [script.md](script.md) |

**Typing.** The first font took Roman letters with their marks only (`61889ac`). The founder asked to type it "with a standard qwerty keyboard (os neutral), with mappings to shift, ctrl, etc." The keys are Claude's choice, and the founder accepted them the same day: [script.md](script.md).

## The readme

| Version | Why it changed | Commit |
|---|---|---|
| Roman only, with the alphabet as one picture | the founder asked "to include script with roman". Each part now ends with its words in the script | `61889ac` |
| the words in the script all in black | the founder asked for colours "to visually show the machine and parts in words". GitHub allows no colour in text, so the pictures have it | `333f1a8` |
| no core words and no numbers; the roots listed as not chosen | the core words were made. A reread of all messages of 27 and 28 December against every page found no lost decision. It found three things that were not written down: how a long root is read is still open, the nasal after a partner had no rule (it has one now), and most example roots are not the real words | `559e281` |
| core words told under Roots, numbers under Compounds; the last consonant of a pronoun taught only in part B; auxiliaries before the form they use; A to Z out of order | the founder asked if the page had become patchwork again. Words and numbers have their own section 13, the last consonant is value 2.8, and the rest is in order. Every form was kept. A check against each detail page then added what the readme had left out: *both, neither, unless, since when, until when, the one which*, more pairs of clauses, what does not move in a sentence, and what a heavy syllable is | `8b16c84` |
| one page that grew with each decision, rewritten once before (`d3b4f84`), with the Grammar Atlas at the end | the founder asked for a clean, codified rewrite. It now goes values, places, formulas, joining, and then what they make. No rule changed. The Atlas text moved to [docs/GRAMMAR-ATLAS.md](../docs/GRAMMAR-ATLAS.md) | `fcf320a` |
