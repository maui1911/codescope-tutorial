"""Count lines, words and characters in text files."""

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Counts:
    lines: int
    words: int
    chars: int


def count(text: str) -> Counts:
    return Counts(lines=text.count("\n"), words=len(text.split()), chars=len(text))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tally", description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="text files to count")
    parser.add_argument("--json", action="store_true", help="print one JSON object per file")
    args = parser.parse_args(argv)
    for path in args.files:
        counts = count(path.read_text(encoding="utf-8"))
        if args.json:
            print(json.dumps({"file": str(path), **asdict(counts)}))
        else:
            print(f"{counts.lines:>7} {counts.words:>7} {counts.chars:>7} {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
