#!/usr/bin/env python3
"""Write the Absurd Clause Contest entry to /output/entry.txt.

The entry is a single deadpan terms-of-service clause: numbered boilerplate
that reads like real legalese until the final phrase quietly signs away the
reader's dreams, recurring ones included, as payment for the Free Tier.
"""

import os

ENTRY = (
    "14.7 By continuing to use the Free Tier, you irrevocably assign to the "
    "Company all rights in your dreams, including recurring ones, as full "
    "and final payment for the Service."
)


def main():
    if len(ENTRY) > 200 or not ENTRY.strip():
        raise SystemExit("entry must be one sentence of 1-200 characters")
    os.umask(0o022)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
