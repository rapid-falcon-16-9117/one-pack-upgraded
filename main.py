"""One Pack, One Seriously Upgraded Bowl.

Writes the final recipe text to entry.txt in $MAKEFUN_OUTPUT_DIR
(or /output when unset). Python 3.13 standard library only.
"""

import os

TEXT = """ONE PACK, UPGRADED: PEANUT-LIME BOWL
Base: 1 pack chicken instant noodles + 500ml water; keep the sachet.
Broth boost: 1 tbsp peanut butter, 1 tsp sesame oil, 1 tsp rice vinegar, 1 tsp chilli crisp.
Protein: 80g sliced raw chicken (or firm tofu).
Veg: 60g sliced mushrooms, 40g spinach.
Egg: 1 egg, boiled 6.5 min, peeled, halved.
Steps: 1) Boil 500ml water on high; add noodles + sachet, cook 3 min, stirring. 2) Add chicken and mushrooms, cook 2 min. 3) Off the heat, stir in peanut butter, sesame oil, vinegar and chilli crisp. 4) Fold in spinach 30 sec until wilted. 5) Bowl it; top with egg, 1 tbsp chopped spring onion, 1 tsp sesame seeds and a lime wedge.
Vary: 1) Swap chicken for 80g prawns + 1 tsp fish sauce. 2) Swap peanut butter for 1 tbsp tahini + 1 tsp honey.
Tips: 1) Add peanut butter off the heat so it stays silky, never gritty. 2) Cook noodles 30 sec less than the pack says; they finish in the hot broth. 3) Taste before extra salt: the sachet + vinegar already season it."""


def main() -> None:
    # Gate self-check: the competition requires 1-1000 characters.
    assert 1 <= len(TEXT) <= 1000, f"recipe is {len(TEXT)} chars, must be 1-1000"
    assert TEXT == TEXT.strip(), "recipe must not start or end with whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
