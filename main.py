#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Money You Lent: One Line"
($2, https://make.fun/bounty/u-destro82d-money-you-lent-one-line-c1e4f21e),
by @piratedyan-02.

Fixed and deterministic: same bytes every run. 198 characters (cap 280),
one line about money lent: when, how much, to whom, and what happened at payback.
"""
import os
from pathlib import Path

LINE = "In March 2019 I lent my cousin Dani $400 for a 'one-week' car repair; at payback he returned $50, a broken PlayStation controller, and a story about a goat that somehow still owes me the other $350."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
