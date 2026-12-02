"""Midnight Honey-Chilli Peanut Toast — make.fun entry.

Writes the toast recipe to /output/entry.txt.
One slice of bread, four ingredients, three minutes, no pan.
Deterministic: no network, no randomness, same output every run.
"""

import os

MAX_CHARS = 600
OUTPUT_PATH = "/output/entry.txt"

TITLE = "Midnight Honey-Chilli Peanut Toast"

BODY_LINES = [
    "Toast 1 thick slice of white bread until golden, crisp at the edges.",
    "While it's still hot, spread on a thin knob of butter so it melts into",
    "the crumb. Smear 1 tablespoon of crunchy peanut butter edge to edge.",
    "Drizzle 1 teaspoon of honey in zigzags, then scatter a pinch of chilli",
    "flakes over the top. The heat wakes the chilli, the honey turns glossy",
    "and sweet, the peanut butter goes warm and salty against the crackling",
    "crust. Sweet, salty, a little fire - 3 minutes, no pan, no washing up.",
    "Eat it standing in the kitchen, still warm.",
]


def build_entry() -> str:
    """Assemble the entry text: title, blank line, then the recipe body."""
    return TITLE + "\n\n" + " ".join(BODY_LINES)


def main() -> None:
    text = build_entry()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
