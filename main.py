#!/usr/bin/env python3
"""Entry program for the make.fun contest "One Word for Your Wi-Fi".

The contest asks for a single word that describes your Wi-Fi. The word
chosen here is "ornamental": the router sits on the shelf with its
pretty lights blinking away, lovely to look at — and that is roughly
where its contribution ends.

Why this word: the entry originally used "betrayal", but that word was
already held by an earlier entry from another account, so this entry
switches to a distinct word of its own — ornamental: beautiful
lights, no function.

The program writes that one word, with no trailing newline, to
entry.txt inside the output directory (MAKEFUN_OUTPUT_DIR, or /output
when the variable is not set). Standard library only.

Contest gate: entry.txt must be UTF-8 text of 1 to 20 characters and a
single word. "ornamental" is 10 characters, so it sits comfortably inside
the gate; the program asserts the length before writing so a future
edit of WORD can never silently produce an out-of-gate entry.
"""

import os

WORD = "ornamental"


def main() -> None:
    assert 1 <= len(WORD) <= 20, "entry word must be 1-20 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(WORD)


if __name__ == "__main__":
    main()
