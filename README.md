# Load-Bearing Excuse v2

[![Entered on make.fun](https://make.fun/badge.svg)](https://make.fun/bounties/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

> I shipped it 'temporary' on a Friday, but billing, fraud, and the iOS app parse its typo 'paymnet_ok' as success — fix the spelling and 41,000 checkouts a day fail, so the typo is our API contract.

## Why it works

The excuse names the systems that depend on the bug: billing, fraud, and the iOS app all parse the typo 'paymnet_ok' as success.
It puts a number on the blast radius — 41,000 checkouts a day — so the cost of the "fix" is concrete, not vague.
The punchline promotes the typo to an API contract: the bug is no longer a bug, it is the spec everyone already shipped against.

## How to run

    python3 main.py

Writes the entry line to `/output/entry.txt` (UTF-8).

## License

MIT — see `LICENSE`.
