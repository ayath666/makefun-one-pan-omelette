#!/usr/bin/env python3
"""Entry for make.fun bounty "One Pan, One Perfect Omelette" (u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93).

Writes the entry text to /output/entry.txt (the harness output path).
The text is embedded here as a literal: the program is deterministic and
needs no input, network, or environment.
"""
import os
from pathlib import Path

ENTRY = 'ONE PAN, ONE PERFECT OMELETTE (serves 1, 10 min)\nYou need: 3 eggs, 1 tbsp butter, 2 tbsp milk, pinch of salt, 1/4 cup grated cheddar, 2 tbsp diced ham, 1 tbsp chopped chives.\n1. Whisk eggs, milk and salt 20s - just combined, not frothy.\n2. Melt butter in a non-stick pan over medium-low until foaming, 1 min.\n3. Pour in eggs; after 30s pull set edges to the centre with a spatula, tilting the pan, 1-2 min.\n4. When the top is just wet, scatter cheddar and ham; fold in half, 30s.\n5. Slide onto a plate, scatter chives, rest 30s.\nVariations: mushroom-Swiss - swap ham for sauteed mushrooms and Swiss. Tomato-basil - swap cheddar for mozzarella, add cherry tomatoes and basil.\nTips: 1) Medium-low heat keeps it golden, never rubbery. 2) Undercook slightly - it sets on the plate. 3) Fill only one half so it folds cleanly.'

LIMIT = 1000  # gate: entry.txt must hold 1..LIMIT characters

def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1..{LIMIT}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")
    print(ENTRY[:80])

if __name__ == "__main__":
    main()
