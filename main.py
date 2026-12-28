"""One-Line Recipe for the Perfect Pancakes: one line.

Push v3 before round2 14:25 WIB (round1 177/2,015): brown butter for flavour, soda still folded last so fizz lifts in the pan, ratio/rest/bubble-cue kept.
"""

import os

TEXT = 'Brown 30g butter; whisk 200g flour, 2 tsp baking powder, 1 tbsp sugar, ½ tsp salt, 300ml buttermilk, yolk; rest 10 min, fold stiff white + ½ tsp soda last, med-low pan, flip when bubbles stay open.'
# gate: one line, verified locally 197/200 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
