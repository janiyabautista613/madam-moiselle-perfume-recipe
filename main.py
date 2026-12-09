#!/usr/bin/env python3
"""Madam Moiselle perfume — DIY 'inspired by' recipe.

Writes one short recipe (<=280 chars) to MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only.
"""

import os

RECIPE = (
    "Madam Moiselle-style: 30ml alcohol. "
    "Top: orange, mandarin, bergamot 2; orange blossom 1. "
    "Heart: Turkish rose, jasmine 2; ylang ylang, mimosa 1. "
    "Base 1: patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Macerate 4wk, shake daily, chill, filter, rest 2d. "
    "Patch-test; no sun"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
