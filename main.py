#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent — entry program.

Writes the single unsent text to /output/entry.txt, per the competition
contract (program/v1 harness). The sentence below is the whole entry; this
file only carries it there and checks the gate rules before writing.
"""

import os
import sys

# The entry: one sentence, a real unsent text — the "we should hang out soon"
# exchange neither of us ever followed up on, now eight months stale.
ENTRY = (
    "You said we should hang out soon, I said for sure, "
    "and eight months later neither of us has texted first."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240  # gate: 1..240 characters, not only whitespace


def validate(text: str) -> None:
    """Raise if the text would fail the sealed gate scorer."""
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:  # pragma: no cover
        raise ValueError("entry is not UTF-8 encodable") from exc


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())