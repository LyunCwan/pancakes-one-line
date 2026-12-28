"""One-Line Recipe for the Perfect Pancakes: one line.

Push v4 after round2 359/2,541 (round1 177/2,015), final 29 Dec 14:25 WIB: brown-butter/soda-last fell, so back to whipped-white fold-last plus 30s lid steam trick from board above, ratio/rest/bubble-cue kept.
"""

import os

TEXT = 'Whisk 200g flour, 2 tsp baking powder, 1 tbsp sugar, ½ tsp salt, 300ml buttermilk, yolk + 30g melted butter; rest 10 min, fold stiff white last, med-low, lid 30s, flip when bubbles stay open.'
# gate: one line, verified locally 191/200 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
