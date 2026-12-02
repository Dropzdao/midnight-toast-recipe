"""Midnight Toast entry for make.fun.

Writes the recipe text to /output/entry.txt when run.
Deterministic, no network, no randomness.
"""

import os

RECIPE = (
    "Midnight Honey-Chilli Peanut Toast\n"
    "\n"
    "Toast 1 thick slice of white bread until golden, crisp at the edges. "
    "While it's still hot, spread on a thin knob of butter so it melts into "
    "the crumb. Smear 1 tablespoon of crunchy peanut butter edge to edge. "
    "Drizzle 1 teaspoon of honey in zigzags, then scatter a pinch of chilli "
    "flakes over the top. The heat wakes the chilli, the honey turns glossy "
    "and sweet, the peanut butter goes warm and salty against the crackling "
    "crust. Sweet, salty, a little fire - 3 minutes, no pan, no washing up. "
    "Eat it standing in the kitchen, still warm."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
