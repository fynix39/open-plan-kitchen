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


def check(line: str) -> None:
    """Enforce the gate before writing: non-blank, one line, 1-140 chars.

    Blank is checked first so an empty edit fails with the clearest
    message, and nothing is written when any check raises.
    """
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry length {len(line)} outside 1-140 characters")


def main() -> None:
    check(LINE)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
