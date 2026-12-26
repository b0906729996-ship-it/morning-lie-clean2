# SPDX-License-Identifier: MIT
from pathlib import Path


def main():
    entry = Path(__file__).with_name("ENTRY.txt").read_text(encoding="ascii")
    output = Path("/output")
    if not output.is_dir():
        output = Path("output")
        output.mkdir(exist_ok=True)
    (output / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
