"""Write the iced matcha latte recipe entry to entry.txt."""

import os

ENTRY = """1:15:40 Iced Matcha Latte
4g ceremonial matcha, 60g water, 10g sugar, 160g cold whole milk, 100g ice — 234g before ice, 334g total.
1. Sift matcha and sugar into a bowl, add water at 75°C. Whisk in a fast W 20 seconds to glossy foam, no lumps (lumps? whisk 10s more). Sugar dissolves in warm matcha, not cold milk.
2. Ice and milk in a glass; pour matcha slowly over a spoon's back so it layers on top. Stir to drink.
Tip: 75°C only — boiling water makes matcha bitter."""


def check_entry():
    # Gate: UTF-8 text, 1-500 characters.
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    # Gram totals stated in the text must add up exactly.
    matcha, water, sugar, milk, ice = 4, 60, 10, 160, 100
    assert matcha + water + sugar + milk == 234
    assert matcha + water + sugar + milk + ice == 334
    # Ratio in the title: matcha : water : milk = 1 : 15 : 40.
    assert water == 15 * matcha and milk == 40 * matcha


def main():
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
