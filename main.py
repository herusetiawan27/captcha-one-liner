# SPDX-License-Identifier: MIT
"""CAPTCHA one-liner entry: write the judged line to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = (
    "Select all traffic lights to prove you're human. I already think "
    "you're a robot; this is just so I can watch you try."
)


def write_entry() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
