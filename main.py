"""Entry for make.fun bounty "One Word for Your Wi-Fi Speed Right Now".

Writes ONE line to $ENTRY_OUTPUT_DIR/entry.txt (default /output): one word for
the Wi-Fi speed right now, then a note of at most eight words.
Python 3.13 stdlib only; deterministic.
"""
import os

LINE = "Plodding. One forklift hauls my download on a pallet."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
