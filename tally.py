"""Count lines, words and characters in text files."""

import argparse
import os
import sys
from dataclasses import dataclass
from pathlib import Path

CYAN = "\x1b[36m"
RESET = "\x1b[0m"


@dataclass
class Counts:
    lines: int
    words: int
    chars: int


def count(text: str) -> Counts:
    return Counts(lines=text.count("\n"), words=len(text.split()), chars=len(text))


def use_colour() -> bool:
    """Colour only on a terminal, and not when NO_COLOR is set to a non-empty value."""
    return sys.stdout.isatty() and not os.environ.get("NO_COLOR")


def format_row(counts: Counts, path: Path, colour: bool) -> str:
    # Pad before colouring: escape codes would count towards the column width.
    numbers = f"{counts.lines:>7} {counts.words:>7} {counts.chars:>7}"
    if colour:
        numbers = f"{CYAN}{numbers}{RESET}"
    return f"{numbers} {path}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tally", description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="text files to count")
    args = parser.parse_args(argv)
    colour = use_colour()
    for path in args.files:
        counts = count(path.read_text(encoding="utf-8"))
        print(format_row(counts, path, colour))
    return 0


if __name__ == "__main__":
    sys.exit(main())
