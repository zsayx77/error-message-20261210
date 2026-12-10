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
"""

import os

ENTRY = (
    "Error 0xSOCK-404: your washing machine ate one sock and will "
    "neither confirm nor deny the existence of the other."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
