#!/usr/bin/env python3
"""Libre-inspired kitchen perfume, an original blend from public notes.

One small 30.0 g spray bottle at 20% fragrance oils: 6.0 g of oils in
24.0 g of perfumer's alcohol. Lavender is split between top and heart
(1.5 g in all) so it stays the signature from first spray to dry-down,
brightened by mandarin and petitgrain, softened by orange blossom and
jasmine, and anchored by musk and vanilla. Every amount is at least
0.2 g, so a common 0.1 g kitchen scale can measure it.
"""

import os

# (note, grams) by layer, in the order a beginner weighs them out:
# base first, then heart, volatile top notes last.
BASE = [("musk", 0.8), ("vanilla", 0.6), ("cedar", 0.4),
        ("ambergris", 0.2)]
HEART = [("lavender", 0.8), ("orange blossom", 0.9), ("jasmine", 0.6)]
TOP = [("lavender", 0.7), ("mandarin", 0.5), ("blackcurrant", 0.2),
       ("petitgrain", 0.3)]
ALCOHOL_G = 24.0


def _layer(name, notes):
    parts = ", ".join(f"{note} {grams:.1f} g" for note, grams in notes)
    return f"{name}: {parts}."


def build_entry():
    oils = sum(grams for _, grams in BASE + HEART + TOP)
    total = oils + ALCOHOL_G
    lines = [
        f"Libre-inspired perfume, one {total:.1f} g bottle (20% oils) — an original",
        "blend from the public notes, not the real formula.",
        "You need a 0.1 g scale, a 30 ml spray bottle and fragrance oils",
        "for each note (synthetic ambergris). Weigh oils into the bottle,",
        "taring between each, base first, top notes last:",
        _layer("Base", BASE),
        _layer("Heart", HEART),
        _layer("Top", TOP),
        f"That is {oils:.1f} g of oils. Add {ALCOHOL_G:.1f} g perfumer's alcohol (95% ethanol),",
        "cap, shake 30 seconds until clear. Macerate 14 days somewhere dark",
        "and cool, shaking daily the first week. Label it.",
        "Patch test: dab one drop inside your elbow, wait 24 hours, and do",
        "not wear it if skin itches, burns or reddens.",
    ]
    return "\n".join(lines)


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 800, len(entry)
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris"):
        assert note in entry, note
    oils = sum(grams for _, grams in BASE + HEART + TOP)
    assert abs(oils - 6.0) < 1e-9, oils
    assert all(grams >= 0.2 for _, grams in BASE + HEART + TOP)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
