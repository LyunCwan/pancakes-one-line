"""One-line pancake recipe: ratio, leavening+acid, rest, pan heat, bubble flip cue, stiff-white trick."""

import os

TEXT = 'Whisk 200g flour, 2 tsp baking powder, ½ tsp soda, 1 tbsp sugar, ½ tsp salt, 300ml buttermilk (2:3), yolk, 30g butter; rest lumpy 10min, fold in stiff white, med-low pan, flip when bubbles stay open.'
# gate: one sentence, ratio 2:3, soda meets buttermilk acid, bubbles are the flip cue


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
