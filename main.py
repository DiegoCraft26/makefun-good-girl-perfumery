import os
import sys

RECIPE = """Good Girl, Inspired: A Kitchen Perfume
Notes: almond, coffee, tuberose, sambac jasmine, tonka bean, cocoa, vanilla.
10 g batch (about 12 mL), 0.01 g scale.

Ingredients
8.60 g 96% ethanol (perfumer's alcohol)
0.05 g benzaldehyde (almond aroma)
0.16 g coffee absolute
0.22 g cocoa absolute
0.22 g tuberose absolute
0.16 g sambac jasmine absolute
0.28 g tonka bean absolute
0.31 g vanilla absolute

Method
1. Wash and dry a 15 mL glass bottle with a tight cap.
2. Weigh in the seven aroma materials, then add the ethanol.
3. Cap and swirl gently; after 30 min, swirl again until clear.
4. Macerate 2 weeks in a cool, dark cupboard, swirl daily for 7 days.
5. Cure 2 more weeks in the same cupboard.
6. Patch test: dab 1 drop on clean, unbroken inner forearm; wait 24 h and stop if redness or itching appears. Flammable: keep from eyes, children and flames; do not drink. Use cosmetic-grade materials only.
7. Decant into a spray bottle, label with the date, and store cool and dark. Use within 1 year."""

DEFAULT_OUTPUT = "/output/entry.txt"


def write_recipe(path: str) -> None:
    if path == DEFAULT_OUTPUT:
        os.makedirs("/output", exist_ok=True)
    else:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


def main() -> None:
    write_recipe(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT)


if __name__ == "__main__":
    main()
