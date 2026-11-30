#!/usr/bin/env python3
"""Write the make.fun donut recipe entry to /output/entry.txt.

The recipe text lives in :data:`RECIPE` and is produced by :func:`build_recipe`.
Running this module creates ``/output`` if missing and writes the text there as
UTF-8, byte-for-byte as defined below.
"""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

RECIPE = """Glazed Protein Donuts (1 kg high-protein flour)

Mix: 1000 g high-protein flour, 10 g instant yeast, 80 g sugar, 8 g salt, 480 ml warm milk (38 C), 2 eggs, 60 g melted butter. Knead 10 min until smooth and elastic; strong flour needs full gluten work. Proof covered 1 hour until doubled. Roll 2 cm thick, cut 12 donuts, proof 35 min until puffy. Fry at 175 C, 90 sec per side; drain on a wire rack, never paper towels.

Glaze 1: 200 g powdered sugar + 40 ml milk, dip while warm.
Glaze 2: melted dark chocolate + 1 tsp butter, dip when cool.

Tips: hold oil at 175 C or donuts soak fat; stop proofing at 45 min or they collapse; brush warm donuts with melted butter to stay soft.
"""


def build_recipe() -> str:
    """Return the recipe text exactly as it should be written to disk."""
    return RECIPE


def main() -> None:
    """Write the recipe to /output/entry.txt, creating the directory if needed."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(build_recipe(), encoding="utf-8")


if __name__ == "__main__":
    main()
