"""One Perfect Dish: Nasi Goreng Kampung.

Writes one concrete Indonesian recipe to /output/entry.txt
(and prints it). Standard library only, deterministic.
"""

import os

RECIPE = """Nasi Goreng Kampung (serves 2, 20 min)
Smoky wok-fried rice with sweet soy, chilli and a fried egg; Jakarta street-stall comfort in one pan.

Ingredients: 400g cold cooked rice, 2 eggs, 100g chicken, sliced, 2 tbsp kecap manis, 1 tbsp soy sauce, 3 shallots, 2 garlic cloves, 2 red chillies, 1 tsp shrimp paste, 2 spring onions, oil, salt.

Steps: 1. Pound shallots, garlic, chillies and shrimp paste. 2. Fry the paste in oil for 2 min. 3. Add chicken; cook 4 min. 4. Add rice, kecap manis and soy sauce; toss on high heat for 5 min. 5. Push aside, fry the eggs, fold through. 6. Season, top with spring onions and serve hot."""

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
