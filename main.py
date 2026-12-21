#!/usr/bin/env python3
"""Good Girl inspired-by kitchen perfumery recipe (20.0g, 15% scent).

Deterministic: writes one fixed recipe text to entry.txt in the output
directory (env MAKEFUN_OUTPUT_DIR, default /output). Standard library only.
Grams lock together: base 1.3g + middle 0.7g + heart 1.0g = 3.0g scent,
plus 17.0g perfumer's alcohol = 20.0g batch at 15% concentration.
"""
import os
import sys

ENTRY = """Good Girl, inspired — a simple 20.0g kitchen perfume (15% scent, inspired-by only, not the original).
Use cosmetic-grade fragrance oils, weighed on a kitchen scale:
Sweet base 1.3g: almond 0.5g, tonka bean 0.4g, vanilla 0.4g.
Middle 0.7g: coffee 0.4g, cacao 0.3g.
Bright floral heart 1.0g: tuberose 0.5g, jasmine sambac 0.5g.
Scent total 3.0g + perfumer's alcohol 17.0g = 20.0g batch (15%).
Mix: 1) In a clean glass bottle, add base, then coffee and cacao, then the florals last so they stay bright. 2) Pour in the alcohol, cap, shake 30 seconds until clear. 3) Label with the date.
Macerate/cure: rest 14 days in a cool, dark cupboard; shake gently once a day for the first week, then every other day. Smell on a paper strip at day 7; wear only after day 14.
Safety: gloves on, ventilated room, away from flames. Patch-test one drop inside the elbow and wait 24 hours; skip if it itches or reddens. Never use the oils neat, on broken skin, or near eyes; keep from children."""

NOTES = ["almond", "coffee", "tuberose", "jasmine sambac",
         "tonka bean", "cacao", "vanilla"]
# Per-note grams in NOTES order; group subtotals in the text are
# base 1.3g (almond+tonka+vanilla), middle 0.7g (coffee+cacao),
# heart 1.0g (tuberose+jasmine sambac).
GRAMS = {"almond": 0.5, "coffee": 0.4, "tuberose": 0.5,
         "jasmine sambac": 0.5, "tonka bean": 0.4, "cacao": 0.3,
         "vanilla": 0.4}
ALCOHOL_G = 17.0
BATCH_G = 20.0


def validate(text):
    if not text.strip():
        return "entry must not be blank"
    if len(text) > 1000:
        return f"entry is {len(text)} chars, over the 1000 cap"
    for note in NOTES:
        if note not in text:
            return f"missing public note: {note}"
        if f"{note} {GRAMS[note]:.1f}g" not in text:
            return f"missing grams for note: {note}"
    scent = round(sum(GRAMS.values()), 1)
    if scent != 3.0 or round(scent + ALCOHOL_G, 1) != BATCH_G:
        return "grams do not add up to the 20.0g batch"
    if round(scent / BATCH_G * 100) != 15:
        return "concentration is not 15%"
    for required in ("14 days", "Patch-test", "24 hours"):
        if required not in text:
            return f"missing required detail: {required}"
    return None


def main():
    error = validate(ENTRY)
    if error:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
