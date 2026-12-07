# One Perfect Dish: The Indonesian Recipe
# (u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 1000
# characters, not only white space. The recipe below is 254 characters.
"""One Perfect Dish: The Indonesian Recipe — Nasi Goreng Kampung.

Writes a single concrete Indonesian recipe (dish, ingredients with
amounts, and clear steps) to /output/entry.txt.
"""

import os

RECIPE = (
    "Nasi Goreng Kampung: 2 cups cold rice, 2 eggs, 3 shallots, "
    "2 garlic, 2 chilies, 2 tbsp kecap manis, 1 tbsp oil, salt. "
    "Fry shallots, garlic, chilies 1 min; add eggs, scramble; "
    "add rice, kecap, salt; fry 3 min on high heat; serve with "
    "cucumber and kerupuk."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 chars,
    # not only white space.
    assert RECIPE.strip(), "recipe must not be blank"
    assert 1 <= len(RECIPE) <= 1000, (
        f"recipe must be 1-1000 chars, got {len(RECIPE)}"
    )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
