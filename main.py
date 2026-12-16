"""Write a Mahogany Teakwood-inspired kitchen candle recipe.

The recipe is a fixed, deterministic text under 1000 characters: soy wax
and a fragrance load weighed in grams, built only from the public notes
(rich mahogany, black teakwood, dark oak, frosted lavender), with short
melting, mixing and pouring steps, a curing time and a burn-safety note.
It is an original inspired-by blend, not any proprietary formula. The
amounts add up to one pourable 200 g candle: 184 g wax plus a 16 g
fragrance load, so a first-timer can weigh every part on a kitchen scale.
"""

import os

ENTRY = """Mahogany Kitchen Candle (original inspired-by blend, 200 g jar)
Weigh: 184 g soy wax flakes; 16 g fragrance oil (8% load) made of mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g; one CD-12 cotton wick (about 1 g) for a 70 mm jar.
Stick the wick centred in a clean, warmed 200 ml jar. Melt the wax in a double boiler to 75 C, never over direct heat. Take it off the heat, cool to 60 C, add the fragrance and stir slowly for 2 minutes so the lavender stays bright over the deep woods. Pour at about 55 C, keep the wick straight with a peg, and leave undisturbed to set. Cure capped, cool and dark, for 10-14 days; the mahogany and oak deepen as it rests.
Safety: trim the wick to 5 mm before every burn, burn 2-3 hours first time for a full melt pool, never leave it unattended or near curtains, children or pets, and stop use when 1 cm of wax remains.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
