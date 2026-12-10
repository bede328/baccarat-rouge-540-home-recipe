"""Write the DIY Baccarat Rouge 540 home recipe to /output/entry.txt.

Deterministic: the same text is written on every run.
"""
import os

ENTRY = "DIY Baccarat Rouge 540, inspired-by home recipe. Get aromatics from Perfumer's Apprentice, Creating Perfume or Eden Botanicals; perfumer's alcohol from a pharmacy or the same suppliers.\n\nConcentrate, 10.0 mL (100%). Mix base first: fir balsam absolute 0.9 mL (9%), cedarwood Virginia 0.6 mL (6%), oakmoss absolute 10% 0.6 mL (6%), ambroxan 10% 1.5 mL (15%), ethyl maltol 10% 0.9 mL (9%) — sugar-cane sweetness. Then heart: amberwood accord 1.2 mL (12%), ambergris tincture 3% 0.9 mL (9%). Then top: saffron absolute 0.3 mL (3%), jasmine absolute 0.6 mL (6%). Last, carrier: fractionated coconut oil 2.5 mL (25%).\n\nMacerate the concentrate 14 days in a dark bottle, shaking daily in week 1. Dilute: 2 mL concentrate + 8 mL perfumer's alcohol = 10 mL EDP at 20%. Rest 7 more days — 21 total.\n\nWear: 2 sprays on pulse points. Store in dark glass, cool and dark. Settled when the scent stops changing: a paper strip smells the same on day 1 and day 3."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Self-check: read back what was written and verify it is intact.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content differs from ENTRY"
    assert 1 <= len(written) <= 1000, f"entry length {len(written)} out of range"
    print(f"entry.txt written: {len(written)} characters")

if __name__ == "__main__":
    main()
