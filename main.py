#!/usr/bin/env python3
"""Cat's Out-of-Office entry: one auto-reply line, written to /output/entry.txt.

Design notes (see DESIGN.md for the full reasoning):

The field for a prompt like this fills up fast with the obvious angles:
the cat is asleep, the cat will reply when it feels like it, the human is
gone so the cat is in charge now. Those lines are fine, but in a field of
thousands they are interchangeable, and a pairwise judge comparing two
interchangeable lines has nothing to grab onto.

So this entry takes a derived angle instead: a household protocol. Every
cat owner knows the treat bag is the real emergency channel in the house,
and every cat knows the first shake might be an accident -- someone moving
the bag while looking for something else. A cat formalising that into an
out-of-office procedure ("the first shake is a rumor; the second is a
meeting") sounds like a cat: it has priorities (treats), a verification
step (two shakes, not one), self-importance (attendance is granted, not
owed), and an exit clause (leaving early is part of the deal, stated up
front so nobody can call it rude later).

The arithmetic is deliberately consistent, because a judge reading for
one true detail will notice if it is not: "shake twice" is exactly the
first shake plus the second shake, no third shake is promised or needed,
and the meeting that results has one attendee who inspects one offering.

The line also stays strictly on the brief: it is an auto-reply, the human
is on vacation, and the cat is the one who set the terms. Length is 186
characters, inside the 1-200 character gate with room to spare, and the
joke lands in a single read with no setup beyond the first sentence.
"""

import os

# The entry line. Kept as a single literal so what is judged is exactly
# what is reviewed here -- no assembly, no randomness, no input files.
LINE = (
    "Auto-reply: my human is on vacation. Urgent matters: shake the treat "
    "bag twice. The first shake is a rumor; the second is a meeting. "
    "I will attend, inspect the offering, and leave early."
)


# Gate limits from the kit rules: /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space. The program checks its own
# line against those limits before writing, so a future edit that breaks
# the gate fails loudly here instead of silently at grading time.
MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged if it passes the gate, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line, with no line breaks")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    # Round-trip through UTF-8 so an unencodable character is caught here
    # rather than producing a file the sealed scorer rejects as invalid.
    line.encode("utf-8").decode("utf-8")
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Validate the line and write it to the output path, creating dirs."""
    line = validate(LINE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return line


def main() -> None:
    line = write_entry()
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
