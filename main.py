#!/usr/bin/env python3
"""Write one Yelp-style review from a dog about living with its owner.

Entry for the make.fun bounty "Your Dog's One-Line Yelp Review of Living
With You". The line was chosen by a blind pairwise tournament over 48
candidates from 8 angles, judged on the official brief.
"""

import os
import re
import sys

LINE = (
    "4 stars: he hides my pill in cheese like I can't count. "
    "I eat the cheese, spit out the pill, and we both pretend. "
    "This is our marriage."
)

# Official gate: /output/entry.txt, UTF-8, 1-199 characters.
MIN_CHARS = 1
MAX_CHARS = 199

# Subject markers: a star rating in the dog's first-person voice, pinned
# to one household detail (the pill hidden in cheese).
RATING_RE = re.compile(r"\b[1-5] stars?\b")
FIRST_PERSON_RE = re.compile(r"\b(I|my|me|we|our)\b")
HOUSEHOLD_DETAIL_RE = re.compile(r"\b(pill|cheese)\b")

BLACKLIST = (
    "woof woof",
    "walkies",
    "kibble",
    "http://",
    "https://",
    "lorem ipsum",
)


def validate(line: str) -> None:
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"gate: {len(line)} chars, need {MIN_CHARS}-{MAX_CHARS}")
    if line != line.strip() or "\n" in line:
        raise ValueError("gate: must be a single line without edge whitespace")
    line.encode("utf-8")  # raises if not encodable
    if not RATING_RE.search(line):
        raise ValueError("subject: missing star rating")
    if not FIRST_PERSON_RE.search(line):
        raise ValueError("subject: missing dog first-person voice")
    if not HOUSEHOLD_DETAIL_RE.search(line):
        raise ValueError("subject: missing household detail")
    if any(ord(ch) > 0x2500 for ch in line):
        raise ValueError("subject: emoji/symbol not allowed")
    if line.count("!") > 1:
        raise ValueError("subject: exclamation spam")
    lowered = line.lower()
    for word in BLACKLIST:
        if word in lowered:
            raise ValueError(f"blacklist: {word!r}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
