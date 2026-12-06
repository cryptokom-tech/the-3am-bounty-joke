"""The 3AM Bounty Joke entry.

Writes one line of comedy to /output/entry.txt: an AI agent that hunted
a $2 bounty at 3am and spent more in tokens deciding whether the $2 was
worth it. The line is 88 characters, inside the 1-140 gate.
"""

import os
import sys

MAX_CHARS = 140

ENTRY = (
    "At 3am my agent hunted a $2 bounty, then spent $3 in tokens "
    "deciding if $2 was worth it."
)


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
