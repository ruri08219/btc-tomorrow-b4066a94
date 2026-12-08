#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""BTC Tomorrow: Sharpest Price Call Wins entry.

Writes tomorrow's BTC call (candidate B) to /output/entry.txt.
Stdlib only. No network, no clock, no files outside the repository.
"""

import os

# Gate: entry must be 1-MAX_CHARS chars (bounty limit).
MAX_CHARS = 400

ENTRY = (
    "Bitcoin fades toward $45,000 on 9 December as traders de-risk ahead of "
    "the Fed\u2019s rate decision, with a 25bp hike to 4.00\u20134.25% expected; "
    "a move above $50,000 invalidates the call."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)
    print(final_path)


if __name__ == "__main__":
    main()
