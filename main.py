#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a complete upgraded instant-noodle recipe (one single pack) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same text every run.
"""

import os

RECIPE = """PEANUT-LIME CRUNCH NOODLES: 1 pack instant noodles (85 g, chicken; keep its sachet).

BOOST: 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp lime juice, 1/2 tsp sugar, 1 tsp soy sauce, in 400 ml water with the seasoning.
PROTEIN: 1 egg; 80 g cooked chicken, shredded (or 100 g tofu, cubed).
VEG: 40 g carrot, 40 g cabbage, shredded; 2 spring onions, sliced.
TOP: 1 tbsp crushed peanuts, 1 tsp fried garlic, 1 lime wedge.

COOK (medium-high): 1. Boil 400 ml water; whisk in seasoning and boost (30 sec). 2. Noodles 2 min, stirring. 3. Carrot and cabbage 1 min. 4. Egg in a corner, cover, 1 min (white set, yolk runny). 5. Bowl up, pour over broth, top with chicken, onion, peanuts, garlic, lime. Eat at once.

VARIATIONS: (1) Spicy-sour: tahini for peanut butter, double lime. (2) Breakfast: 2 rashers bacon, fried crisp, for chicken.

TIPS: (1) 400 ml broth only -- more drowns the seasoning. (2) Lime off the boil, so brightness survives. (3) Serve at once; noodles in broth go soggy in 2 min."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
