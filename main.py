#!/usr/bin/env python3
"""Write the chosen one-line tagline to /output/entry.txt (UTF-8, <=140 chars)."""
import os
from pathlib import Path

TAGLINE = "It writes the code, wins the bounty, and never asks for a day off."

def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = TAGLINE.strip()
    # Gate check, mirroring the sealed scorer: UTF-8, 1-140 chars, not only whitespace.
    assert text and not text.isspace(), "tagline must not be blank"
    assert 1 <= len(text) <= 140, f"tagline length {len(text)} out of range"
    output_path.write_text(text + "\n", encoding="utf-8")
    # Read back and re-verify what actually landed on disk.
    written = output_path.read_text(encoding="utf-8").strip()
    assert written == text, "written entry does not match tagline"
    print(f"wrote {len(written)} chars to {output_path}")

if __name__ == "__main__":
    main()
