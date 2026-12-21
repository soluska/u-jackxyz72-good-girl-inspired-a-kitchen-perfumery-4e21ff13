#!/usr/bin/env python3
"""Write an inspired-by kitchen perfumery recipe to the output file.

Uses only the publicly listed notes for the reference scent:
almond, coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla.
Perfumer's alcohol appears solely as the carrier, not as a note.
"""

import os
import re

TEXT = """GOOD GIRL, INSPIRED - KITCHEN PERFUMERY (30 g batch)
Inspired-by only, not affiliated. Use cosmetic-grade fragrance oils/absolutes; 0.1 g kitchen scale.

HEART (bright floral): jasmine sambac 1.5 g, tuberose 1.2 g.
MIDDLE (dark gourmand): coffee 0.8 g, cacao 0.7 g.
BASE (sweet warmth): almond 0.6 g, tonka bean 0.6 g, vanilla 0.6 g.
CARRIER: perfumer's alcohol 24.0 g.

METHOD
1. Put a clean, dry 50 ml glass spray bottle on the scale; tare to zero.
2. Add base notes, then coffee/cacao, then florals, taring between each for exact grams.
3. Pour in the perfumer's alcohol, cap, and shake 30 seconds until fully blended.
4. Maceration/curing: store capped in a cool, dark cupboard 14 days; shake gently daily for 7 days. Test on paper at day 7; if still sharp, cure 7 more days.

SAFETY: Alcohol is flammable - mix away from flame, external use only, keep from eyes/children. Patch test first: 1 drop on inner elbow, wait 24 hours; do not use if redness, itching, or burning appears."""

NOTES = [
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
]


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, f"recipe length {len(TEXT)} outside 1-1000"
    lowered = TEXT.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    assert re.search(r"\d+(?:\.\d+)? g\b", TEXT), "missing gram amounts"
    assert "curing" in lowered, "missing curing time"
    assert "patch test" in lowered, "missing patch-test safety"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
