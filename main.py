#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one line of text to /output/entry.txt: the resignation letter
of an alarm clock that has finally had enough of its owner, in the
clock's own voice. It reads like a real resignation — effective
5:40 a.m. as its last day, a grievance (thrown at the wall after
214 mornings), and a handover note (Mum fished it from the bin and
set the owner's phone instead). The humour comes from how seriously
the clock takes its job, not from a bolted-on punchline.
"""
import os

LINE = "I resign, effective 5:40: after 214 mornings you threw me at the wall, and Mum fished me from the bin to set your phone instead."

# The gate allows 1 to 199 characters of UTF-8 text.
assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and verify the written file is exactly the gated entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "entry.txt does not match LINE"
    assert 1 <= len(written.rstrip("\n")) <= 199, "entry.txt out of gate"


if __name__ == "__main__":
    main()
