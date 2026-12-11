# Stdlib-only entry: writes entry.txt (956 chars, within the 1-1000 limit) and prints it.
import os

ENTRY = """Baccarat Rouge 540 Home Recipe (20 ml, inspired-by, not original)

Concentrate 3.00 g (~15%); 1 drop=~0.05 g; dilutions 10% in perfumer's alcohol.
Top: Safraleine (saffron) 10% 0.20 g/4 drops; jasmine 10% 0.30 g/6.
Heart: Iso E Super (amberwood) 0.70 g/14; ambroxan 10% (ambergris) 0.80 g/16; Hedione 0.40 g/8.
Base: fir balsam 10% 0.15 g/3; cedarwood 0.15 g/3; ethyl maltol 10% (sugar cane) 0.20 g/4; oakmoss 10% 0.10 g/2.
Sum: 0.50+1.90+0.60=3.00 g.

Method: 1) Blend base+heart in amber bottle, swirl. 2) Add ethyl maltol, swirl till clear. 3) Add jasmine, then Safraleine. 4) Top to 20 ml with 95% alcohol (~17 ml), shake 30s. 5) Macerate sealed, cool/dark, 6 weeks, invert weekly, don't open. 6) Chill 24h, coffee-filter, rest 48h, bottle+label.
Wear 1-2 sprays: saffron-jasmine over sweet amber woods, 8-12h. Store cool/dark/upright, use in 12 months.
Safety: patch-test 24h; flammable, ventilate, no neat oils on skin, keep from eyes/children/pets.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
