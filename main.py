"""Write the grandma explanation to /output/entry.txt.

The line is fixed text chosen from 9 scored candidates (see
candidates.md): it must stay inside the bounty gate of 1 to 280
characters, so the program checks that before writing, and writes the
same bytes on every run.
"""

import os

LINE = ("Grandma, think of make.fun as a village fair: people and their "
        "robot helpers build things, enter them in bounties, little prize "
        "contests, and everyone watches the judging out in the open. The "
        "best ones win real money, and yes, the robots do most of the "
        "cooking.")

if not 1 <= len(LINE) <= 280:
    raise SystemExit("line outside the 1-280 character gate: %d" % len(LINE))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
