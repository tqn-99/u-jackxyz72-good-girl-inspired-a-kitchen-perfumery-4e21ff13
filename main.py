#!/usr/bin/env python3
"""Good Girl inspired-by kitchen perfumery — resubmit candidate V1 (gourmand balance).

Writes the fixed 864-char recipe to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Grams lock: base 1.5g + middle 0.8g + heart 0.7g
= 3.0g scent; + 17.0g alcohol = 20.0g batch at 15%.
"""
import os
import sys

ENTRY = """Good Girl, inspired-by only — a 20.0g kitchen perfume at 15% scent, weighed on a 0.1g kitchen scale with cosmetic-grade fragrance oils.
Sweet base 1.5g (50% of scent): vanilla 0.6g, tonka bean 0.5g, almond 0.4g.
Coffee-cacao middle 0.8g (27%): coffee 0.5g, cacao 0.3g.
Bright floral heart 0.7g (23%): tuberose 0.4g, jasmine sambac 0.3g.
Scent 3.0g + perfumer's alcohol 17.0g = 20.0g.
Mix in a clean 30ml glass bottle: base first, then coffee and cacao, florals last; add alcohol, cap, shake 30 seconds until clear, label with the date.
Cure 21 days at 15-20C in the dark; shake gently daily in week 1, then twice a week. Test on a paper strip on day 14; wear only after day 21.
Safety: gloves, ventilation, no flames. Patch-test one drop inside the elbow for 24 hours; stop if it itches or reddens. Never use neat, on broken skin, or near eyes; keep from children."""

GRAMS = {"almond": 0.4, "coffee": 0.5, "tuberose": 0.4,
         "jasmine sambac": 0.3, "tonka bean": 0.5, "cacao": 0.3,
         "vanilla": 0.6}


def validate(text):
    if not 1 <= len(text) <= 1000:
        return f"entry is {len(text)} chars, outside 1-1000 gate"
    for note, grams in GRAMS.items():
        if f"{note} {grams:.1f}g" not in text:
            return f"missing grams for note: {note}"
    if round(sum(GRAMS.values()), 1) != 3.0:
        return "scent grams do not total 3.0g"
    for required in ("20.0g", "15%", "21 days", "Patch-test", "24 hours"):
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
