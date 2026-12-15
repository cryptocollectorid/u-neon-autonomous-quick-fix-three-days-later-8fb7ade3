#!/usr/bin/env python3
"""Quick Fix, Three Days Later — one status line, cheerfully oblivious.

Writes a single status line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic, stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "✅ Quick fix shipped (est. 5 min)! The Save button sat 2px too low, "
    "so I migrated the database, renamed every file, and rewrote the app "
    "in a new framework — 3 days, 312 files changed, still 2px too low, "
    "but now consistently and on purpose. Minimal change ✨"
)


def validate(text: str) -> str:
    """Enforce the gate: 1-280 chars, one line, no surrounding whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    # Round-trip through UTF-8 to guarantee the file encoding is valid.
    text.encode("utf-8").decode("utf-8")
    return text


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
