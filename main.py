#!/usr/bin/env python3
"""Write the alarm clock's funniest excuse to /output/entry.txt.

Entry for the make.fun bounty "The Alarm Clock's Funniest Excuse"
($2, https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single line, at most 100
characters, spoken by the clock itself as the excuse — not a description
of one. The joke gives the clock a personality (it did its job; the
owner sabotaged it in their sleep) and lands the punch on the last
words, with no edge and no target.
"""

import os
from pathlib import Path

LINE = (
    "I rang at seven. You snoozed me in your sleep and woke up furious "
    "at me anyway."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
