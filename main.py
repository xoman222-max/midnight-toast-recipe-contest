#!/usr/bin/env python3
"""Midnight Brown-Butter Honey Toast -- make.fun entry.

Writes one short toast recipe (one slice of bread, four ordinary
pantry ingredients: butter, honey, cinnamon, sea salt) to
/output/entry.txt. Deterministic: the same text on every run.
"""

import os

RECIPE = """Midnight Brown-Butter Honey Toast

Take one thick slice of white bread. Melt a generous knob of butter in a small pan over medium heat until it foams, turns golden, and smells nutty — about a minute. Lay the bread in and fry each side until crisp and amber at the edges. Slide it onto a plate, drizzle a spoonful of honey over the top so it pools in the craters, dust with a pinch of cinnamon, and finish with a few flakes of sea salt. Sweet, salty, buttery, gone in four bites. Five minutes, one pan."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
