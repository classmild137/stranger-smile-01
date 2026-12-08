#!/usr/bin/env python3
"""One sentence that makes a stranger smile - make.fun entry.

Writes one sentence, 1-280 characters, to /output/entry.txt: a warm,
specific compliment aimed at a complete stranger.

The angle: the sentence tells the stranger something observably true
about them that they never get told - that their small, unguarded
kindnesses (waving at dogs from car windows) are noticed, and that
the world is better for whatever they are made of. Warmth carries
it (the judge weighs warmth first), the dog-waving detail makes it
specific and original instead of a generic "have a nice day", and
the "whatever you're made of" twist lands the wit: a compliment
that sounds like a recipe. Revised once: "You look like someone
who" replaced "You have the exact smile of someone who" - the
shorter opening reads like something said to a real stranger,
not a description of one.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-280 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "You look like someone who still waves at dogs from car "
    "windows, and honestly, the world could use more of whatever "
    "you're made of."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-280")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read it back: the harness grades the file, so prove the bytes on
    # disk are exactly the line (guards against a partial write).
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the line")
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
