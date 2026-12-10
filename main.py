#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to /output/entry.txt: the "your session has
expired, please log in again" notice, rewritten as funny and as painful
as possible.

Standard library only; deterministic; no network.
"""

import os

# The joke is built in two beats so the punchline lands last: the setup
# restates the notice, the punchline re-homes the victim's unsaved work.
SETUP = "Your session has expired. Please log in again - your unsaved work has already moved in with"
PUNCHLINE = "a family that hits Ctrl+S every 30 seconds."

LINE = SETUP + " " + PUNCHLINE

# The competition's gate, enforced here: one line, 1-199 characters.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
