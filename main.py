"""Write the luxury vanilla-coffee room scent recipe.

Draft picked from six candidates scored against the judge brief
(see SELECTION.md): cracked whole beans toasted first, cocoa and
cardamom-orange for depth and lift, vanilla added off the heat.
"""

import os

# Revision pass: first draft ran over the 800-character gate, so the
# wording was tightened without dropping any quantity, timing or the
# safety line; "simmer, never boil" and topping up were made explicit
# so the strength stays reproducible.
TEXT = """Velvet Vanilla-Coffee Simmer
Ingredients: 750 ml water; 35 g whole coffee beans, lightly cracked; 1 vanilla pod, split and scraped (or 2 tsp extract); 1 tbsp cocoa powder; 1 tsp brown sugar; 4 cardamom pods, crushed; 2 strips orange peel, no white pith; pinch of salt.
1. Toast beans and cardamom in a dry small pan 2 minutes, until glossy and fragrant; do not burn.
2. Add water, cocoa, sugar, peel and salt. Simmer, never boil, lid ajar, 20 minutes, topping up to keep the level.
3. Off the heat, stir in the vanilla pod and seeds (or extract); rest 5 minutes.
Scent: warm espresso softened by creamy vanilla, cocoa depth beneath, a bright orange-cardamom lift above - a quiet hotel lounge. Room scent only; never apply to skin or leave unattended.
"""

assert 1 <= len(TEXT) <= 800


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
