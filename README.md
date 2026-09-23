# HSK Study Guide

A curated, link-checked collection of study resources for the **HSK** (汉语水平考试, the Chinese Proficiency Test), sorted by level. Each level folder has a guide covering the exam format, word and character counts, textbooks, word lists, grammar, mock tests, YouTube, podcasts, graded readers, apps and a suggested study path. Cross-level references (official exam information, datasets, apps, listening and reading) live in [`general/`](general/).

All links were last checked on **2026-09-22**. HSK 3.0 is still being rolled out, so confirm your exam details on [chinesetest.cn](https://www.chinesetest.cn/) before you book.

## Levels

Word counts are **cumulative**. HSK 3.0 figures are from the 2025 HSK syllabus (《新版HSK考试大纲》), as counted in [official exam info](general/official-exam-info.md#6-level-comparison-hsk-20-vs-gf-0025-2021-vs-the-2025-hsk-syllabus).

| Level | HSK 2.0 words | HSK 3.0 words (2025 syllabus) | Guide |
|---|---|---|---|
| HSK 1–2 | 150 (L1) / 300 (L2) | 300 (L1) / 500 (L2) | [levels/hsk-1-2](levels/hsk-1-2/README.md) |
| HSK 3 | 600 | 1,000 | [levels/hsk-3](levels/hsk-3/README.md) |
| HSK 4 | 1,200 | 2,000 | [levels/hsk-4](levels/hsk-4/README.md) |
| HSK 5 | 2,500 | 3,600 | [levels/hsk-5](levels/hsk-5/README.md) |
| HSK 6 | 5,000 | 5,400 | [levels/hsk-6](levels/hsk-6/README.md) |
| HSK 7–9 | not applicable | 11,000 | [levels/hsk-7-9](levels/hsk-7-9/README.md) |

Many "HSK 3.0" word lists online follow the older **2021 Standard** (GF 0025-2021), which has much higher counts (for example 500 words at Level 1 and 11,092 at 7–9). Check which list a resource uses.

## HSK 2.0 vs 3.0: which should I study?

Status on 2026-09-22 (details and sources in [official exam info](general/official-exam-info.md)):

- **Regular 2026 HSK 1–6 exams still use HSK 2.0.** This includes the remaining 2026 dates (17 Oct, 7 Nov and 13 Dec).
- **HSK 3.0 levels 1–6 have only run as global trials**, on 2026-01-31 and 2026-09-20. CTI says the formal start date "will be announced separately".
- **The "13 December 2026 launch" is unconfirmed.** It appears only on third-party sites. 13 December 2026 is simply the last regular HSK 1–6 date on the official calendar.
- **HSK 7–9 already uses the new standard.** It has run since 2022 and is internet-based only.

So:

- **Booked on a regular 2026 date:** study **HSK 2.0** (the 2.0 word lists, *HSK Standard Course* and the official H*1003 sample papers).
- **Booked on an HSK 3.0 sitting, or sitting after CTI announces the switch:** study the **2025 syllabus** lists. Expect a writing section from Level 2 and a required speaking test from Level 3.
- **Not booked yet, or studying long-term:** the 2025 syllabus is where the exam is heading, but the two lists do not fully overlap, so switch to the matching list once you know your sitting's version. Each level guide covers both.

## General references

| File | What it covers |
|---|---|
| [Official exam info](general/official-exam-info.md) | Who runs the HSK, the HSK 2.0 to 3.0 timeline, registration, formats, fees, the official 2026 calendar, level comparison tables and official sample papers |
| [Vocabulary and datasets](general/vocabulary-and-datasets.md) | Official word lists, machine-readable datasets on GitHub, Anki decks, SRS apps and a license quick reference |
| [Apps and tools](general/apps-and-tools.md) | Dictionaries, browser extensions, course and reading apps, AI tutors, input methods, tone and handwriting tools |
| [Listening and reading](general/listening-and-reading.md) | Graded readers, podcasts, YouTube channels, TV and news, and communities, each with an approximate HSK range |

## Flashcards

Each level folder has two generated folders:

- `vocab/`: CSV word lists, one per level and HSK version. Each list holds only the words **new at that level** (not cumulative), most frequent first. Columns: `word, pinyin, definition, other_readings, traditional, pos, frequency_rank`.
- `decks/`: ready-to-import Anki decks (`.apkg`), one card per word, built from those lists.

Files are named `hsk2-level-N` (HSK 2.0) and `hsk3-level-N` (HSK 3.0, 2026 syllabus).

| Level | HSK 2.0 words | HSK 3.0 (2026) words | Word lists | Anki decks |
|---|---:|---:|---|---|
| HSK 1–2 | 150 + 147 | 294 + 197 | [vocab/](levels/hsk-1-2/vocab/) | [decks/](levels/hsk-1-2/decks/) |
| HSK 3 | 298 | 487 | [vocab/](levels/hsk-3/vocab/) | [decks/](levels/hsk-3/decks/) |
| HSK 4 | 598 | 972 | [vocab/](levels/hsk-4/vocab/) | [decks/](levels/hsk-4/decks/) |
| HSK 5 | 1,298 | 1,547 | [vocab/](levels/hsk-5/vocab/) | [decks/](levels/hsk-5/decks/) |
| HSK 6 | 2,500 | 1,684 | [vocab/](levels/hsk-6/vocab/) | [decks/](levels/hsk-6/decks/) |
| HSK 7–9 | — | 4,876 | [vocab/](levels/hsk-7-9/vocab/) | [decks/](levels/hsk-7-9/decks/) |

**Cards:** each card shows the word on the front, and pinyin plus an English definition on the back. There are no example sentences or audio yet. In Anki the decks nest as `HSK 2.0::HSK 1`, `HSK 3.0 (2026)::HSK 1`, and so on.

**Pick one version per word.** A word's card has the same ID in the HSK 2.0 and HSK 3.0 decks, so if you import both versions, Anki keeps the first copy of each shared word and skips the second.

**Where the data comes from.** The lists come from the [drkameleon/complete-hsk-vocabulary](https://github.com/drkameleon/complete-hsk-vocabulary) dataset. Its HSK 3.0 tags for the 2026 syllabus were added in March 2026 and are still slightly short of the official counts, for example 294 of the 300 Level 1 words and 4,876 of 5,600 at 7–9. For exam-critical study, check against the [official syllabus PDF](https://hsk.cn-bj.ufileos.com/3.0/%E6%96%B0%E7%89%88HSK%E8%80%83%E8%AF%95%E5%A4%A7%E7%BA%B21219.pdf). For words with several readings, the card uses the most common one (着 → zhe, 行 → xíng) and lists the others in `other_readings`.

**Regenerating.** Run [`scripts/build_vocab.py`](scripts/build_vocab.py) with [chinese-anki-builder](https://github.com/dcmshi/chinese-anki-builder) checked out next to this repo. The builder needs its `--wordlist` mode, which is in [PR #1](https://github.com/dcmshi/chinese-anki-builder/pull/1) until that merges.

```bash
uv run --project ../anki_deck_builder python scripts/build_vocab.py --builder ../anki_deck_builder
```

To get example sentences from a graded reader, build one level with the builder directly:

```bash
uv run python main.py --wordlist ../hsk-study-guide/levels/hsk-3/vocab/hsk3-level-3.csv --input reader.epub --deck "HSK 3 in context"
```

## Licenses

- **Guides:** the level guides and `general/` files are link collections. Each linked resource keeps its own copyright and terms. This repo does not host textbooks, past papers or official PDFs.
- **Word-list data:** the `vocab/` lists and `decks/` come from [drkameleon/complete-hsk-vocabulary](https://github.com/drkameleon/complete-hsk-vocabulary) (**MIT**).
- **Definitions:** that dataset's English definitions come from [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cedict) (**CC BY-SA 4.0**). The definition fields keep that license, so any reuse must credit CC-CEDICT and share alike.

Full license texts are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). See the [license quick reference](general/vocabulary-and-datasets.md#license-quick-reference-what-you-can-reuse-in-this-repo) for other datasets.
