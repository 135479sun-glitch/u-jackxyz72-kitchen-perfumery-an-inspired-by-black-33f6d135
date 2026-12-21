#!/usr/bin/env python3
"""Kitchen perfumery: a Black Opium-inspired recipe, weighed in grams.

Design: a 100 g batch at 15% concentrate, so every ingredient is
0.5 g or more and an ordinary kitchen scale can weigh it. The
public notes lead in order: pink pepper and pear on top, coffee
with jasmine and orange blossom in the heart, vanilla, patchouli
and cedar underneath. Every clause carries a number: grams,
minutes, days, drops, hours.
"""

import os
from pathlib import Path

CHAR_CAP = 1000
RECIPE = (
    "Black Opium-inspired, 100 g batch, 15% concentrate. "
    "Weigh into a clean 120 ml glass bottle: vanilla absolute 3.0 g, "
    "cedarwood atlas oil 3.0 g, coffee CO2 extract 2.5 g, patchouli oil "
    "2.0 g, jasmine sambac absolute 1.5 g, orange blossom absolute 1.5 g, "
    "pear accord 1.0 g, pink pepper CO2 0.5 g (15.0 g total). "
    "Stir the concentrate 2 minutes, add 85.0 g perfumer's alcohol "
    "(or 190-proof grain alcohol where legal), cap and shake 30 seconds. "
    "Macerate 14 days in a dark cupboard, shaking 5 seconds daily for the "
    "first 7 days, then rest it undisturbed 7 more days to cure. "
    "Decant through a paper coffee filter into a spray bottle; label it "
    "with the date and '15%'. Patch test first: 1 drop on the inner elbow, "
    "wait 24 hours, and do not use it if skin reddens or itches. "
    "Keep away from flame, eyes and broken skin, follow each supplier's "
    "maximum-use rate, and never spray near children or pets. "
    "Coffee and vanilla lead; flowers lift; pear and pepper sparkle on top."
)
MUST_MENTION = (
    "coffee", "vanilla", "jasmine", "orange blossom", "pear",
    "pink pepper", "patchouli", "cedar", "Patch test", "14 days",
)
GRAMS = (3.0, 3.0, 2.5, 2.0, 1.5, 1.5, 1.0, 0.5)


def gate_check(candidate: str) -> None:
    """Refuse anything the sealed scorer or the brief would refuse."""
    if not 1 <= len(candidate) <= CHAR_CAP:
        raise SystemExit(f"length {len(candidate)} outside 1..{CHAR_CAP}")
    missing = [word for word in MUST_MENTION if word not in candidate]
    if missing:
        raise SystemExit(f"missing notes or safety: {missing}")
    if sum(GRAMS) != 15.0:
        raise SystemExit("concentrate must total 15.0 g of the 100 g batch")
    if "85.0 g" not in candidate:
        raise SystemExit("the alcohol carrier must be weighed too")
    if candidate != candidate.strip():
        raise SystemExit("no padding at either end of the recipe")
    if "24 hours" not in candidate:
        raise SystemExit("the patch test needs its waiting time")


def destination() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; then /output; then a local folder."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    shared = Path("/output")
    try:
        shared.mkdir(parents=True, exist_ok=True)
        if os.access(shared, os.W_OK):
            return shared
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def emit() -> None:
    gate_check(RECIPE)
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    payload = RECIPE.encode("utf-8")  # no trailing newline, ever
    (folder / "entry.txt").write_bytes(payload)
    os.chmod(folder / "entry.txt", 0o644)
    print(RECIPE)
    print(f"[{len(RECIPE)}/{CHAR_CAP} chars]")


if __name__ == "__main__":
    emit()
