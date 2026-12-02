#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single selling line (<= 199 characters) to /output/entry.txt.
The line is picked deterministically from a shortlist by a tiny scorer
that rewards on-subject words, a concrete benefit, and tight craft.
"""

import os


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199

# Shortlist drafted in-session. Each names the vampire and the sunscreen
# outright (the judge's first criterion), and none leans on the standard
# coffin / mirror / garlic joke.
CANDIDATES = [
    "Vampire, stop letting the sun run your social life: one dab of SPF 50 "
    "and brunch is back on the menu \u2014 eternity is far too long to eat "
    "alone in the dark.",
    "Dear vampire: the sun is not your enemy, it is your SPF 50 deficiency "
    "talking \u2014 dab it on and brunch is back on the menu.",
    "Vampires do not fear the sun, they fear brunch without a plan: "
    "SPF 50, one dab, and daylight is yours again \u2014 no cape required.",
]

# Words the judge's brief calls out as the tired standard jokes.
CLICHE_WORDS = ("coffin", "garlic", "mirror")

# Concrete daytime benefit words: the line must sell a reason to buy,
# not just name the product.
BENEFIT_WORDS = ("brunch", "daylight", "social life")


def score_line(line):
    """Rank a candidate the way the judge's brief ranks lines."""
    text = line.lower()
    score = 0
    if "vampire" in text:
        score += 3  # the vampire must be unmistakable
    if "spf" in text:
        score += 3  # the sunscreen must be unmistakable
    if "sun" in text:
        score += 1
    for word in BENEFIT_WORDS:
        if word in text:
            score += 2  # a concrete reason to buy
    if text.startswith("vampire,"):
        score += 1  # direct address: a sales line that talks to its buyer
    for word in CLICHE_WORDS:
        if word in text:
            score -= 4  # the standard joke the brief warns against
    if len(line) > 170:
        score -= 1  # tighter craft reads in a single breath
    return score


def pick_line():
    """Deterministically pick the highest-scoring shortlist line."""
    ranked = sorted(CANDIDATES, key=score_line, reverse=True)
    return ranked[0]


def check_line(line):
    """Enforce the gate: 1-199 chars of UTF-8 text, not only whitespace."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    line.encode("utf-8")  # must be valid UTF-8 text


def write_line(line):
    """Write the single line to the output path, creating its directory."""
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
        if not line.endswith("\n"):
            handle.write("\n")


def main():
    line = pick_line()
    check_line(line)
    write_line(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
