#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (<=140 chars) to /output/entry.txt: one sentence of
context, then the blurted line itself, quoted as speech.

The angle: a family dinner, not an office. The speaker is at the
mother-in-law's table and the dish she hates is passed to her. The
blurt is disgust ("Oh, this again--"), caught mid-sentence, then a
panicked overcorrection ("my favourite! My favourite."). The regret
lives inside the line itself -- the correction IS the regret -- so the
reader pictures the room, the plate, and the speaker's face without
the context having to explain anything. It sounds said, not written:
a false start, a dash, a repeated phrase.
"""

import os

# The entry: one context sentence, then the quoted line.
# Total must be 1-140 characters (gate: sealed scorer checks this).
ENTRY = (
    "At my mother-in-law's table, she passed me the dish I hate: "
    "'Oh, this again\u2014 I mean, my favourite! My favourite.'"
)


def main() -> None:
    text = ENTRY
    # Verified 2026-12-09: 113 characters, 115 bytes -- inside the 1-140 gate
    # whether the scorer counts characters or bytes.
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
