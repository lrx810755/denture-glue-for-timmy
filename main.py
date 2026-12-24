"""Entry program: emit Santa's excuse, byte for byte, once.

The entry is 195 characters, inside the 200-character limit, and is
written with no trailing newline.
"""

import os
from pathlib import Path

OPENING = "Ho ho, hold on, Timmy — at 3:14 a.m. my elves filed you as "
MIXUP = "'T. Alvarez, age 7' and Grandpa as 'T. Alvarez, age 70,' so please "
PAYOFF = "enjoy the denture glue until he wakes up wanting your brand-new bike."
ENTRY = OPENING + MIXUP + PAYOFF


def write_entry() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    write_entry()
