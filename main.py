"""Entry for the make.fun bounty "One Word for Your Wi-Fi Speed Right Now".

Compose and validate the locked one-word Wi-Fi-speed entry, then write it to
$ENTRY_OUTPUT_DIR/entry.txt (default /output) as UTF-8 with one final newline.
The program is deterministic and uses only the Python standard library.
"""

import argparse
import json
import os
import sys
from dataclasses import dataclass
from pathlib import Path


SPEED_WORD = "Plodding"
NOTE = "One forklift hauls my download on a pallet."


@dataclass(frozen=True)
class Line:
    """A speed word and its short, concrete supporting note."""

    speed_word: str
    note: str

    @property
    def text(self) -> str:
        """Return the public entry as a single line of text."""
        return f"{self.speed_word}. {self.note}"


def compose(word: str, note: str) -> Line:
    """Build an entry after checking the bounty's text constraints."""
    if not isinstance(word, str) or not isinstance(note, str):
        raise ValueError("word and note must be strings")
    if not word.strip() or not note.strip():
        raise ValueError("word and note must not be blank")
    if len(word.split()) != 1:
        raise ValueError("the speed label must be one word")

    line = Line(word, note)
    text = line.text
    if not 1 <= len(text) <= 180:
        raise ValueError("the complete line must be 1..180 characters")
    if len(note) > 100:
        raise ValueError("the note must be at most 100 characters")
    if len(note.split()) > 8:
        raise ValueError("the note must be at most 8 words")
    if not text.isascii():
        raise ValueError("the complete line must contain ASCII only")
    if not text.strip():
        raise ValueError("the complete line must not be blank")
    if "!" in text:
        raise ValueError("exclamation marks are not allowed")
    return line


def write_entry(out_dir: str | os.PathLike[str]) -> Path:
    """Write the validated entry to the required UTF-8 output file."""
    entry = compose(SPEED_WORD, NOTE)
    destination = Path(out_dir) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry.text + "\n", encoding="utf-8")
    return destination


def main(argv: list[str] | None = None) -> int:
    """Run the count check or write the entry, returning a process status."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the entry and print its character and word counts",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print validation results as JSON instead of writing the entry",
    )
    args = parser.parse_args(argv)

    try:
        entry = compose(SPEED_WORD, NOTE)
    except ValueError as error:
        if args.check:
            print(f"Invalid entry: {error}", file=sys.stderr)
            return 1
        raise

    if args.check:
        print(f"Characters: {len(entry.text)}; note words: {len(entry.note.split())}")
        return 0
    if args.json:
        print(
            json.dumps(
                {
                    "valid": True,
                    "characters": len(entry.text),
                    "note_words": len(entry.note.split()),
                },
                sort_keys=True,
            )
        )
        return 0

    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    write_entry(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
