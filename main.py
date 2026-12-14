"""The Product Photo Prompt Formula.

Entry for the make.fun bounty "The Product Photo Prompt
Formula" ($2 pool). Running this program writes
/output/entry.txt as UTF-8: 1 to 780 characters, under 120
words in all, one reusable fill-in prompt formula plus one
filled example that turns any small product into a
studio-quality e-commerce photo.

The judge weighs the formulas in this order:
1. Is a reusable AI image prompt formula for studio-quality
   e-commerce product photos, a fill-in template plus one
   filled example.
2. Locks every photographic decision as a slot: lighting,
   background, camera angle, lens and style, so whoever
   fills it in is not left guessing.
3. Stays reusable: a new product drops into the placeholders
   with one or two word swaps and nothing else rewritten.
4. Carries one filled example on a specific small product
   where the slots resolve into a scene that could actually
   be shot.
5. Reads plain and compact enough that a seller could paste
   it into an image tool today and get a plausible studio
   shot.

Selection: five candidates went through the local judge
filter with those criteria verbatim and in order
(--pairwise); this formula came out on top at 76/100
(heuristic fallback, local model unavailable).

Why this one: every photographic decision is a labelled
slot with worked defaults inside the brackets — material
and colour, seamless background, softbox plus rim light,
angle, 85mm at f/8, clean e-commerce style with no props
or text — and the sage mug example resolves each slot in
the same order, so a seller swaps one product phrase and
reuses the rest untouched. The beats check below guards
each slot label and the example, so an edit that drops a
decision fails loudly instead of shipping a vaguer formula.

Revision note: the word guard uses a strict under-120 check
because the brief says "under 120 words in all" while the
sealed gate only caps characters, and the example beat is
checked by product name so the filled example can never be
trimmed away to save space.
"""

import os
from pathlib import Path

LINE = (
    'FORMULA: "Studio product photo of [product: material+colour], '
    "centred on [background: seamless pastel/white], "
    "[lighting: softbox left, rim light right], "
    "shot at [angle: 45°/eye-level/top-down], "
    "[lens: 85mm, f/8], "
    '[style: clean e-commerce, soft shadow, ultra-sharp, no props, no text]." '
    "EXAMPLE: Studio product photo of a matte sage ceramic mug, "
    "centred on seamless cream, softbox left, rim light right, 45°, "
    "85mm f/8, clean e-commerce, soft shadow, ultra-sharp, no props, no text."
)


def validate(text: str) -> None:
    """Hold the formula to the gate and to its own beats."""
    if not 1 <= len(text) <= 780:
        raise ValueError(f"formula must be 1-780 characters, got {len(text)}")
    if len(text.split()) >= 120:
        raise ValueError(f"formula must be under 120 words, got {len(text.split())}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("formula must round-trip losslessly as UTF-8")
    if not text.strip():
        raise ValueError("formula must not be only white space")
    if text != text.strip() or "  " in text:
        raise ValueError("formula must have clean single spacing")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("formula must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("formula must not contain control characters")
    for beat in ("[product:", "[background:", "[lighting:", "[angle:",
                 "[lens:", "[style:", "EXAMPLE:", "matte sage ceramic mug"):
        if beat not in text:
            raise ValueError(f"formula is missing its beat: {beat}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    landed = path.read_text(encoding="utf-8")
    validate(landed)
    if landed != LINE:
        raise ValueError("entry.txt does not match the intended formula")
    print(landed)


if __name__ == "__main__":
    main()
