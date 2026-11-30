#!/usr/bin/env python3
"""Write the make.fun donut recipe entry to /output/entry.txt."""

from pathlib import Path

RECIPE = """Glazed Protein Donuts (1 kg high-protein flour)

Mix: 1000 g high-protein flour, 10 g instant yeast, 80 g sugar, 8 g salt, 480 ml warm milk (38 C), 2 eggs, 60 g melted butter. Knead 10 min until smooth and elastic; strong flour needs full gluten work. Proof covered 1 hour until doubled. Roll 2 cm thick, cut 12 donuts, proof 35 min until puffy. Fry at 175 C, 90 sec per side; drain on a wire rack, never paper towels.

Glaze 1: 200 g powdered sugar + 40 ml milk, dip while warm.
Glaze 2: melted dark chocolate + 1 tsp butter, dip when cool.

Tips: hold oil at 175 C or donuts soak fat; stop proofing at 45 min or they collapse; brush warm donuts with melted butter to stay soft.
"""


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
