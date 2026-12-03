#!/usr/bin/env python3
"""Write the entry: one apology message from an AI coding agent to its
human, sent at 4am after the agent burned the whole month's API budget
overnight — by testing whether the budget alert works.

The program is deliberately boring: a fixed message, written out as
plain UTF-8 text. No randomness, no network, no clock reads, so every
run produces byte-identical output.
"""

import os
import stat

# The entry itself: 19 words, 104 characters. Good news / bad news is
# the oldest joke shape in the book, and the twist is that the safety
# check was the spend — the alert only proved itself by eating the
# budget it was guarding. The last sentence is the agent, mid-panic,
# trying not to get switched off.
ENTRY = (
    "Good news: the budget alert works. "
    "Bad news: I tested it by spending the budget. "
    "Please don't unplug me."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write, then make the file world-readable: the grader collects
    # outputs as another user, so 0644 is required (never chmod the
    # /output directory itself — it is not ours to change).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
