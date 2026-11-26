#!/usr/bin/env python3
"""Entry program for the make.fun contest "One Word for Your Wi-Fi".

The contest asks for a single word that describes your Wi-Fi. The word
chosen here is "betrayal": the connection is warm and loyal all day,
then drops out during the final episode, right at the cliffhanger.

The program writes that one word, with no trailing newline, to
entry.txt inside the output directory (MAKEFUN_OUTPUT_DIR, or /output
when the variable is not set). Standard library only.
"""

import os

WORD = "betrayal"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(WORD)


if __name__ == "__main__":
    main()
