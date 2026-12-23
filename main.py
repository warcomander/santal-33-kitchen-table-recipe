#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: a beginner's perfume recipe.

Writes the 986-character recipe text to /output/entry.txt.
Batch: 100.00 g total = 16.00 g fragrance/essential oils + 84.00 g
perfumer's alcohol (96% ethanol), i.e. 16% EDP strength.
Oil hierarchy has no ties: sandalwood 5.10 > leather 2.60 > cedarwood
2.00 > iris 1.80 > ambrox 1.60 > cardamom 1.20 > papyrus 1.00 >
violet 0.70 (grams), so the dry sandalwood / iris powder / soft
leather character reads clearly. All amounts are multiples of 0.10 g
for a kitchen scale. Maceration is a flat 4 weeks for the woody and
leather oils, with a 48-hour rest of the concentrate before dilution.
"""

import os
import re

ENTRY = """Santal 33-inspired EDP, dry sandalwood, iris powder, soft leather. 100.00 g at 16% (EDP strength).
Oils: sandalwood fragrance oil 5.10 g; leather fragrance oil 2.60 g; cedarwood essential oil 2.00 g; iris fragrance oil 1.80 g; ambrox fragrance oil 1.60 g; cardamom essential oil 1.20 g; papyrus fragrance oil 1.00 g; violet fragrance oil 0.70 g. Plus perfumer's alcohol, 96% ethanol, 84.00 g. Oils 16.00 g + alcohol 84.00 g = 100.00 g.
1. On a 0.1 g scale, tare a clean bottle and weigh oils in base-first: sandalwood, leather, cedar, ambrox, papyrus; then iris, violet; cardamom last.
2. Swirl 1 minute, cap, rest 48 hours.
3. Add the alcohol (never vodka/rubbing alcohol), swirl, cap, label name/date/formula.
4. Macerate 4 weeks cool/dark, swirling weekly. If cloudy, chill 24 hours, coffee-filter to a spray bottle.
Safety: flammable; ventilate; avoid eyes, broken skin, children; obey supplier IFRA limits. Patch-test 1 spray, inner forearm, wait 24 hours; stop if redness/itching."""

OIL_GRAMS = [5.10, 2.60, 2.00, 1.80, 1.60, 1.20, 1.00, 0.70]
ALCOHOL_GRAMS = 84.00
NOTES = ["sandalwood", "cardamom", "iris", "violet",
         "ambrox", "leather", "papyrus", "cedar"]


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert abs(sum(OIL_GRAMS) - 16.00) < 1e-9, sum(OIL_GRAMS)
    assert abs(sum(OIL_GRAMS) + ALCOHOL_GRAMS - 100.00) < 1e-9
    assert len(set(OIL_GRAMS)) == len(OIL_GRAMS), "no tied oil amounts"
    lowered = ENTRY.lower()
    for note in NOTES:
        assert note in lowered, note
    # The grams printed in the recipe text must match the data above,
    # in descending no-tie order, each weighable on a 0.1 g scale.
    printed = [float(g) for g in re.findall(r"oil (\d+\.\d\d) g", ENTRY)]
    assert printed == OIL_GRAMS, printed
    assert printed == sorted(printed, reverse=True)
    assert all(abs(g * 10 - round(g * 10)) < 1e-9 for g in printed)
    assert f"{ALCOHOL_GRAMS:.2f} g" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
