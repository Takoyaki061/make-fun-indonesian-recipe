#!/usr/bin/env python3
"""Ayam Woku — Manado's Fiery Lemongrass Chicken.

Writes one concrete Indonesian recipe (967 characters) to
/output/entry.txt for the make.fun "One Perfect Dish: The Indonesian
Recipe" bounty. Python 3.13 standard library only; deterministic:
the same text is written on every run.
"""

import os

RECIPE = """Ayam Woku \u2014 Manado's Fiery Lemongrass Chicken

Hot lemongrass, lime leaf and chilli steam off the pan: glossy red sauce, charred edges, a bright herbal finish.

Serves 4 \u00b7 35 min \u00b7 one pan

800 g bone-in chicken thighs, in chunks
6 shallots \u00b7 4 garlic cloves \u00b7 6 red chillies \u00b7 8 bird's eye chillies
3 cm turmeric \u00b7 3 cm ginger \u00b7 3 candlenuts
2 lemongrass stalks, bruised \u00b7 3 daun jeruk
1 tbsp oil \u00b7 150 ml water \u00b7 1 tsp salt \u00b7 1 tsp palm sugar
1 handful kemangi (lemon basil)

1. Blend shallots, garlic, chillies, turmeric, ginger, candlenuts to a smooth paste.
2. Heat oil on medium-high; brown chicken 4 minutes a side until golden. Set aside.
3. Same pan, medium: fry paste, lemongrass and lime leaves 4 minutes, until dark, fragrant and the oil separates.
4. Return chicken with water, salt and sugar. Simmer 15 minutes, turning once, until cooked through and the sauce clings thick and red.
5. Off the heat, fold in kemangi until just wilted. Eat with hot rice."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: the sealed scorer only judges /output/entry.txt
    # when it is UTF-8 text of 1 to 1000 characters, not only whitespace.
    # Fail loudly here rather than submitting an unjudgeable entry.
    if not (1 <= len(RECIPE) <= 1000) or not RECIPE.strip():
        raise ValueError(
            "recipe must be 1-1000 non-blank characters, got %d" % len(RECIPE)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
