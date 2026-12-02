#!/usr/bin/env python3
"""Apakah semua air sama? — deterministic one-line entry generator.

Writes a single Indonesian one-line answer to entry.txt:
is all water the same, and why? No network, no randomness, no clock:
the same line on every run.
"""

import os
import sys

# Draft v2 (revised): tightened — dropped "jadi" before "asin" and
# replaced the wordy "nasibnya ditentukan" ending with the punchier
# "yang beda tempat ia jatuh", so the twist lands in fewer words.
LINE = "Tidak: H2O yang sama \u2014 di sawah jadi panen, di laut asin 3,5%, di matamu jadi air mata; airnya sama, yang beda tempat ia jatuh."


def main():
    out_dir = os.environ.get(
        "OUTPUT_DIR",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"),
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE
    # Self-checks: the sealed gate requires UTF-8 text, 1-140 chars,
    # not only whitespace, exactly one line.
    text.encode("utf-8")
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(text)} chars, 1 line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
