#!/usr/bin/env python3
"""Write one museum wall card from the year 3026 about a 2026 household object.

The placard was chosen by a paired tournament over 21 fresh candidates
(see the build notes beside this repository). The program only writes the
chosen text: no network, no randomness, no input files.
"""

import os

PLACARD = "Smoke Detector, 2026: a ceiling disc that screamed whenever toast burned and chirped once a minute at three in the morning when its battery died, a sound every household recognized and nobody could locate."
MAX_CHARS = 280
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def check_placard(text):
    """Refuse to write a placard the sealed gate would reject."""
    if not text or not text.strip():
        raise ValueError("placard must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("placard is %d characters, over the 280 limit" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("placard must be exactly one sentence")
    return text


def main():
    text = check_placard(PLACARD)
    out_dir = os.path.dirname(OUTPUT_PATH) or "."
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
