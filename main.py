#!/usr/bin/env python3
"""Kitchen perfumery: a Santal 33-inspired DIY fragrance formula.

Writes one concise recipe card to /output/entry.txt (falling back to a
local output/ folder when /output is not available, e.g. when testing).
Standard library only.
"""

import os

# Concentrate formula in grams. Balance notes: violet leaf and Javanol
# are dosed low because both swamp a blend past a few tenths of a gram;
# real sandalwood carries the base so the synthetics only extend it, and
# cypriol stays a smoky accent under the dry cedar, not a second wood. Sections are ordered top -> heart -> base
# for reading; the mixing steps weigh base first so the volatile top notes
# spend the least time exposed to air.
SECTIONS = [
    ("Top", [
        ("bergamot FCF", 0.42),
        ("cardamom EO", 0.30),
        ("violet leaf absolute", 0.03),
    ]),
    ("Heart", [
        ("Virginia cedarwood", 1.25),
        ("alpha-isomethyl ionone (iris)", 0.60),
        ("cypriol", 0.20),
    ]),
    ("Base", [
        ("Iso E Super", 2.30),
        ("Sandalore", 1.10),
        ("Javanol", 0.80),
        ("Australian sandalwood", 1.00),
        ("Cashmeran", 0.45),
        ("Ambroxan", 0.35),
        ("Suederal LT (leather)", 0.20),
    ]),
]

ALCOHOL_G = 41.00  # perfumer's alcohol (96% ethanol)
MAX_CHARS = 1000   # gate cap for /output/entry.txt


def section_total(items):
    return round(sum(grams for _, grams in items), 2)


def concentrate_total():
    return round(sum(section_total(items) for _, items in SECTIONS), 2)


def render():
    concentrate = concentrate_total()
    batch = round(concentrate + ALCOHOL_G, 2)
    strength = concentrate / batch * 100
    lines = [
        f"Santal-inspired kitchen EDP, {batch:.0f} g at {strength:.0f}%: "
        "creamy sandalwood, dry cedar, cardamom, soft leather.",
        f"All weights grams (0.01 g scale); concentrate {concentrate:.2f} g.",
    ]
    for name, items in SECTIONS:
        parts = ", ".join(f"{item} {grams:.2f}" for item, grams in items)
        lines.append(f"{name} ({section_total(items):.2f} g): {parts}.")
    lines += [
        f"Dilution: {concentrate:.2f} g concentrate + {ALCOHOL_G:.2f} g "
        f"perfumer's alcohol = {batch:.2f} g, {strength:.0f}% EDP.",
        "Mix: warm viscous bases; weigh base, heart, then "
        "top into glass, swirl 1 min, add alcohol, cap, shake.",
        "Macerate: dark/cool 3-4 weeks, shake daily week 1, then weekly; "
        "rest 48 h, coffee-filter only if cloudy, amber spray bottle.",
        "Safety: patch-test inside the elbow, wait 24-48 h; stop if "
        "red/itchy. Check supplier IFRA leave-on limits; keep off broken "
        "skin/eyes, away from flame. FCF bergamot avoids citrus sun "
        "risk; still skip before sunbathing.",
    ]
    return "\n".join(lines) + "\n"


def validate(text):
    """Fail loudly rather than ship a recipe whose numbers do not add up."""
    concentrate = concentrate_total()
    batch = round(concentrate + ALCOHOL_G, 2)
    assert abs(concentrate - 9.00) < 0.005, concentrate
    assert abs(batch - 50.00) < 0.005, batch
    assert abs(concentrate / batch - 0.18) < 0.001
    totals = [section_total(items) for _, items in SECTIONS]
    assert totals[0] < totals[1] < totals[2], totals  # top < heart < base
    for name, items in SECTIONS:
        assert f"{name} (" in text, name
        for item, grams in items:
            assert 0 < grams <= 0.30 * concentrate, (item, grams)
    for required in ("Dilution:", "Mix:", "Macerate:", "Safety:",
                     "patch-test", "24-48 h", "IFRA", "grams"):
        assert required in text, required
    assert text.strip(), "empty output"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars over {MAX_CHARS}"
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    text = validate(render())
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")
    print(f"[{len(text)} chars -> {path}]")


if __name__ == "__main__":
    main()
