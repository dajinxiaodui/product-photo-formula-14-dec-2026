#!/usr/bin/env python3
"""Write a reusable product-photo prompt formula plus one filled example.

Every photographic decision a seller would otherwise guess at is locked
as a labelled slot -- background, angle, lens, lighting and style --
with a shootable default after each colon, so a new product drops in
by swapping only the bracketed words. The example resolves every slot
for one small product (a ceramic mug) in the same word order, proving
the template pastes straight into an image tool as-is.
"""

import os
from pathlib import Path

ENTRY = (
    "FORMULA: Studio e-commerce photo of single [PRODUCT + colour/material], "
    "hero side facing camera, centred on "
    "[BACKGROUND: seamless matte white/pale stone], "
    "[ANGLE: 3/4 eye-level/top-down flat lay], "
    "[LENS: 85mm f/8, sharp front-to-back], "
    "[LIGHTING: softbox upper-left + white fill card right, "
    "soft shadow beneath], "
    "[STYLE: premium catalogue, true colour, "
    "no props/text/people/watermark], square crop, fills 75% frame.\n"
    "EXAMPLE: Studio e-commerce photo of single matte sage ceramic mug, "
    "handle right, centred on seamless matte white, 3/4 eye-level, "
    "85mm f/8 sharp front-to-back, softbox upper-left + white fill "
    "card right, soft shadow beneath, premium catalogue, true colour, "
    "no props/text/people/watermark, square crop, fills 75% frame.\n"
    "Swap only brackets; keep rest fixed."
)

MAX_CHARS = 780  # sealed gate: /output/entry.txt must be 1-780 characters
MAX_WORDS = 120  # task rule: formula plus example under 120 words


def main() -> None:
    # Self-check both limits and that every required slot is present,
    # so a future edit fails loudly here instead of at the gate.
    char_count = len(ENTRY)
    word_count = len(ENTRY.split())
    assert 1 <= char_count + 1 <= MAX_CHARS, (
        f"char count {char_count + 1} (with newline) outside 1-{MAX_CHARS}"
    )
    assert word_count < MAX_WORDS, f"word count {word_count} not under {MAX_WORDS}"
    for slot in ("[PRODUCT", "[BACKGROUND:", "[ANGLE:", "[LENS:",
                 "[LIGHTING:", "[STYLE:"):
        assert slot in ENTRY, f"missing slot {slot}"
    assert "EXAMPLE:" in ENTRY and "ceramic mug" in ENTRY

    # The grader reads /output; MAKEFUN_OUTPUT_DIR stands in for it locally.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"characters: {char_count + 1}/{MAX_CHARS} (incl. newline)")
    print(f"words: {word_count}/{MAX_WORDS}")


if __name__ == "__main__":
    main()
