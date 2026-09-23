# HSK Vocabulary Lists, Open Datasets and Flashcard Decks

Research date: **2026-09-22**. Every link below was opened on that date and loaded (HTTP 200/206). Licenses come from each project's LICENSE file, README, or the GitHub API. **Check the license again before you copy data into this repo.** Licenses can change, and several projects include data from sources with other terms (CC-CEDICT is CC BY-SA, for example).

> **Which HSK version?** There are three vocabulary syllabi in use:
> - **HSK 2.0** (2012 Hanban lists, levels 1–6, about 5,000 words)
> - **HSK 3.0 (2021)**: the *Chinese Proficiency Grading Standards* GF 0025-2021, levels 1–9, 11,092 words and 3,000 characters
> - **The revised 2025 HSK syllabus** (《新版HSK考试大纲》), published by CLEC in November 2025. Its cover gives July 2026 as the implementation date. Some repos call it "HSK 3.1" to tell it apart from the 2021 list.
>
> As of 2026-09-22 the regular HSK 1–6 exams still use **HSK 2.0**. The 2025 syllabus is used by the HSK 3.0 trials (2026-01-31 and 2026-09-20) and will be used once CTI announces the formal switch (no official date yet; the "13 December 2026" date on third-party sites is unconfirmed). Study the **2.0 lists** for a regular sitting and the **2025 syllabus** for an HSK 3.0 sitting. See [official exam info](official-exam-info.md).

---

## 1. Official source lists

