# SPDX-License-Identifier: MIT
from pathlib import Path


def read_entry():
    entry = Path(__file__).with_name("ENTRY.txt").read_text(encoding="ascii")
    if not 1 <= len(entry) <= 240 or not entry.endswith("."):
        raise ValueError("Expected a sentence of at most 240 characters")
    if any(mark in entry[:-1] for mark in ".!?\n") or not entry[:-1].strip():
        raise ValueError("Expected one nonempty sentence")
    return entry


def main(output=Path("/output")):
    entry = read_entry()
    if not output.is_dir():
        output = Path("output")
        output.mkdir(exist_ok=True)
    (output / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
