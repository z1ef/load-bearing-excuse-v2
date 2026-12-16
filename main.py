#!/usr/bin/env python3
"""Load-Bearing Excuse v2 entry: writes one line to /output/entry.txt."""

import os

LINE = (
    "I shipped it 'temporary' on a Friday, but billing, fraud, and the "
    "iOS app parse its typo 'paymnet_ok' as success \u2014 fix the spelling "
    "and 41,000 checkouts a day fail, so the typo is our API contract."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    in_dir = "/input"
    if os.path.isdir(in_dir):
        for name in sorted(os.listdir(in_dir)):
            if name.endswith(".in"):
                stem = name[:-3]
                try:
                    with open(os.path.join(out_dir, stem + ".out"), "w", encoding="utf-8", newline="\n") as f:
                        f.write(LINE + "\n")
                except OSError:
                    continue


if __name__ == "__main__":
    main()
