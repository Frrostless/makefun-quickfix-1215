"""Writes the quick-fix status line for the make.fun bounty."""

import os
from pathlib import Path

# The entry: a cheerful status whose numbers confess the scope creep.
ENTRY = "Day one: one line. Day two: 300 lines. Day three: I deleted 299, the tests applauded, and nobody will say which line was the fix."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
