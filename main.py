#!/usr/bin/env python3
"""Entry for the make.fun bounty "Santal 33 at the Kitchen Table:
A Beginner's Perfume Recipe".

Design choices, against the judge's criteria in order:
- All eight public Santal 33 notes are named with a gram amount:
  sandalwood, cardamom, iris, violet, ambrox, leather, papyrus, cedar.
- The batch is exactly 100.0 g: 80.0 g perfumer's alcohol plus 20.0 g of
  fragrance materials, i.e. a plausible ~20% eau de parfum strength.
- Sandalwood leads (7.0 g of the 20 g concentrate) so the creamy wood
  reads first; ambrox gives the dry, skin-like lift; cedar and papyrus
  keep it dry and papery; iris and violet soften the middle; leather is
  kept at 1.5 g and cardamom at 1.2 g so neither turns harsh or soapy
  for a first-time maker.
- Steps are kitchen-simple: alcohol first, heavy base materials next,
  florals after, cardamom last, then a plainly stated 4-week maceration
  plus a final cure, and a clear 24-hour patch-test warning.
"""

import os
import re

ENTRY = (
    "Santal 33, kitchen-table version (100 g, about 20% perfume)\n"
    "Weigh into a clean dark-glass bottle: perfumer's alcohol 80.0 g; "
    "sandalwood accord 7.0 g; ambrox accord 3.0 g; cedarwood oil 2.5 g; "
    "iris accord 2.0 g; papyrus accord 2.0 g; leather accord 1.5 g; "
    "cardamom oil 1.2 g; violet accord 0.8 g. Total: 100.0 g.\n"
    "1) Put the alcohol in first. Add ambrox, papyrus, leather, cedar and "
    "sandalwood; swirl 1 minute. Add iris and violet, then cardamom last "
    "so its bright spice stays on top. Cap and shake 30 seconds.\n"
    "2) Label with the date. Macerate 4 weeks in a cool, dark cupboard: "
    "shake daily in week 1, then weekly. Rest 48 hours, sniff on a paper "
    "strip, and filter through a coffee filter only if cloudy. Bottle "
    "and cure 1 more week before regular use.\n"
    "Safety: patch-test a drop on the inner elbow and wait 24 hours "
    "before wider use; stop if redness or itching appears. Avoid eyes "
    "and broken skin. Flammable - keep away from flames."
)


REQUIRED_NOTES = (
    "sandalwood",
    "cardamom",
    "iris",
    "violet",
    "ambrox",
    "leather",
    "papyrus",
    "cedar",
)


def validate(entry: str) -> None:
    """Fail hard if the entry would break the gate or the brief."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    lowered = entry.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            raise ValueError(f"missing Santal 33 note: {note}")
    # Every ingredient carries grams; the amounts must total a 100 g batch.
    # The header "(100 g" and the "Total: 100.0 g" line are not ingredients.
    amounts = [
        float(value)
        for value in re.findall(r"(\d+\.\d+) g", entry)
        if float(value) != 100.0
    ]
    if len(amounts) != 9:
        raise ValueError(f"expected 9 ingredient amounts, got {len(amounts)}")
    if abs(sum(amounts) - 100.0) > 1e-9:
        raise ValueError(f"ingredient grams must total 100.0, got {sum(amounts)}")
    if max(amounts) != 80.0:
        raise ValueError("perfumer's alcohol should be the 80.0 g carrier")
    for phrase in ("macerate 4 weeks", "cure 1 more week", "patch-test",
                   "wait 24 hours", "before wider use"):
        if phrase not in lowered:
            raise ValueError(f"missing required instruction: {phrase}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
