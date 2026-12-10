import os

# Baccarat Rouge 540 home recipe: 10 ml EDP at 20%, base -> heart -> top.
ENTRY = (
    "Baccarat Rouge 540 at home — 10 ml EDP at 20%. "
    "Buy saffron threads, jasmine absolute and ambergris tincture from a perfumery supplier; "
    "the rest from any essential-oil shop. "
    "Top: saffron 2 drops, jasmine absolute 6 drops (0.3 ml). "
    "Heart: amberwood 6 drops (0.3 ml), ambergris tincture 10% 4 drops (0.2 ml). "
    "Base: fir balsam 4 drops (0.2 ml), cedarwood 4 drops (0.2 ml), "
    "sugar cane absolute 3 drops, ambroxan 10% 8 drops (0.4 ml), "
    "oakmoss absolute 10% 3 drops. "
    "40 drops ≈ 2 ml concentrate: mix base, then heart, then top; "
    "add 8 ml perfumer's alcohol. Macerate 28 days cool and dark, shake daily. "
    "Wear: 1–2 sprays on warm skin, never rub; "
    "settled when the alcohol edge fades and the amber turns sweet and round. "
    "Safety: patch-test 24 h; alcohol is flammable — no flame, mix with the window open; "
    "oakmoss at 10% only, keep off broken skin; store cool, dark, away from children."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
