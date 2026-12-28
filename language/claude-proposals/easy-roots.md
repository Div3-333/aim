# The 360 easiest roots

**A proposal (28 December 2026). No root here has a meaning yet, and none is chosen.** The founder asked for as many easy roots as a Vedic year has days. That is **360**: the wheel with twelve rims and 360 spokes in Rigveda 1.164.48, which Sayana reads as the year, its months and its days ([translation and commentary](https://www.wisdomlib.org/hinduism/book/rig-veda-english-translation/d/doc830791.html)). Some modern readers take the spokes as degrees.

## How they were chosen
1. **All 5,776 short families** were built. Each is shown by its easiest member, so *mam* stands for every form with a p-row sound, a, and a p-row sound.
2. **y beside i, and w beside u, are left out:** the two melt together (*yi, wu*). That takes away 74.
3. **The rest are ranked by one number:** how many of the 3,020 sound lists in PHOIBLE have **all** the sounds of the root. A sound that most languages have is taken as easy.
4. **The first 360 are kept.** No tie falls on the line: number 360 is in 1,101 lists, and number 361 in 1,085.

`python3 language/claude-proposals/tests/easy_roots.py` builds the list again.

## The list, easiest first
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

## How to read one
Only eleven consonants and five vowels are used. Each root is its three sounds, in the places body, breath and mind:

| k | c | t | n | m | y | r | l | w | s | ś |
|---|---|---|---|---|---|---|---|---|---|---|
| solid | a smell | to smell | to hear | the person | moving | changing | holding firm | flowing | order | the veil |

| a | i | u | e | o |
|---|---|---|---|---|
| source | will | unfolding | making | growth |

For example **kam** is *solid, source, the person*, and **wen** is *flowing, making, to hear*. What such an idea is called in English is for the founder to say.

## Limits
- **Common is not the same as easy.** It is the nearest thing that can be counted. No person has said the list aloud.
- **Pairs such as *lar* and *ral*** are common in sounds, but r and l in one short word are easy to mix up.
- **Aim's c** counts as easy if a language has *c* or *ch*. Its **e** and **o** count if a language has an open or a closed one.
- **No g, d, b or p** is shown, because each row is shown by its easiest member. Those sounds are in the same families: *gam* belongs to *kam*.
