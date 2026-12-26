import os

ENTRY = """Bake Till Done, which sells: Turns one photographed handwritten recipe card into a typed, scaled recipe with a shopping list.
The job: Transcribe this example exactly: “2 c flour, 1 t soda, bake till done.” Then scale it from 4 to 8 servings and give the shopping quantities. Done well: original words kept, every quantity doubled,…
The work: Original, exactly: “2 c flour, 1 t soda, bake till done.” / Scaled from 4 to 8 servings (every quantity…
The Shift Lead, 74 out of 100: The shopping quantities are one run-on line. Give each item its own line, as a list you can take to the shop.
The work again: Original, exactly: “2 c flour, 1 t soda, bake till done.” / Scaled from 4 to 8 servings (every quantity doubled): / Shopping list: / - 4 c flour / - 2 t soda / Method: bake till done. / Note: No baking time or…
The Shift Lead, 90 out of 100, good work: Each item now has its own line, the words are kept, and the doubling is right. You start on the next shift.
"""

if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
