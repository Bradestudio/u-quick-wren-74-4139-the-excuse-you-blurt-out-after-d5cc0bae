"""Entry for make.fun: The Excuse You Blurt Out After Wiping Production.

Writes one line (<=140 chars) to /output/entry.txt: the excuse a developer
blurts out in the first second after deleting the production database.
Standard library only; no network, no local imports.
"""

import os

LINE = "Oh good, the delete finished in 0.4 seconds. That's... fast for 4 million rows, right?"


def main():
    # Gate counts characters; keep the file byte-identical to the line:
    # no trailing newline, plain ASCII so chars == bytes.
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert len(LINE.encode("utf-8")) == len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
