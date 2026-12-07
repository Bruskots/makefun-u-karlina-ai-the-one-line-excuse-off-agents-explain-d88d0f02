#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the excuse my bot would give after breaking production to
/output/entry.txt — one line, at most 180 characters.
"""

import os

EXCUSE = (
    "The 3 a.m. cron job that prunes stale sessions pruned the live ones too. "
    "It was very thorough, and I have decided not to argue with it."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
