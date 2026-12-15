"""Kitchen Perfumery: an inspired-by La Vie Est Belle DIY perfume recipe.

Writes one short beginner recipe to /output/entry.txt (1-800 chars, UTF-8).
The blend is built only from La Vie Est Belle's public notes and uses
perfume oils a beginner can buy and weigh on a kitchen scale.
"""

import os

# Fragrance oils, grouped by note. Amounts in grams; every amount is a
# multiple of 0.1 g so a 0.1 g kitchen scale can weigh it.
TOP = [("blackcurrant", 0.6), ("pear", 0.6)]
HEART = [("iris", 0.5), ("jasmine", 0.8), ("orange blossom", 0.7)]
BASE = [("praline", 0.8), ("vanilla", 0.7), ("patchouli", 0.5), ("tonka bean", 0.8)]

ALCOHOL_G = 24.0  # perfumer's alcohol, the carrier for the 30 g bottle


def _group(name, oils):
    parts = ", ".join(f"{n} {g:.1f} g" for n, g in oils)
    return f"{name}: {parts}."


def build_recipe():
    oils_total = sum(g for _, g in TOP + HEART + BASE)
    total = oils_total + ALCOHOL_G
    lines = [
        "Sunshine in a Bottle - an inspired-by La Vie Est Belle kitchen perfume.",
        "",
        _group("Top", TOP),
        _group("Heart", HEART),
        _group("Base", BASE),
        f"Perfumer's alcohol {ALCOHOL_G:.1f} g. Total {total:.1f} g.",
        "",
        "1. Weigh the oils into a clean glass bottle, base first, then heart, then top.",
        "2. Pour in the alcohol, cap it and shake gently for 30 seconds.",
        "3. Rest in a cool, dark cupboard for 2 weeks, shaking once a day.",
        "4. Strain through a coffee filter into a spray bottle, label it with the date, and enjoy.",
        "",
        "Patch test: dab one drop on your inner wrist, wait 24 hours, and stop using it if your skin turns red or itchy.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, must be 1-800"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
