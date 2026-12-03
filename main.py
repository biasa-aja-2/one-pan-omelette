"""One Pan, One Perfect Omelette.

Writes a single complete omelette recipe to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, OUTPUT_DIR, or /output). Pure stdlib,
deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "THE PERFECT ONE-PAN OMELETTE.\n"
    "\n"
    "You need: 3 eggs, 1 tbsp cold milk, 1 tbsp butter, "
    "2 tbsp Gruyere, 2 tbsp chives, 1/4 tsp salt, pepper.\n"
    "\n"
    "1. Whisk the eggs, milk, salt and pepper for 20 seconds, "
    "until frothy — never overbeat.\n"
    "2. Melt the butter in a 20 cm pan over medium heat, "
    "1 minute, until foaming; swirl to coat.\n"
    "3. Pour in the eggs. Stir gently for 30 seconds, pulling the "
    "set edges to the centre, then leave 20 seconds to set.\n"
    "4. Scatter the cheese and chives over one half, fold, "
    "slide onto a warm plate. Total: 2 minutes. Serve at once.\n"
    "\n"
    "VARIATIONS: Mushroom & thyme — saute 4 sliced mushrooms in the "
    "butter 2 minutes first. Smoky Spanish — add 2 tbsp diced "
    "chorizo and smoked paprika.\n"
    "\n"
    "TIPS: 1) Take the pan off the heat 20 seconds early — the eggs "
    "finish on the plate, so they stay soft, never rubbery. "
    "2) Cold milk and gentle whisking trap air for a fluffy lift. "
    "3) Medium heat only — high heat browns the eggs before the "
    "centre sets, so the omelette turns golden, never scorched."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
