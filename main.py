"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry for
u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.

Writes one original inspired-by DIY recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). The recipe recreates the Baccarat
Rouge 540 scent at home from its public notes only — it is not
the commercial formula.
"""
import os

RECIPE = """BACCARAT ROUGE 540 AT HOME — DIY EAU DE PARFUM (30 mL, ~12%)

An original inspired-by blend built from Baccarat Rouge 540's public notes: saffron and jasmine on top, amberwood and ambergris in the heart, and fir balsam, cedar, sugar cane, ambroxan and oakmoss at the base. Not the commercial formula.

MATERIALS (perfumer's alcohol 190 proof; absolutes and aroma chemicals from a perfumery supplier such as Perfumer's Apprentice, Creating Perfume or Pell Wall; 20 drops is about 1 mL)
- Saffron absolute, 10% in ethanol — 8 drops (0.4 mL)
- Jasmine absolute, 10% in ethanol — 12 drops (0.6 mL)
- Amberwood accord, 10% in ethanol — 14 drops (0.7 mL)
- Ambroxan, 10% in ethanol — 12 drops (0.6 mL)
- Fir balsam absolute — 6 drops (0.3 mL)
- Cedarwood oil, Virginia — 10 drops (0.5 mL)
- Ethyl maltol, 10% in ethanol (sugar-cane sweetness) — 8 drops (0.4 mL)
- Oakmoss absolute, 10% in ethanol (IFRA-compliant, low atranol) — 4 drops (0.2 mL)
- Perfumer's alcohol — 26.3 mL
The eight fragrance materials total 74 drops (3.7 mL); with the alcohol that makes 30 mL at about 12% fragrance load.

METHOD
1. Add the base notes to a clean 30 mL amber glass bottle first: oakmoss, fir balsam, cedarwood, ethyl maltol, ambroxan. Then the heart: amberwood. Then the top: saffron and jasmine. Swirl gently after each group.
2. Pour in the alcohol, cap, and shake for 30 seconds.
3. Macerate 4-6 weeks in a cool, dark place; shake once a day during the first week. This long rest lets the saffron-amber accord round out. Label the bottle with the blend name and the date you mixed it.
4. Chill overnight, filter through a coffee filter if cloudy, then rest 48 hours before wearing. Final strength is about 12% — eau de parfum.

TO WEAR AND STORE
1-2 sprays on pulse points is enough: the amberwood-ambergris heart is very long-lasting, so start light. Store upright in a cool, dark place; kept that way it stays good for a year or more.

SAFETY
Patch-test on your inner arm and wait 24 hours before wearing. Alcohol is flammable: mix away from flames, keep the room ventilated, and never spray near eyes or broken skin. Oakmoss can sensitise skin, so use only the low-atranol IFRA-compliant absolute and do not exceed the amount given. Keep out of reach of children and pets."""

# Drops of each fragrance material, as listed in the recipe: they must add
# up to the 74 drops (3.7 mL) the recipe claims, so the 12% dilution is exact.
DROPS = {
    "saffron": 8,
    "jasmine": 12,
    "amberwood": 14,
    "ambroxan": 12,
    "fir balsam": 6,
    "cedarwood": 10,
    "ethyl maltol": 8,
    "oakmoss": 4,
}

REQUIRED_WORDS = (
    "saffron", "jasmine", "amberwood", "ambergris",
    "fir balsam", "cedar", "sugar", "ambroxan", "oakmoss",
    "Macerate", "Patch-test", "flammable", "ventilated",
)


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the recipe"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 600 <= len(RECIPE) <= 2500, "recipe must be short and complete"
    assert sum(DROPS.values()) == 74, "fragrance drops must total 74"
    assert "74 drops" in RECIPE, "recipe must state the 74-drop total"
    for word in REQUIRED_WORDS:
        assert word in RECIPE, f"recipe is missing required note: {word}"
    write_entry(os.path.join(out_dir, "entry.txt"), RECIPE)


if __name__ == "__main__":
    main()
