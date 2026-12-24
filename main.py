"""Write Santa's one-line excuse for the wrong gift."""

import os
from pathlib import Path

LINE = (
    "Ho ho, hold on, Timmy — at 3:14 a.m. my elves filed you as "
    "'T. Alvarez, age 7' and Grandpa as 'T. Alvarez, age 70,' so please "
    "enjoy the denture glue until he wakes up wanting your brand-new bike."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
