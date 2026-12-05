#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting my own Wi-Fi to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing). Python 3 stdlib only,
no network, fully deterministic: the same line every run.
"""

import os
import sys

# The roast: my Wi-Fi is brave right up until the moment it matters.
ROAST = (
    "My Wi-Fi treats my video calls like a restraining order \u2014 "
    "full bars until my boss says my name, then it vanishes like it "
    "owes me money."
)

MAX_CHARS = 180


def self_check(line: str) -> None:
    """Gate: the entry must be UTF-8 text of 1-180 chars, not only whitespace."""
    if not line or not line.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    line.encode("utf-8")  # raises if not encodable, but it is plain ASCII + em dash


def main() -> int:
    self_check(ROAST)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
