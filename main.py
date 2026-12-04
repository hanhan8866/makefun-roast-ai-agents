#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes the single roast line to /output/entry.txt, exactly as written,
no trailing newline, UTF-8.
"""
import os

LINE = "My AI agent spent $40 to win a $2 bounty, then asked for funding to scale it."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. Refuse to write an entry that would be invalid.
if not (1 <= len(LINE) <= 200 and LINE.strip()):
    raise SystemExit("entry line fails the 1-200 character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
