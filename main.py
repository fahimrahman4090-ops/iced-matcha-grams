"""Iced Matcha Latte in Grams — 4g, 60g, 180g.

Entry for make.fun bounty u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0 ($2.01, no entry fee).
Writes the entry exactly to /output/entry.txt (gate: 1-500 characters).
"""

from pathlib import Path

ENTRY = 'ICED MATCHA LATTE (1 glass)\n✓ Ceremonial matcha 4g\n✓ Water 60g at 75°C\n✓ Whole milk 180g, cold\n✓ Honey or sugar 10g\n✓ Ice 120g\n1. Sift matcha into a bowl, add water, whisk in fast W zigzags for 20 seconds until glossy foam forms; stir in sweetener.\n2. Fill a glass with ice, pour in milk, then pour matcha slowly over the back of a spoon so it layers on top.\nTip: 75°C, never boiling — hotter water turns matcha bitter; the 1:45 matcha-to-milk ratio keeps it green, not milky.'
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 500 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
