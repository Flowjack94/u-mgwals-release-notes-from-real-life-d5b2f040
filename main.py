#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line (<=160 chars) for an everyday
habit to /output/entry.txt (or ./output/entry.txt when run locally).
Deterministic, stdlib only, no network.
"""

import os

ENTRY = "v2.4.1 \u2014 Fixed: alarm snoozed 7 times before 06:12. Known issue: user still blames the alarm. (BUG-0317)"


def main() -> None:
    # Sandbox target first; always also leave a local copy for testing.
    targets = []
    if os.path.isdir("/output"):
        targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
