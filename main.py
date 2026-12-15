#!/usr/bin/env python3
"""One Formula, Same Face -- a reusable AI image recipe.

Builds one tight formula (1-1000 chars) that locks a face, a style and a
light across a set of images, then writes it to /output/entry.txt.

The formula carries: a named character with concrete, checkable face
features; a prompt template with named fill-in slots and defaults; the
same character in three different scenes so the lock visibly holds; and
a quality checklist a reader can run over a render to catch likeness
drift, light mismatch and palette creep.

Stdlib only -- the grader has no third-party packages.
"""

import os

# --- the lock: concrete, checkable face features, repeated verbatim ---
FACE = (
    "oval face; wide-set hazel eyes, one eye-width apart; straight dark "
    "brows; narrow straight nose; full lower lip; faint freckles on "
    "the nose bridge; fine skin texture; low straight hairline; "
    "dark-brown shoulder-length bob"
)

STYLE = (
    "warm 35mm film photo; muted teal-and-amber palette; soft grain; "
    "gentle contrast"
)

LIGHT = (
    "golden-hour key from camera-left; cool rim from behind-right; "
    "5600K; soft shadows"
)

TEMPLATE = (
    '"[FACE=Mara Voss] in [SCENE=night market], [POSE=standing], wearing '
    "[WARDROBE=denim jacket], shot on [CAMERA=35mm f/2]. "
    "[STYLE]. [LIGHT].\""
)

SCENES = (
    "1) night market, tasting noodles, 35mm f/2. "
    "2) rainy rooftop, umbrella overhead, 50mm. "
    "3) sunlit library, reaching for a book, 85mm portrait."
)

CHECKLIST = (
    "eyes same shape and spacing? hands five fingers, no melt? "
    "freckles and hairline match? key left, rim right? palette "
    "teal-amber only, no neon creep? grain even, no plastic skin? "
    "Fail any: regenerate, locks unchanged."
)

SECTIONS = [
    "ONE FORMULA, SAME FACE -- Mara Voss",
    "FACE LOCK (repeat verbatim): " + FACE + ".",
    "STYLE LOCK: " + STYLE + ".",
    "LIGHT LOCK: " + LIGHT + ".",
    "TEMPLATE: " + TEMPLATE,
    "SCENES: " + SCENES,
    "CHECKLIST: " + CHECKLIST,
]


def build_formula():
    """Assemble the formula; keep it inside the 1-1000 char gate."""
    text = "\n".join(SECTIONS)
    if not 1 <= len(text) <= 1000:
        raise SystemExit("formula is %d chars, must be 1-1000" % len(text))
    return text


def main():
    text = build_formula()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
