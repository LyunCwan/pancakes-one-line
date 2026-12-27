"""One-line pancake recipe v2: soda goes in last so the fizz lifts in the pan, not the bowl.

Round 1 rank 177/2015; the entry ranked just above used soda-last, so v2
keeps ratio/rest/bubble-cue and moves soda to the final fold.
"""

import os

TEXT = "Whisk 200g flour, 2 tsp baking powder, 1 tbsp sugar, ½ tsp salt, 300ml buttermilk, yolk, 30g butter; rest lumpy 10 min, fold stiff white + ½ tsp soda last, med-low pan, flip when bubbles stay open."
# gate: <=200 chars, one sentence, soda last, bubbles are the flip cue; verified locally 197/200


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
