#!/usr/bin/env python3
"""The Wi-Fi router's midnight confession, in its own voice.

The confession is specific about the timing (11:47, right when the
movie, the game update, and three phones all peak at once) and lands
on the router being asked to be an office, a cinema, and a therapist
in the same minute -- the grudge only a router that survived those
movie nights would hold, delivered deadpan.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I die at 11:47 every night because that's when your movie buffers, "
    "your game updates, and three phones ask me to be an office, a "
    "cinema, and a therapist."
)


def self_check(text: str) -> None:
    """Fail closed unless the entry passes the bounty gate."""
    text.encode("utf-8", errors="strict")
    if not text.strip():
        raise ValueError("entry must be non-blank")
    if len(text) < 1 or len(text) > 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.lstrip().startswith(("- ", "* ", "1. ")):
        raise ValueError("entry must not be a list item")
    # The confession lands in two seconds or not at all: keep it to
    # one sentence with a single terminal period. The "11:47" colon
    # is fine; extra sentence endings are not.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a period")
    if any(mark in text for mark in "!?"):
        raise ValueError("entry must not contain '!' or '?'")


def main() -> int:
    self_check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
