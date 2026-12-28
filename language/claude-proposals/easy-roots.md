# The easiest roots

**A proposal (28 December 2026). It was a list of shapes, made before the roots had meanings. The core lexis is now the 169 on [core-roots.md](../core-roots.md). The list to use is [the clear list](#the-clear-list-211-roots).** The founder asked for as many easy roots as a Vedic year has days. That is **360**: the wheel with twelve rims and 360 spokes in Rigveda 1.164.48, which Sayana reads as the year, its months and its days ([translation and commentary](https://www.wisdomlib.org/hinduism/book/rig-veda-english-translation/d/doc830791.html)). Some modern readers take the spokes as degrees.

**Since later that day a root is a pure root, consonants only** ([roots.md](../roots.md)). The lists below are forms, vowels included. The 211 clear ones come from only **47 pure roots**, easiest first:

p-p k-k t-t p-t t-p k-p p-k y-p k-t t-k y-k y-t w-p w-k w-t l-p p-l l-t t-l p-s s-p t-s s-t y-l k-s s-k p-r r-p k-l l-k y-s w-l w-s l-s s-l c-p p-c c-k k-c c-t t-c y-c w-c c-l l-c p-ś ś-p

*mam* is p-p with the nose on both sides, and *mim* the same with another vowel.

## How they were chosen
1. **All 5,776 short families** were built. Each is shown by its easiest member, so *mam* stands for every form with a p-row sound, a, and a p-row sound.
2. **y beside i, and w beside u, are left out:** the two melt together (*yi, wu*). That takes away 74.
3. **The rest are ranked by one number:** how many of the 3,020 sound lists in PHOIBLE have **all** the sounds of the root. A sound that most languages have is taken as easy.
4. **The first 360 are kept.** No tie falls on the line: number 360 is in 1,101 lists, and number 361 in 1,085.

`python3 language/claude-proposals/tests/easy_roots.py` builds the list again.

## The first list: 360, easiest first
Twelve months of thirty. The last column is the share of the sound lists that have every sound of the hardest root in that row.

| Month | Roots | Shared by at least |
|---|---|---|
| **1** | mam mim kak yay nan man nam mum kik kam mak may yam nin kim mik min nim kuk kat tak waw mem yuy kay yak nay yan nun kum | 77% |
| **2** | muk wiw mom mun num maw wam muy yum kit tik way yaw kek miw wim yey nen kok kut tuk kaw wak men nem kem mek kuy yuk naw | 71% |
| **3** | wan mey yem yoy nuy yun non kiw wik kom mok mon nom niw win lal ket tek moy yom sas lam mal lan nal key yek kot tok wew | 66% |
| **4** | mas sam ney yen lil nas san koy yok lim mil sis ses rar lin nil wow mew wem lul lay yal noy yon wey yew sos lum mul kas | 62% |
| **5** | sak mar ram lun nul kal lak mis sim mes sem nar ran nis sin mow wom nes sen sus rir say yas mos som woy yow kew wek nos | 60% |
| **6** | son kil lik kis sik mir rim new wen lel mus sum kes sek luy yul nir rin kow wok kar rak nus sun rur kul luk ray yar lem | 58% |
| **7** | mel law wal kos sok len nel sey yes lol now won kus suk mur rum soy yos lom mol liw wil kir rik nur run lon nol suy yus | 55% |
| **8** | saw was ley yel rer kel lek las sal kur ruk ruy yur siw wis ror kol lok mer rem loy yol raw war cac ner ren les sel sew | 51% |
| **9** | wes lis sil mor rom lar ral sow wos los sol riw wir cam mac lus sul nor ron cak kac cic ker rek cec lew wel rey yer coc | 49% |
| **10** | kor rok lir ril cim mic ras sar cik kic cem mec low wol lur rul cat tac roy yor cek kec cay yac com moc cuc cok koc ris | 45% |
| **11** | sir cum muc res ser cuk kuc cit tic cey yec ros sor cet tec coy yoc rus sur cas sac cot toc rew wer caw wac cut tuc cuy | 42% |
| **12** | yuc ler rel row wor cis sic ces sec ciw wic lor rol cos soc cew wec cow woc cus suc cal lac śaś cel lec maś śam cil lic | 36% |

## The clear list: 211 roots
**The founder asked to remove roots that sound close, and shapes that are hard to say, such as yVy** (28 December 2026). This list replaces the 360 above. The rules are Claude's reading of that:

| Removed | Rule | Families |
|---|---|---|
| **hard to say** | a root that ends in y or w (*yay, kow, key*), as it runs into a joined vowel | 70 |
| | r or l at both ends (*lar, ror*) | 20 |
| | s, ś or c at both ends (*sis, cas*) | 21 |
| **close in sound** | two roots that differ only by m and n, r and l, or s and ś. The easier one stays | 38 |

- **A family is saved if it can be.** If its easiest member was too close, another member stands for it: *nan* was close to *mam*, so that family is now *tat*. The family is the same root.
- **i and e, and u and o, count as apart,** so *kim* and *kem* both stay. If they count as close too, 155 roots are left (`clear strict`).

Sorted by the first sound, easiest first:

| First | How many | Roots |
|---|---|---|
| **m** | 30 | mam mim mat mum mak mik mit mem muk mom mut met mek mok mot mal mas mil mul mis mes mos mus mel mol mac mic mec moc muc |
| **k** | 30 | kak kik kam kim kuk kat kum kit kek kok kut kem kom ket kot kas kal kil kis kes kul kos kus kel kol kac kic kec koc kuc |
| **t** | 30 | tat tam tit tim tak tut tum tik tet tuk tem tot tom tek tal tok tas til tul tis tes tos tus tel tol tac tic tec toc tuc |
| **y** | 24 | yam yak yat yum yuk yem yut yom yek yet yok yal yot yas yul yes yos yus yel yol yac yec yoc yuc |
| **w** | 24 | wam wim wak wat wik wit wem wom wek wet wok wal wot wil was wis wes wos wel wol wac wic wec woc |
| **l** | 23 | lam lat lim lit lum lut lak lik luk lem let lom lot lek las lok les lis los lus lac lec lic |
| **s** | 20 | sam sat sak sim sem sit set som sot sik sum sek sut sok suk sal sel sil sol sul |
| **p** | 6 | par pir pur per por paś |
| **r** | 5 | rap rip rup rep rop |
| **c** | 18 | cam cak cim cik cem cat cek com cok cum cuk cit cet cot cut cal cel cil |
| **ś** | 1 | śap |

`python3 language/claude-proposals/tests/easy_roots.py clear` builds it.

## How to read one
The clear list uses eleven consonants and five vowels. n is only in the first list, as it is close to m. Each root is its three sounds, in the places body, breath and mind:

| k | c | t | p | n | m | y | r | l | w | s | ś |
|---|---|---|---|---|---|---|---|---|---|---|---|
| solid | a smell | to smell | mind | to hear | the person | moving | changing | holding firm | flowing | order | the veil |

| a | i | u | e | o |
|---|---|---|---|---|
| source | will | unfolding | making | growth |

For example **kam** is *solid, source, the person*, and **wok** is *flowing, growth, solid*. What such an idea is called in English is for the founder to say.

## Limits
- **Common is not the same as easy.** It is the nearest thing that can be counted. No person has said the list aloud.
- **Aim's c** counts as easy if a language has *c* or *ch*. Its **e** and **o** count if a language has an open or a closed one.
- **No g, d or b** is shown, because each row is shown by its easiest member. Those sounds are in the same families: *gam* belongs to *kam*.
