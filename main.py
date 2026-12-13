#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins — make.fun entry.

Writes one line to /output/entry.txt: a product review of being human.
One sentence, 23 words, closed by a two-star rating that is part of the
joke. No trailing newline; 143 characters.

How the joke is built — every part earns its place:
- "knees that predict rain": a specific, everyday human bug, not a
  generic "life is hard" line.
- "a brain that replays one embarrassing moment from 2009 every night":
  the one memory nobody asked to keep, on loop forever.
- "no refund policy": the product-review frame's punchline — you cannot
  return the product.
- "★★☆☆☆": two stars from a disappointed customer who still uses the
  product every single day.
"""

import os

# The line is assembled from its parts so each joke beat is visible.
SETUP = "Being human ships with knees that predict rain, "
MEMORY = "a brain that replays one embarrassing moment from 2009 every night, "
PUNCH = "and no refund policy. "
RATING = "★★☆☆☆"

LINE = SETUP + MEMORY + PUNCH + RATING

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180
MAX_WORDS = 25


def validate(text: str) -> None:
    """Gate checks: one line, 1-180 chars, one sentence, at most 25 words.

    The rating is stripped before counting so the stars never inflate the
    word count or look like a second sentence.
    """
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-180 characters"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"
    sentence = text[: -len(RATING)].strip()
    assert sentence.count(".") == 1, "line must be a single sentence"
    assert len(sentence.split()) <= MAX_WORDS, "line must be at most 25 words"


def main() -> None:
    text = LINE
    # A fixed constant: every run writes byte-identical output.
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
