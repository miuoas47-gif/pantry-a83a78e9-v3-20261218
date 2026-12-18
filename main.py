#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt."""

import os

CARD = """Miso-Butter Beans on Toast — serves 1, 10 min, one pan

Need: 400g tin cannellini beans, drained (keep 3 tbsp liquid);
1 thick bread slice; 1 egg; 15g butter + 1 tsp oil; 1 tbsp white
miso; 1 grated garlic clove; 1/2 tsp chilli flakes; 1 tsp lemon/
vinegar; pepper; pinch sugar. Ratio: 1 tbsp miso : 15g butter :
1 tsp acid.

1. Toast bread golden. Medium pan: butter + oil, garlic +
   chilli 30 sec, fragrant not brown.
2. Beans + liquid in, spread flat; leave 90 sec for crisp golden
   edges. Simmer 2 min, mashing 1/3 into a creamy sauce.
3. Off heat: miso loosened with 1 tbsp hot water, acid, sugar,
   pepper. Salty, bright, rich — no extra salt.
4. Beans aside, egg in, lid 2-3 min: white set, yolk runny.
   Beans on toast, egg on top; break yolk as sauce.

Pro tip: acid last, off heat. Cooked lemon/vinegar goes flat;
added late it cuts the butter and wakes the miso.
Swaps: chickpeas/butter beans; no miso = 1 tsp soy + 1/2 tsp sugar.
"""

def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CARD)

if __name__ == "__main__":
    main()