| Resource | Type | License/Cost | Levels | Notes |
|---|---|---|---|---|
| [《国际中文教育中文水平等级标准》 GF 0025-2021 (MOE PDF)](http://www.moe.gov.cn/jyb_xwfb/gzdt_gzdt/s5987/202103/W020210329527301787356.pdf) | Official PDF (about 51 MB) | Free to read. Government standard with no open-data license | HSK 3.0, bands 1–9 | The 2021 standard: 3,000 characters, 11,092 words, grammar points. Announcement page: [moe.gov.cn t20210329_523304](http://www.moe.gov.cn/jyb_xwfb/gzdt_gzdt/s5987/202103/t20210329_523304.html) |
| [新版HSK考试大纲 (CLEC syllabus, "1219" edition)](https://hsk.cn-bj.ufileos.com/3.0/%E6%96%B0%E7%89%88HSK%E8%80%83%E8%AF%95%E5%A4%A7%E7%BA%B21219.pdf) | Official PDF (about 4.6 MB) | Free to read. © 中外语言交流合作中心 (CLEC) | New HSK 1–9 | The full 2025 syllabus: tasks, topics, vocabulary, characters, grammar |
| [新版HSK考试大纲（词汇、汉字、语法）](https://hsk.cn-bj.ufileos.com/3.0/%E6%96%B0%E7%89%88HSK%E8%80%83%E8%AF%95%E5%A4%A7%E7%BA%B2%EF%BC%88%E8%AF%8D%E6%B1%87%E3%80%81%E6%B1%89%E5%AD%97%E3%80%81%E8%AF%AD%E6%B3%95%EF%BC%89.pdf) | Official PDF (about 3.7 MB) | Free to read. © CLEC | New HSK 1–9 | Only the vocabulary, character and grammar appendices of the 2025 syllabus. Best source to parse |
| [chinesetest.cn](https://www.chinesetest.cn/) | Official exam site | Free | All | Official CLEC/HSK portal with news, registration and sample papers |
| Old Hanban HSK 2.0 lists (2012) | Official lists (defunct host) | n/a | HSK 2.0, levels 1–6 | `hanban.org` no longer works (the request returned HTTP 418). The 2012 lists survive as mirrors: see [hskhsk.com word lists](https://www.hskhsk.com/word-lists.html), made from the lists Hanban published in September 2012, and the [clem109/hsk-vocabulary](https://github.com/clem109/hsk-vocabulary) repo below |

**Reuse note:** the PDFs are copyrighted publications. The word lists themselves are widely redistributed as facts, but none of these sources gives an explicit open license. It is safest to link to the PDFs and not commit them to the repo.

---

## 2. Machine-readable HSK word lists on GitHub

"Last push" is the `pushed_at` date from the GitHub API on 2026-09-22.

| Resource | Type | License/Cost | Levels | Notes |
|---|---|---|---|---|
| [drkameleon/complete-hsk-vocabulary](https://github.com/drkameleon/complete-hsk-vocabulary) | JSON (`complete.json`, `.min.json`, per-level files, inclusive and exclusive) | **MIT** | HSK 2.0 (1–6), HSK 3.0 2021 (1–7+) and the 2025 revision (1–7+) | About 307 stars. Last push 2026-03-27. Fields: simplified, traditional, radical, level tags (`new-1`, `old-3`), frequency rank, POS, pinyin, numeric pinyin, Wade-Giles, bopomofo, meanings, classifiers. Meanings come from CC-CEDICT (CC BY-SA), so those fields carry share-alike terms. Three tag sets: `old-*` (HSK 2.0), `new-*` (2021 list, from elkmovie/hsk30) and `newest-*` (**2025 revision**, added by a March 2026 pull request "matching 2026 syllabus"). On 2026-09-22 `newest-*` held 294 / 197 / 487 / 972 / 1,547 / 1,684 / 4,876 words for levels 1–6 and 7–9, slightly short of the official 300 / 200 / 500 / 1,000 / 1,600 / 1,800 / 5,600 |
| [ivankra/hsk30](https://github.com/ivankra/hsk30) | CSV (`hsk30.csv`, `-expanded`, `-chars`, `-grammar`) + notebook | **MIT** | HSK 3.0 (2021), 1–9 | About 81 stars. Last push 2023-12-03. 11,092 terms. Columns: ID, Simplified, Traditional, Pinyin, POS, variants, and more. Cross-checked against several sources. Also has the 3,000-character and grammar lists. The cleanest source for the 2021 list |
| [elkmovie/hsk30](https://github.com/elkmovie/hsk30) | Text/CSV word and character lists | **MIT** | HSK 3.0 (2021), 1–9 | About 116 stars. Last push 2023-11-08. The upstream "new HSK" source that complete-hsk-vocabulary uses |
| [krmanik/HSK-3.0](https://github.com/krmanik/HSK-3.0) | Text/TSV lists + Anki-ready lists | Custom (no SPDX). The LICENSE credits the official PDFs, CC-CEDICT (CC BY-SA 4.0), and Pleco lists (MIT) | HSK 3.0, 1–9 (plus YCT/BCT) | About 372 stars. Last push 2026-06-14. Characters, handwriting characters, words, grammar. Adds frequency, pinyin, zhuyin, meaning |
| [leonsilicon/hsk3.1](https://github.com/leonsilicon/hsk3.1) (npm `@leonsilicon/hsk3.1`) | JSON (words, characters, chengyu, per-level files) | **No license file** (all rights reserved by default) | **2025 revision**, 1–6 + 7–9 | Last push 2026-09-19. JSON export of [becky82/mteh](https://github.com/becky82/mteh) (no license). Hanzi only: no pinyin or definitions. Optional segments such as 没（有） are turned into tuples |
| [leonsilicon/hsk3.0](https://github.com/leonsilicon/hsk3.0) | JSON | **No license file** | HSK 3.0 (2021) | The same packaging for the 2021 lists |
| [Punpuf/hsk-syllabus-vocabulary-parser](https://github.com/Punpuf/hsk-syllabus-vocabulary-parser) | Python pipeline → TSV | **MIT** (code). Output includes CC-CEDICT data (CC BY-SA) | **2025 revision**, 1–9 | Last push 2026-07-07. Parses the official 2025 PDF. Output columns: level, word, pinyin, POS, numbered pinyin, plus CC-CEDICT traditional form and definition. The README says an AI model wrote the scripts, so check the output yourself |
| [tonghuikang/HSK-3.0-words-list](https://github.com/tonghuikang/HSK-3.0-words-list) | Text/TSV | Custom (credits CC-CEDICT, Pleco lists, SUBTLEX-CH) | HSK 3.0 (2021) | Last push 2024-02-14. Word lists with frequency data |
| [clem109/hsk-vocabulary](https://github.com/clem109/hsk-vocabulary) | JSON | **MIT** | HSK 2.0, 1–6 | About 54 stars. Last push 2019-10-29. Old HSK list with example sentences. The HSK 2.0 source for complete-hsk-vocabulary |
| [pepebecker/hsk-words](https://github.com/pepebecker/hsk-words) | JSON (`hsk1.json` to `hsk6.json`) + npm | **MIT** | HSK 2.0, 1–6 | Last push 2020-11-25 |
| [nahanil/hsk-words](https://github.com/nahanil/hsk-words) | JS library + data | **No license**, repo **archived** | HSK 2.0, 1–6 | Last push 2019. Do not use |
| [LiudmilaLV/json_hsk](https://github.com/LiudmilaLV/json_hsk) | JSON | **No license** | HSK 2.0 | Last push 2022. English and Russian translations, radicals, stroke counts |
| [glxxyz/hskhsk.com](https://github.com/glxxyz/hskhsk.com) | Python/Flask tool + site source | **MIT** (code) | HSK 2.0 | Source for [hskhsk.com](https://www.hskhsk.com/word-lists.html). The site's own terms: **non-commercial use with attribution** |
| [GitHub topic: hsk-vocabulary](https://github.com/topics/hsk-vocabulary) | Index | n/a | All | Useful for finding newer forks |

**Recommendations for this repo:**
- For code or data under a permissive license, use **ivankra/hsk30** (MIT, 2021 list) and **drkameleon/complete-hsk-vocabulary** (MIT, HSK 2.0, the 2021 list and most of the 2025 revision in one file).
- If you commit their CC-CEDICT definition fields, you must keep the CC BY-SA 4.0 attribution and apply share-alike to those fields.
- For the 2025 revision, complete-hsk-vocabulary's `newest-*` tags (MIT) are the most convenient permissive source, but they are a little incomplete. Punpuf's MIT parser run against the official PDF is the way to check or fill the gaps.

---

## 3. Related open datasets

| Resource | Type | License/Cost | Levels | Notes |
|---|---|---|---|---|
| [CC-CEDICT (MDBG download page)](https://www.mdbg.net/chinese/dictionary?page=cedict) · [CC-CEDICT wiki](https://www.cc-cedict.org/wiki/start) | Dictionary (UTF-8 text, zip/gz) | **CC BY-SA 4.0** (commercial use allowed with attribution and share-alike) | All | About 125,094 entries. The latest release on 2026-09-22 was dated that day. The standard source of English definitions for almost every HSK repo |
| [krmanik/cedict-json](https://github.com/krmanik/cedict-json) | CC-CEDICT split into per-word JSON | No license file. The data is CC BY-SA (inherited) | All | Last push 2022-04-14 |
| [Unihan database (Unicode)](https://www.unicode.org/charts/unihan.html) · [UAX #38 field docs](https://www.unicode.org/reports/tr38/) · [unicode-org/unihan-database](https://github.com/unicode-org/unihan-database) | Character properties (radical/stroke, readings, definitions, variants) | **Unicode License v3** (permissive, [license.txt](https://www.unicode.org/license.txt)) | Characters | The data file is `Unihan.zip` inside the UCD. The GitHub repo is for reviewing draft changes |
| [SUBTLEX-CH (Ghent University)](https://www.ugent.be/pp/experimentele-psychologie/en/research/documents/subtlexch) · [PLOS ONE paper](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0010729) · [OpenLexicon mirror](http://openlexicon.fr/datasets-info/SUBTLEX-CH/README-subtlex-ch.html) | Word and character frequency (film subtitles, 33.5M words) | Free. Ghent asks for a citation of Cai & Brysbaert (2010). No explicit license on the Ghent page. The PLOS article is CC BY | Frequency | Files: CHR, WF, WF_PoS. The old `crr.ugent.be` URL now returns **404**, so use the ugent.be page |
| [Jun Da character frequency lists (MTSU)](https://lingua.mtsu.edu/chinese-computing/statistics/) | Character and bigram frequency | Free for research. No open license stated | Frequency | A classic list of modern and classical character frequency |
| [BCC corpus (BLCU)](https://bcc.blcu.edu.cn/) · [Pleco forum BCC frequency list](https://www.plecoforums.com/threads/word-frequency-list-based-on-a-15-billion-character-corpus-bcc-blcu-chinese-corpus.5859/) | 15-billion-character corpus / derived word list | Free to query. The derived list is a forum post with no license | Frequency | krmanik's HSK 3.0 frequency columns come from here |
| [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) · [demo](https://www.skishore.me/makemeahanzi/) | Stroke SVG paths, medians, decomposition, radical, etymology (9,000+ chars) | `graphics.txt`: **Arphic Public License**. `dictionary.txt`: **LGPL-3.0+** | Characters | About 2,682 stars. Last push 2026-03-08. Built from Arphic fonts, Unihan and cjklib |
| [hanzi-writer-data](https://github.com/chanind/hanzi-writer-data) | Per-character JSON stroke data (npm/jsDelivr) | **Arphic Public License** (inherited from Make Me a Hanzi) | Characters | About 753 stars. Last push 2024-04-05 |
| [Hanzi Writer](https://github.com/chanind/hanzi-writer) · [docs](https://hanziwriter.org/) | JS library for stroke animation and quizzes | **MIT** (code only) | Characters | About 4,986 stars. Last push 2025-12-31. Loads its data from hanzi-writer-data |
| [cburgmer/cjklib](https://github.com/cburgmer/cjklib) | Python library + character decomposition data | Custom mix (LGPL code, with data under several licenses) | Characters | Last push 2021. A source for Make Me a Hanzi |
| [hugolpz/audio-cmn](https://github.com/hugolpz/audio-cmn) | MP3 audio: 1,707 syllables + about 8,500 HSK words | No repo license file. The README gives recordings as **CC BY-SA** (Shtooka / Chen Wang) | HSK 2000 list (about 582 of the HSK 2012 words missing) | Last push 2021. Human recordings |

---

## 4. Anki shared decks (AnkiWeb)

Data comes from each deck's AnkiWeb page, rendered in a browser on 2026-09-22. "Rating" means thumbs up / thumbs down. AnkiWeb decks are user uploads with no stated license: use them to study, but **do not copy their contents into this repo**.

| Resource | Type | License/Cost | Levels | Notes |
|---|---|---|---|---|
| [HSK levels 1 to 6 with audio: read, speak, and write](https://ankiweb.net/shared/info/1598233731) | Anki deck (4,990 notes) | Free | HSK 2.0, 1–6 | 26 / 0. Updated 2019-07-14. 4,989 Google-TTS audio files. Read, speak and write cards. Guide to linking with Pleco. Some reviewers mention a template fix needed for sound |
| [HSK 1 - JK](https://ankiweb.net/shared/info/132435921) (series: [2](https://ankiweb.net/shared/info/1096327442), [3](https://ankiweb.net/shared/info/1723226415), [4](https://ankiweb.net/shared/info/936239780), [5](https://ankiweb.net/shared/info/1118671953), [6](https://ankiweb.net/shared/info/106917848)) | Anki decks, one per level | Free | HSK 2.0, 1–6 | HSK 1: 109 / 2, the best-rated HSK deck found. Updated 2021-08-05. Audio and images. Praised for audio quality |
| [HSK1-4 Listening, Reading and Writing Deck](https://ankiweb.net/shared/info/1474834583) | Anki deck (4,368 notes) | Free | HSK 2.0, 1–4 (Standard Course order) | 69 / 1. Updated 2021-09-08. 2,582 audio files |
| [Chinese HSK 1 - Simpl., Trad., Pinyin, Zhuyin, Audio, Images](https://ankiweb.net/shared/info/1081958254) | Anki deck (150 notes) | Free | HSK 2.0, 1 | 53 / 4. Updated 2020-07-29. 300 audio files |
| [Hanyu Shuiping Kaoshi (HSK) (all 5000 words, high quality)](https://ankiweb.net/shared/info/1855818143) | Anki deck (4,995 notes) | Free | HSK 2.0, 1–6 | 33 / 1. Updated 2016. **No audio** |
| [Practice Mandarin HSK1-HSK6 by drawing strokes (HSK 2.0)](https://ankiweb.net/shared/info/119943820) | Anki deck with a stroke-drawing template | Free | HSK 2.0, 1–6 | 20 / 2. Updated 2022-09-30. 4,995 audio files. From [krmanik/Anki-xiehanzi](https://github.com/krmanik/Anki-xiehanzi) |
| [HSK 3.0: Learn Mandarin Chinese by drawing strokes [HSK 1-9]](https://ankiweb.net/shared/info/536858343) | Anki deck (11,042 notes) | Free | HSK 3.0 (2021), 1–9 | 37 / 2. Updated 2022-09-30. 10,938 audio files. Anki-xiehanzi |
| [New HSK 3.0 Mandarin Chinese deck practice with drawing](https://ankiweb.net/shared/info/239300382) · [Separate Deck version](https://ankiweb.net/shared/info/1351435439) | Anki deck (11,042 notes) | Free | HSK 3.0 (2021), 1–9 | 36 / 2 and 14 / 0. Updated January 2025. 10,937 audio files. Anki-xiehanzi |
| [New HSK 3.0 (2025) Mandarin with example sentences](https://ankiweb.net/shared/info/397871109) | Anki deck (44,292 cards/notes) | Free | **2025 revision** (listed as HSK 3.0 2025) | 7 / 0. Updated 2025-12-23. 10,901 audio files. Anki-xiehanzi author |
| [Last HSK 3.0 2026 (From official list): HSK 5](https://ankiweb.net/shared/info/345498902) · [HSK 6](https://ankiweb.net/shared/info/395921696) | Anki decks, 7 level packages (about 996 MB in total) | Free | **2025 revision**, 1–6 + 7–9 | No ratings yet. Updated 2026-07-17. Word and sentence audio, images, example sentences. The newest set, but it has no track record yet |
| [Mandarin Chinese: New HSK 3.0 Vocabulary and Characters](https://ankiweb.net/shared/info/1144807196) | Anki deck (14,092 notes) | Free | HSK 3.0 (2021), words + 3,000 characters | 21 / 4. Updated 2021-09-22. 12,424 audio files |
| [HSK 3.0 Hanzi Handwriting Practice](https://ankiweb.net/shared/info/959635611) | Anki deck | Free | HSK 3.0 characters | No ratings. Updated 2026-07-24. Forked from krmanik's deck |
| [AnkiWeb search: "HSK"](https://ankiweb.net/shared/decks?search=HSK) · [Anki forum: New HSK 3.0 sorted by frequency](https://forums.ankiweb.net/t/new-hsk-3-0-sorted-by-frequency/9221) | Index / forum | Free | All | Use these for newer decks |
| [krmanik/Anki-xiehanzi](https://github.com/krmanik/Anki-xiehanzi) | Deck source + browser deck generator | Custom (no SPDX) | HSK 2.0, HSK 3.0, YCT, BCT | About 414 stars. Last push 2026-09-09. Build a custom deck instead of downloading one |

---

## 5. Other SRS / flashcard apps

| Resource | Type | License/Cost | Levels | Notes |
|---|---|---|---|---|
| [Pleco](https://www.pleco.com/) · [store](https://store.pleco.com/) | Dictionary + flashcards app (iOS/Android) | Base app **free**. Flashcards, OCR, extra dictionaries and Outlier are paid add-ons | All (import lists) | Flashcards can import lists. Community HSK 3.0 lists: [Pleco forum thread](https://www.plecoforums.com/threads/hsk-3-0-flashcards.6706/). Stroke order for about 27,000 characters. Can send cards to AnkiDroid |
| [Hack Chinese](https://www.hackchinese.com/pricing) | Web/mobile SRS for vocabulary | **$12/mo billed annually, or $18/mo monthly**. 21-day free trial, no card needed. 30-day refund | HSK lists (check which version in the app) | Uses Outlier component data. Integrates with Du Chinese and The Chairman's Bao. Trains recognition and typing, **not handwriting** |
| [Skritter](https://skritter.com/) | Handwriting-focused SRS | **$14.99/mo, $59.99 for 6 months, $99.99/yr**. 7-day free trial | HSK and textbook lists (12,500+ lists) | Stroke-level grading of your handwriting. hskhsk.com provides Skritter-format HSK 2.0 lists |
| [Dong Chinese](https://www.dong-chinese.com/) | Web app: lessons, dictionary, character wiki | Free tier + subscription | All | Etymologies of the 1,000 most frequent characters. Handwriting practice |

---

## 6. Character learning: radicals, components and mnemonics

| Resource | Type | License/Cost | Levels | Notes |
|---|---|---|---|---|
| [Outlier Dictionary of Chinese Characters](https://www.outlier-linguistics.com/products/outlier-dictionary-of-chinese-characters) | Pleco add-on dictionary | **Essentials $29.99, Expert $59.99** | About 4,100 characters | Explains what each component does for sound and meaning, with meaning trees and ancient forms. Etymology based on scholarship, not made-up stories |
| [Outlier Chinese Character Masterclass](https://www.outlier-linguistics.com/products/how-to-learn-chinese-characters) | Online course | **$99** (30-day money-back) | n/a | Teaches how characters are built, which helps before you start big HSK decks |
| [Remembering Simplified Hanzi 1](https://uhpress.hawaii.edu/title/remembering-simplified-hanzi-1-how-not-to-forget-the-meaning-and-writing-of-chinese-characters/) · [Book 2](https://uhpress.hawaii.edu/title/remembering-simplified-hanzi-2-how-not-to-forget-the-meaning-and-writing-of-chinese-characters/) (Heisig & Richardson) | Books (UH Press) | Paid books | 3,000 most frequent characters (1,500 per book) | The Heisig method: a mnemonic "story" for each character, taught in component order. Meaning and writing only, no pronunciation |
| [HanziCraft](https://www.hanzicraft.com/) | Web character decomposition tool | Free | Characters | Breaks characters into components, with frequency. The site blocks curl, but it loads in a browser |
| [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) / [Unihan](https://www.unicode.org/charts/unihan.html) | Data (see section 3) | APL / LGPL / Unicode | Characters | Use for radical and decomposition fields if you build your own cards |

---

## License quick reference (what you can reuse in this repo)

| Can reuse freely (keep the notice) | Reuse with conditions | Link only, do not copy |
|---|---|---|
| MIT: complete-hsk-vocabulary, ivankra/hsk30, elkmovie/hsk30, clem109, pepebecker, Punpuf parser code, Hanzi Writer code. Unicode v3: Unihan | CC BY-SA 4.0: CC-CEDICT definitions and anything that includes them (share-alike). Arphic PL: Make Me a Hanzi graphics, hanzi-writer-data. LGPL: Make Me a Hanzi `dictionary.txt`. hskhsk.com lists: **non-commercial only** | Repos with no license (leonsilicon/hsk3.0, hsk3.1, becky82/mteh, LiudmilaLV/json_hsk, nahanil). AnkiWeb decks. Official PDFs. SUBTLEX-CH, Jun Da and BCC (research use, citation required) |

---

## Sources checked (2026-09-22)

- Official: moe.gov.cn GF 0025-2021 PDF and announcement page; hsk.cn-bj.ufileos.com syllabus PDFs (both); chinesetest.cn; hanban.org (not working, HTTP 418)
- GitHub (through the GitHub API for license, stars and last push): drkameleon/complete-hsk-vocabulary, ivankra/hsk30, elkmovie/hsk30, krmanik/HSK-3.0, krmanik/Anki-xiehanzi, krmanik/cedict-json, leonsilicon/hsk3.0, leonsilicon/hsk3.1, becky82/mteh, Punpuf/hsk-syllabus-vocabulary-parser, tonghuikang/HSK-3.0-words-list, clem109/hsk-vocabulary, pepebecker/hsk-words, nahanil/hsk-words, LiudmilaLV/json_hsk, glxxyz/hskhsk.com, skishore/makemeahanzi, chanind/hanzi-writer, chanind/hanzi-writer-data, cburgmer/cjklib, unicode-org/unihan-database, hugolpz/audio-cmn
- Datasets: mdbg.net CC-CEDICT page, cc-cedict.org wiki, unicode.org Unihan pages, license.txt and UAX #38; ugent.be SUBTLEX-CH page (the old crr.ugent.be URL returns 404); openlexicon.fr; PLOS ONE; lingua.mtsu.edu; bcc.blcu.edu.cn; skishore.me/makemeahanzi; hanziwriter.org
- AnkiWeb: all deck pages listed in section 4 were rendered in a headless browser and their ratings, sizes and update dates read; ankiweb.net shared-deck search; forums.ankiweb.net
- Apps and learning: pleco.com, pleco.com/products, store.pleco.com, plecoforums.com; hackchinese.com/pricing; skritter.com; dong-chinese.com; outlier-linguistics.com (home and product pages); uhpress.hawaii.edu (Heisig); hanzicraft.com; hskhsk.com/word-lists.html
