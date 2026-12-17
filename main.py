#!/usr/bin/env python3
"""Write one line: the worst advice I ever actually followed."""

import os
from pathlib import Path

LINE = (
    "\u201cPlay hard to get,\u201d my roommate advised, so I ignored Maya\u2019s "
    "texts for nine days, by which time she had married my dentist and sent "
    "me a save-the-date with a coupon for a free cleaning."
)


def main() -> None:
    os.umask(0o022)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    main()
