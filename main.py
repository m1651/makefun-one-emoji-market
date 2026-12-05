#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the single glyph that best
sums up the market on Sunday 6 December 2026.

What the market did most recently (Friday 4 December close, plus the
overnight crypto session into Saturday):
  - S&P 500 -1.47% to 7,297.07, Nasdaq -2.37%, Dow -0.77% -- a tech-led
    washout after November payrolls unexpectedly shed 6,000 jobs and
    Nvidia fell 7.8% on a delayed filing and an OpenAI revenue miss.
  - Bitcoin flash-crashed overnight to about $41,700, its lowest since
    January 2024, down roughly 30% in 45 hours from its Dec 3 high,
    with about $3.7B of leveraged positions liquidated and the Fear &
    Greed Index at 9 -- extreme fear.

One word for all of it: bloodbath. One glyph for that word: a drop of blood.
"""

import os
import tempfile

ENTRY = "\U0001fa78"  # 🩸 BLOOD -- the market bled, everywhere, all at once.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Guard the gate before touching the disk: exactly one character,
    # and not whitespace -- a single emoji, nothing else.
    if len(ENTRY) != 1 or ENTRY.isspace():
        raise ValueError("ENTRY must be exactly one non-whitespace character")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write atomically so an interrupted run can never leave a partial file.
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        # mkstemp creates the temp file mode 0600; the grader reads
        # /output as a different user, so make it world-readable
        # before the atomic rename (the mode travels with the file).
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
        # Belt and braces: the mode must be 0644 on the final path too.
        os.chmod(OUTPUT_PATH, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
