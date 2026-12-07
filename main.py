#!/usr/bin/env python3
"""Write this entry's one-line codebase roast to /output/entry.txt.

Stdlib only. The roast is a single line of UTF-8 text, inside the
bounty's gate of no more than 180 characters, and the file is written
with no trailing newline so the counted length is exactly the line's
length.
"""

from pathlib import Path

ROAST = "This codebase has more TODOs than tests, and the only thing with 100% coverage is the blame."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ROAST.strip()
    # No trailing newline: the gate counts the file's characters, so the
    # file must hold exactly the line, nothing more.
    assert 1 <= len(text) <= 180, f"roast is {len(text)} chars, gate is 1-180"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")

if __name__ == "__main__":
    main()
