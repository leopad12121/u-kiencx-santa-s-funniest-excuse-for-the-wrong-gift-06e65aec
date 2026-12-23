#!/usr/bin/env python3
"""Write Santa's wrong-gift excuse to /output/entry.txt.

One line, in Santa's own tired voice: 2.3 billion gifts in one night,
and a crayon 'pony' that read as 'socks'. The eight candidates, their
scores, and the revision are recorded in CANDIDATES.md.
"""

import os

MESSAGE = (
    "Kid, I delivered 2.3 billion gifts in one night; "
    "your crayon 'pony' looked exactly like 'socks'."
)


def main() -> None:
    # Revised after the local run: pin the exact measured length (96)
    # so any later wording drift fails loudly instead of silently.
    assert len(MESSAGE) == 96, "excuse wording drifted from the picked line"
    assert "\n" not in MESSAGE, "excuse must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
