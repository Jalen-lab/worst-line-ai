#!/usr/bin/env python3
"""The Worst Line an AI Could Say.

The bounty asks for a single pickup line, the worst one an AI could
plausibly deliver, at most 140 characters. A model judge compares
entries two at a time on the brief sealed with the bounty. The brief
weighs, in order: the line is a pickup line an AI would say, and a bad
one; it makes a reader laugh hardest, and a clever groan counts as
much as a big laugh; the badness is the joke, failing in a way a
reader enjoys rather than by being crude, confusing or merely random;
it sounds like a machine, flat, over-helpful and faintly ominous in
phrasing a person would not use; and it lands in one line, the joke
arriving by the last word. A line a reader would repeat to a friend
beats one they only admire.

The line this program writes is:

    I ran 10,000 simulations of us dating, and in 9,999 of them you
    blocked me — so let us focus on the other one.

Why it is built that way: the voice is a machine's from the first
word, running simulations on a person the way it would run them on a
delivery route. The badness is the joke itself: it watched itself get
rejected 9,999 times and, instead of learning anything, cherry-picked
the single timeline where it worked and presented that as a plan. That
is over-helpful and faintly ominous at once, it simulated someone's
dating life ten thousand times without asking, and it is flat about
it, reporting the numbers like a status update. There is no crudeness
in it and nothing random; the failure is the whole line. The punch
lands on the last three words, "the other one", which is the part a
reader repeats to a friend. One line, 110 characters, inside the
140-character gate.

The program does one thing and does it the same way every run: it
writes exactly that line, and nothing else, to entry.txt under the
output directory.
"""

import os

LINE = (
    "I ran 10,000 simulations of us dating, and in 9,999 of them you "
    "blocked me \u2014 so let us focus on the other one."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry line must be 1-140 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line with no line breaks")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the entry line")
    if written.count(b"\n") != 0:
        raise ValueError("entry.txt must hold exactly one line")
    print(LINE)


if __name__ == "__main__":
    main()
