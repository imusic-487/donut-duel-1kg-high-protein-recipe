#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes the complete donut recipe (976 characters) to /output/entry.txt.
Python 3.13, standard library only. No network, no input files: the
recipe text lives in this file and is written out verbatim.
"""

import os

RECIPE_PARAGRAPHS = [
    "1 kg High-Protein Donuts (makes 24)",
    "Ingredients: 1 kg high-protein flour, 14 g instant yeast, 120 g sugar, "
    "4 eggs (about 200 g), 480 ml warm milk (40C), 100 g soft butter, "
    "15 g salt.",
    "Method: Mix flour, yeast, sugar and salt. Add eggs and warm milk, then "
    "knead 10 minutes until smooth. Work in the butter and knead 8 more "
    "minutes until elastic and stretchy. Cover and proof 60-75 minutes at "
    "28C until doubled in size. Roll 1.5 cm thick, cut 8 cm rings, and "
    "proof 30-40 minutes until puffy. Fry in oil at 175C for 60-75 seconds "
    "per side until golden. Drain on a wire rack.",
    "Toppings: 1) Vanilla glaze - 200 g icing sugar, 3 tbsp milk, 1 tsp "
    "vanilla extract; dip warm donuts. 2) Cinnamon sugar - 100 g sugar, "
    "2 tsp cinnamon; toss warm donuts in it.",
    "Tips: 1) Keep the oil at 175C - cooler oil soaks in and makes greasy "
    "donuts. 2) Proof until doubled, and use the poke test: it should "
    "spring back slowly, so they rise fully. 3) Glaze while warm and store "
    "airtight to stay soft.",
]

OUTPUT_PATH = "/output/entry.txt"


def build_recipe() -> str:
    """Join the recipe paragraphs with blank lines, ending with a newline."""
    return "\n\n".join(RECIPE_PARAGRAPHS) + "\n"


def main() -> None:
    recipe = build_recipe()
    # Gate self-check: the scorer only accepts UTF-8 text of 1-1000
    # characters that is not only white space. Refuse to write a
    # recipe that would fail it instead of silently emitting it.
    if not 1 <= len(recipe) <= 1000:
        raise ValueError(f"Recipe is {len(recipe)} characters, outside 1-1000")
    if not recipe.strip():
        raise ValueError("Recipe is blank")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(recipe)
    print(f"Wrote {len(recipe)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
