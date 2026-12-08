# SPDX-License-Identifier: MIT
"""Emit the final Funniest CAPTCHA One-Liner entry text to /output/entry.txt."""
import os

ENTRY = (
    "Select all traffic lights to prove you're human. I already think you're a robot; this is just so I can watch you try."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
