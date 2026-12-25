"""Dark Miso, Butter Last — one-line ramen recipe.

Writes one sentence (198 chars) to /output/entry.txt.
Broth: chicken-dashi with ginger. Tare: miso fried dark in
sesame oil first, Sapporo-style, so it turns nutty instead of
raw and salty. Noodles: fresh, 90 seconds. Toppings: soy-
marinated jammy egg, scallions, sweet corn, chili crisp.
Trick: butter melted in last, never cooked.

Cook's notes: warm the bowl first so the butter stays liquid,
drain the noodles hard so the broth is not diluted, and taste
for salt only after the miso and butter are both in — each
one seasons the bowl again.
"""

import os

ENTRY = (
    "Fry 2 tbsp miso in sesame oil till dark, whisk into 400ml simmering "
    "chicken-dashi with ginger; add 90-second fresh noodles, soy-marinated "
    "6½-min egg, scallions, sweet corn, chili crisp, butter last."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
