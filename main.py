"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe as deterministic UTF-8 text to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only.
"""

import os

RECIPE = """GOLDEN CRUST FRIED RICE (serves 2)

SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1 tsp white miso, 1 tsp honey, 1 tsp Shaoxing, 1/2 tsp sesame oil. Whisk.
RICE & FILLINGS: 3 cups day-old rice, 2 eggs, 150g chicken thigh, 1/2 cup peas, 1/2 cup corn, 3 spring onions, 3 garlic cloves, 1 tbsp ginger, 1 tbsp butter.

1. Wok on high 1 min until smoking. Add 1 tbsp oil, fry chicken 2 min until golden; remove.
2. Butter in, fry garlic, ginger, white onion parts 30 sec.
3. Add rice, press flat, leave 2 min for a golden crust. Toss, sauce round the edges, fry 2 min.
4. Push rice aside, scramble eggs 30 sec, fold in peas, corn, chicken; fry 1 min.
5. Off heat, stir in green tops. Serve.

VARIATIONS: prawns or smoked tofu for chicken; 1 tbsp gochujang for miso-honey for heat.
TIPS: (1) Cold day-old rice keeps grains separate. (2) Smoking wok + untouched rice = smoky wok hei. (3) Sauce round the edges, never on top, so grains stay dry.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
