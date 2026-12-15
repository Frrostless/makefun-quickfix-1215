"""Writes the quick-fix status line for the make.fun bounty."""

import os
from pathlib import Path

# The entry: a cheerful status whose numbers confess the scope creep.
ENTRY = 'Dana said "just flip the flag" on Monday and I did, 900 times, in 900 config files, each one documented for the auditors, who now send me a holiday card. Status: flag flipped, weekend pending.'

assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
