"""Worst-advice one-liner entry.

Writes a single confessional line to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
from pathlib import Path

LINE = (
    "'Don't sweat the small stuff.' I ignored a faint gas smell "
    "for a week; now my kitchen is open-plan."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry length {len(LINE)} outside 1-140 characters")
    if not LINE.strip():
        raise ValueError("entry must not be blank")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
