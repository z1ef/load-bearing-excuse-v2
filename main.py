#!/usr/bin/env python3
"""Load-Bearing Excuse v2 — make.fun one-line entry.

The entry is a single sentence about a temporary Friday ship whose
typo ('paymnet_ok') became load-bearing: billing, fraud, and the iOS
app all parse the misspelling as success, so fixing the spelling
would fail 41,000 checkouts a day. The typo is the API contract.

Program contract: when run, write the entry line to
/output/entry.txt (UTF-8, line plus a trailing newline). Pure
stdlib, no network, no stdin. The grader runs this twice as
uid 65534 against a root-owned /output, so the program must never
chmod, remove, or rename /output itself; it only ensures the
directory exists and writes the file inside it.
"""

import os

# The entry line: 197 characters / 199 bytes in UTF-8 (the em dash
# accounts for the 2 extra bytes). Kept verbatim — do not "fix" the
# 'paymnet_ok' spelling; that typo is the whole joke.
ENTRY_LINE = "I shipped it 'temporary' on a Friday, but billing, fraud, and the iOS app parse its typo 'paymnet_ok' as success — fix the spelling and 41,000 checkouts a day fail, so the typo is our API contract."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # exist_ok=True: an already-existing root-owned /output is fine.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
