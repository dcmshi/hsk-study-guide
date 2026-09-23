#!/usr/bin/env python3
"""Generate per-level HSK word lists (CSV) and, optionally, Anki decks.

Source: drkameleon/complete-hsk-vocabulary (MIT). Its English meanings come
from CC-CEDICT (CC BY-SA 4.0), so the definition column carries share-alike
terms.

Versions written:
  - hsk2: HSK 2.0 (levels 1-6), the dataset's "old-N" tags
  - hsk3: HSK 3.0, 2026 syllabus (levels 1-6 and the 7-9 band), "newest-N" tags

Each CSV lists only the words NEW at that level (not cumulative), most
frequent first, with columns the deck builder's --wordlist mode reads by
name (word, pinyin, definition) plus extras it ignores.

For words with several readings, the card gets the one pypinyin considers
most common (着 zhe, not the chess-move zhāo); the others go in
other_readings. pypinyin is optional but recommended -- running through the
deck builder's environment provides it.

Usage (from the repo root):
  uv run --project ../anki_deck_builder python scripts/build_vocab.py            # word lists
  uv run --project ../anki_deck_builder python scripts/build_vocab.py \\
      --builder ../anki_deck_builder                                             # + decks

Deck building needs https://github.com/dcmshi/chinese-anki-builder with
--wordlist support, and uv.
"""

import argparse
import csv
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

DATASET_URL = (
    "https://raw.githubusercontent.com/drkameleon/complete-hsk-vocabulary/main/complete.json"
)
REPO_ROOT = Path(__file__).resolve().parent.parent

# (version key, dataset tag prefix, deck name prefix, levels)
VERSIONS = [
    ("hsk2", "old", "HSK 2.0", ["1", "2", "3", "4", "5", "6"]),
    ("hsk3", "newest", "HSK 3.0 (2026)", ["1", "2", "3", "4", "5", "6", "7"]),
]

# Dataset level -> level folder under levels/
LEVEL_FOLDERS = {
    "1": "hsk-1-2",
    "2": "hsk-1-2",
    "3": "hsk-3",
    "4": "hsk-4",
    "5": "hsk-5",
    "6": "hsk-6",
    "7": "hsk-7-9",
}

COLUMNS = ["word", "pinyin", "definition", "other_readings", "traditional", "pos", "frequency_rank"]


def level_label(level: str) -> str:
    return "7-9" if level == "7" else level


def load_dataset(path: Path = None) -> list:
    if path:
        return json.loads(path.read_text(encoding="utf-8"))
    with urllib.request.urlopen(DATASET_URL) as response:
        return json.loads(response.read().decode("utf-8"))


try:
    from pypinyin import Style, pinyin as _pypinyin
except ImportError:  # optional: without it, the first ordinary reading is used
    _pypinyin = None


def normalize_pinyin(text: str) -> str:
    return text.replace(" ", "").lower()


def usual_reading(word: str) -> str:
    """pypinyin's most common reading (着 -> zhe, 行 -> xíng), or "" if unavailable."""
    if _pypinyin is None:
        return ""
    return normalize_pinyin("".join(s[0] for s in _pypinyin(word, style=Style.TONE)))


_NON_SENSE_PREFIXES =("surname ", "variant of ", "old variant of ", "used in ", "see ")


def is_common_reading(form: dict) -> bool:
    """False for proper-noun readings (还 Huán, a surname) and variant-only forms."""
    pinyin = form["transcriptions"]["pinyin"]
    if pinyin[:1].isupper():
        return False
    return not all(m.lower().startswith(_NON_SENSE_PREFIXES) for m in form["meanings"])


def to_row(entry: dict) -> dict:
    # The dataset merges every CC-CEDICT reading of a word. Using all of them
    # puts senses like 的 dī "taxi" (from 的士) on an HSK 1 card, so only the
    # primary reading -- the first ordinary one, skipping surnames and variant
    # entries -- goes on the card; the rest are listed for reference.
    forms = entry["forms"]
    common = [f for f in forms if is_common_reading(f)] or forms
    usual = usual_reading(entry["simplified"])
    primary = next(
        (f for f in common if normalize_pinyin(f["transcriptions"]["pinyin"]) == usual),
        common[0],
    )
    others = [f for f in forms if f is not primary]
    primary_pinyin = primary["transcriptions"]["pinyin"]
    other_readings = [
        p for p in dict.fromkeys(f["transcriptions"]["pinyin"] for f in others) if p != primary_pinyin
    ]
    return {
        "word": entry["simplified"],
        "pinyin": primary_pinyin,
        "definition": "; ".join(primary["meanings"]),
        "other_readings": " / ".join(other_readings),
        "traditional": primary["traditional"],
        "pos": " ".join(entry.get("pos", [])),
        "frequency_rank": entry.get("frequency", ""),
    }


def write_wordlists(data: list) -> list:
    """Write every level CSV; return (csv_path, deck_name) pairs."""
    outputs = []
    for key, prefix, deck_prefix, levels in VERSIONS:
        for level in levels:
            tag = f"{prefix}-{level}"
            entries = [e for e in data if tag in e["level"]]
            entries.sort(key=lambda e: (e.get("frequency") or 10**9, e["simplified"]))

            folder = REPO_ROOT / "levels" / LEVEL_FOLDERS[level] / "vocab"
            folder.mkdir(parents=True, exist_ok=True)
            path = folder / f"{key}-level-{level_label(level)}.csv"
            with open(path, "w", encoding="utf-8-sig", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=COLUMNS)
                writer.writeheader()
                writer.writerows(to_row(e) for e in entries)

            print(f"{path.relative_to(REPO_ROOT)}: {len(entries)} words")
            outputs.append((path, f"{deck_prefix}::HSK {level_label(level)}"))
    return outputs


def build_decks(outputs: list, builder: Path) -> None:
    for csv_path, deck_name in outputs:
        deck_dir = csv_path.parent.parent / "decks"
        cmd = [
            "uv", "run", "python", "main.py",
            "--wordlist", str(csv_path),
            "--deck", deck_name,
            "--output", str(deck_dir),
        ]  # fmt: skip
        print(f"\nBuilding {deck_name} ...")
        subprocess.run(cmd, cwd=builder, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dataset", type=Path, help="Local complete.json (default: download)")
    parser.add_argument("--builder", type=Path, help="Path to chinese-anki-builder to build decks")
    args = parser.parse_args()

    outputs = write_wordlists(load_dataset(args.dataset))
    if args.builder:
        build_decks(outputs, args.builder.resolve())


if __name__ == "__main__":
    sys.exit(main())
