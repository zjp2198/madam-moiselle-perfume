#!/usr/bin/env python3
"""Madam Moiselle perfume (make.fun bounty u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374).

Writes one short DIY recipe (an original 'inspired by' recreation from the
public scent notes; the commercial formula is proprietary) to /output/entry.txt.
The gate requires 1-280 UTF-8 characters; this recipe is 278 characters.
"""

import os

RECIPE = (
    "Madam Moiselle: 30ml alcohol. "
    "Top: bergamot 8,orange 6,mandarin 5,orange blossom 4. "
    "Heart: Turkish rose 4,jasmine 4,ylang-ylang 3,mimosa 2. "
    "Base: patchouli 3,vetiver 2,tonka 2,opoponax 1,vanilla 2,white musk 3. "
    "Rest 4wk, shake daily, filter. "
    "Patch-test; citrus: avoid sun, eyes."
)


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
