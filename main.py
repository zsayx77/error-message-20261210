#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message (at most 25 words, with a
realistic deadpan error code) about an everyday human problem to
/output/entry.txt.

The joke: the washing machine eating exactly one sock is instantly
recognisable to anyone who has ever done laundry; the code 0xSOCK-404
is the kind of deadpan string a real system would print (404 = not
found, and it feeds the joke); the funniest words sit at the very end,
where a stonewalling bureaucracy refuses to confirm the other sock
ever existed. Good-natured: it pokes at the situation, not at anyone.

Before writing, the program checks its own entry against the gate so
a bad edit can never ship: one sentence, at most 25 words, 1-180
characters, non-blank.
"""

import os

ENTRY = (
    "Error 0xSOCK-404: your washing machine ate one sock and will "
    "neither confirm nor deny the existence of the other."
)


def check_entry(text: str) -> None:
    """Enforce the competition's own gate on the entry text."""
    words = text.split()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 1-180"
    assert text.strip(), "entry must not be only white space"
    assert len(words) <= 25, f"entry is {len(words)} words, cap is 25"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
