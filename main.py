#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes the single status line (140 characters or fewer) to
/output/entry.txt. Outside the grader, MAKEFUN_OUTPUT_DIR stands in
for /output. Python standard library only; deterministic.
"""

import os

# The line: names the hour, says production is down without panic,
# reassures on data, promises a next update, and lands the joke on
# the one thing a 3 A.M. outage always actually hurts.
LINE = (
    "3 A.M. status: down, not out. Data safe, engineers caffeinated, "
    "next update in 15 minutes — the only casualty so far is our sleep schedule."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
