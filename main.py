#!/usr/bin/env python3
"""Kitchen perfumery: a Santal 33-inspired DIY fragrance formula.

Writes one concise recipe card to /output/entry.txt (falling back to a
local output/ folder when /output is not available, e.g. when testing).
Standard library only.
"""

import os

# Concentrate formula in grams. Sections are ordered top -> heart -> base
# for reading; the mixing steps weigh base first so the volatile top notes
# spend the least time exposed to air.
SECTIONS = [
    ("Top", [
        ("bergamot FCF", 0.40),
        ("cardamom EO", 0.30),
        ("violet leaf absolute", 0.05),
    ]),
    ("Heart", [
        ("Virginia cedarwood", 1.20),
        ("alpha-isomethyl ionone (iris)", 0.60),
        ("cypriol", 0.25),
    ]),
    ("Base", [
        ("Iso E Super", 2.40),
        ("Sandalore", 1.10),
        ("Javanol", 0.90),
        ("Australian sandalwood", 0.80),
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
        f"Santal-inspired kitchen EDP, {batch:.0f} g at {strength:.0f}% "
        f"(concentrate {concentrate:.2f} g; 0.01 g scale)",
    ]
    for name, items in SECTIONS:
        parts = ", ".join(f"{item} {grams:.2f}" for item, grams in items)
        lines.append(f"{name} ({section_total(items):.2f} g): {parts}.")
    lines += [
        f"Dilution: {concentrate:.2f} g concentrate + {ALCOHOL_G:.2f} g "
        f"perfumer's alcohol (96% ethanol) = {batch:.2f} g, {strength:.0f}% EDP.",
        "Mix: warm viscous bases in warm water; weigh base, heart, then "
        "top into glass, swirl 1 min, add alcohol, cap, shake.",
        "Macerate: dark and cool 3-4 weeks, shake daily week 1 then "
        "weekly; rest 48 h, coffee-filter only if cloudy, bottle in amber "
        "spray. Sandalwood rounds after week 2.",
        "Safety: patch-test a drop inside the elbow, wait 24-48 h; stop "
        "if red/itchy. Check supplier IFRA leave-on limits; keep off "
        "broken skin/eyes, away from flame. FCF bergamot avoids the "
        "citrus sun issue; still skip before sunbathing.",
    ]
    return "\n".join(lines) + "\n"


def validate(text):
    """Fail loudly rather than ship a recipe whose numbers do not add up."""
    concentrate = concentrate_total()
    batch = round(concentrate + ALCOHOL_G, 2)
    assert abs(concentrate - 9.00) < 0.005, concentrate
    assert abs(batch - 50.00) < 0.005, batch
    assert abs(concentrate / batch - 0.18) < 0.001
    for name, _ in SECTIONS:
        assert f"{name} (" in text, name
    for required in ("Dilution:", "Mix:", "Macerate:", "Safety:",
                     "patch-test"):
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
