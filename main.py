#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes the one line that sells ice to a penguin to /output/entry.txt.

Output contract: writes exactly one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), 1-199 UTF-8 chars, a single sentence that
pitches ice to a penguin -- it concedes the objection, reframes the ice as
a limited-edition status object, and lands the joke on the tiny flag.
"""

from pathlib import Path
import os

# Pitch structure: "I know, you live on the stuff" concedes the objection
# (a penguin already has ice); "limited-edition / hand-carved /
# monogrammed" reframes this cube as a status object worth buying; the
# tiny flag is the punchline -- ownership the whole colony can see. No
# snow, cold or fish joke: the laugh comes from property, not weather.
ENTRY = "I know, you live on the stuff \u2014 but this is the limited-edition cube: hand-carved, monogrammed, and it comes with a tiny flag, so the whole colony knows whose iceberg this is."


def main() -> None:
    text = ENTRY.strip()
    # Gate (RULES: /output/entry.txt must be UTF-8 text of 1-199 chars,
    # not only whitespace).
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
