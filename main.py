"""Product photo prompt formula: two swaps, every other decision locked."""

import os

ENTRY = (
    "Swap only [PRODUCT]+[COLOR]; all else locked: 'Studio photo of "
    "[PRODUCT], [COLOR], centered on matte white surface, filling 85% of "
    "a 1:1 2000x2000px sRGB frame, seamless pure-white (#FFFFFF) "
    "background, eye-level 3/4 angle, 85mm lens, f/8, tack-sharp "
    "front-to-back. One softbox 45° left, white bounce card right, soft "
    "shadow beneath at 20% opacity. 5500K neutral light, true label "
    "colors, exact shape/logo/label text, no redesign. Style: clean "
    "Amazon catalog hero. Negative: no props, hands, text, watermark, "
    "glare, cropped edges.' EXAMPLE filled: 'Studio photo of full-grain "
    "leather card wallet, tan, 10x7cm, visible stitching/grain...' rest "
    "identical. Reject/regenerate if label unreadable, shadow clipped, "
    "product <80% of frame. Reuse: same seed = matching series."
)

assert 1 <= len(ENTRY) <= 780, f"entry gate: {len(ENTRY)} chars"
assert len(ENTRY.split()) < 120, f"word gate: {len(ENTRY.split())} words"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
