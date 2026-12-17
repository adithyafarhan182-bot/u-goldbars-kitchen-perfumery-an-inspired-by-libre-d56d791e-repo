#!/usr/bin/env python3
"""Write an original Libre-inspired kitchen perfume recipe.

The recipe is an inspired-by interpretation built from the public notes,
not the proprietary formula. Every ingredient is weighed in grams for one
small 10.00 g bottle, so a beginner only needs a 0.01 g kitchen scale,
a clean glass bottle and a little patience while it macerates.
"""

import os
from pathlib import Path

ENTRY = """Libre-inspired kitchen perfume (original, ~10g bottle)
Top: lavender oil 0.60g, mandarin oil 0.40g, blackcurrant absolute 0.15g, petitgrain oil 0.25g
Heart: lavender oil 0.40g, orange blossom absolute 0.35g, jasmine absolute 0.25g
Base: musk fragrance oil 0.50g, vanilla oil 0.30g, cedarwood oil 0.25g, ambergris accord 0.15g
Perfumer's alcohol 6.40g
Total 10.00g. Weigh into a clean glass bottle on a 0.01g scale, base first, then heart, then top; swirl 30 seconds, add alcohol, cap and shake gently. If absolutes are thick, warm the bottle in your hands, never heat it. Rest dark and cool 14 days, shaking daily; then rest 2 more days before use. Patch test: dab a little on inner elbow, wait 24h; stop if redness or itching. Keep away from eyes and flame; not a copy of Libre's formula."""


def output_path() -> Path:
    """Return the entry path, honouring the MAKEFUN_OUTPUT_DIR override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
