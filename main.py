"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt:
exact sauce amounts, protein, vegetables, egg and aromatics,
step-by-step cooking with times and heat, two variation ideas,
and three tips for grains that stay separate, smoky and never soggy.
The upgrade: XO sauce folded into nutty brown butter.
"""

from pathlib import Path

ENTRY = """XO Brown-Butter Fried Rice

Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1/2 tsp sugar, pinch white pepper. Protein: 100 g lap cheong, sliced. Vegetables: 80 g peas, 2 spring onions. Egg: 2, beaten. Aromatics: 3 garlic cloves, minced, 1 tsp ginger.
The upgrade: 20 g butter browned nutty, stirred with 1 tbsp XO sauce - smoky, spicy butter on every grain.

1. Heat the wok on high 2 min until smoking; add 1 tbsp oil.
2. Fry lap cheong 1 min until crisp-edged; remove.
3. Scramble eggs 30 sec medium-high; remove while soft.
4. Fry garlic, ginger 20 sec; add 400 g cold day-old rice; toss 2 min on high.
5. Sauce round the wok edge; toss 1 min. Fold in XO butter, peas, lap cheong, egg, onions; toss 1 min.

Variations: 120 g prawns instead of lap cheong; or vegetarian - 100 g shiitake, 1 tbsp miso in the sauce.
Tips: use chilled day-old rice - dry grains fry, wet grains steam. Keep the wok ripping hot, never crowd it. Rest rice 30 sec between tosses so it chars, not steams."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
