"""Write the product-photo prompt formula entry to /output/entry.txt.

The entry is one reusable fill-in template (swap only [PRODUCT]) plus
one filled example, 95 words and 772 characters: under the brief's
120-word limit and inside the gate's 1..780 character window.
"""

import os

TEXT = (
    "TEMPLATE (swap only [PRODUCT]): Studio product photo of "
    "[PRODUCT: material+color+finish] on [SURFACE: matte slab/linen], "
    "[BACKGROUND: seamless warm-white/sage sweep], "
    "[LIGHT: softbox 45° left, fill card right], soft shadows right, "
    "[ANGLE: eye-level/45° high], [LENS: 85mm macro f/8, tack-sharp], "
    "[FRAME: fills 70%, headroom], [PALETTE: warm neutrals], "
    "[STYLE: photorealistic ultra-detailed catalog], [RATIO: 4:5/1:1]. "
    "Negative: hands, text, watermark, distortion.\n"
    "EXAMPLE: speckled cream ceramic mug on matte stone slab, seamless "
    "warm-white sweep, softbox 45° left, fill card right, soft shadows "
    "right, eye-level, 85mm macro f/8 tack-sharp, fills 70%, headroom, "
    "warm neutrals, photorealistic ultra-detailed catalog style, 4:5. "
    "Negative: hands, text, watermark, distortion."
)


SLOTS = ["[PRODUCT:", "[SURFACE:", "[BACKGROUND:", "[LIGHT:", "[ANGLE:",
         "[LENS:", "[FRAME:", "[PALETTE:", "[STYLE:", "[RATIO:"]
EXAMPLE_VALUES = ["ceramic mug", "stone slab", "warm-white sweep",
                  "softbox 45° left", "eye-level", "85mm macro", "70%",
                  "warm neutrals", "catalog style", "4:5"]


def check_entry():
    words = len(TEXT.split())
    chars = len(TEXT)
    assert words < 120, words
    assert 1 <= chars <= 780, chars
    template, example = TEXT.split("\nEXAMPLE: ", 1)
    for slot in SLOTS:
        assert slot in template, slot
    for value in EXAMPLE_VALUES:
        assert value in example, value
    assert "Negative:" in template and "Negative:" in example


def main():
    check_entry()
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
