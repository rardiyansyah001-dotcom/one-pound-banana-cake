"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas, amounts in pounds and grams,
mixing and baking steps with times and temperatures, two variation ideas
and three fail-proof tips) to /output/entry.txt.

Deterministic: the text is fixed, no randomness, no network, no clock.
"""

import os

RECIPE = (
    "1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (9), "
    "very ripe bananas (4, black-spotted). Heat oven to 180\u00b0C (350\u00b0F); "
    "butter and line a 23 cm round tin. Mash the bananas well. Cream butter and sugar "
    "4 min until pale and fluffy. Beat in eggs one at a time, then bananas "
    "and 1 tsp vanilla. Fold in flour, 1 tsp baking powder, \u00bd tsp soda, "
    "\u00bd tsp salt, just until no streaks remain. Bake 50\u201355 min until "
    "deep gold, a skewer comes out with moist crumbs and the top springs "
    "back. Cool 10 min in the tin, then turn out. Slice warm: tender golden "
    "crumb, caramelised edges, banana in every bite, warm toffee in the air.\n"
    "Variations: (1) Brown-butter walnut: brown the butter; add 100 g "
    "toasted walnuts. (2) Chocolate swirl: marble in 100 g melted dark "
    "chocolate.\n"
    "Tips: (1) Moist crumb: weigh, don't scoop; stop once streak-free "
    "\u2014 overmixing dries it. (2) Even rise: room-temperature butter and "
    "eggs; a fully hot oven. (3) Banana flavour: bananas black all over "
    "\u2014 under-ripe fruit bakes bland."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"recipe is {len(text)} characters, must be 1-1000")
    if not text.strip():
        raise ValueError("recipe is only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {OUTPUT_PATH}: {len(text)} characters, "
          f"{len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
