#!/usr/bin/env python3
"""Write the entry artifact: the coinage "eyeword" and its one-line definition.

The text is kept in entry.txt beside this file. This program normalises it,
checks the gate (UTF-8, 1-140 characters, not blank) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt. Nothing here
reads the clock, the environment or a random source, so every run writes the
same bytes.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 140
SOURCE = Path(__file__).resolve().parent / "entry.txt"


def entry_text() -> str:
    """Return the one-line entry, stripped of any surrounding whitespace."""
    text = SOURCE.read_text(encoding="utf-8").strip()
    if not text:
        raise SystemExit(f"{SOURCE.name} holds no text")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    return text


def main() -> None:
    text = entry_text()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    # Write bytes, so no newline translation or locale can alter the artifact.
    path.write_bytes(text.encode("utf-8"))
    print(f"wrote {path} ({len(text)} characters)", file=sys.stderr)


if __name__ == "__main__":
    main()
