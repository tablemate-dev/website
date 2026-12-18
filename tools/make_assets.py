#!/usr/bin/env python3
"""Make the site's three PNG assets from assets/logo.png and the site's fonts, in a given colour.

    python3 tools/make_assets.py                # the current accent, #2f6663
    python3 tools/make_assets.py '#3b6fd4'      # another accent
    python3 tools/make_assets.py --help         # the other colours, and --out

Writes favicon.png (64 px, the mark on transparent), apple-touch-icon.png (180 px, the mark on
white) and og-card.png (1200x630, the mark and the headline). Needs ImageMagick 7 (`magick`),
whose FreeType reads the WOFF2 fonts directly; nothing else.
"""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ASSETS = SITE / "assets"
LOGO = ASSETS / "logo.png"
SANS_BOLD = ASSETS / "fonts" / "google-sans-latin-700-normal.woff2"
MONO = ASSETS / "fonts" / "google-sans-code-latin-400-normal.woff2"

# The card's layout, in pixels: the mark on the left, the text block to its right.
CARD_W, CARD_H = 1200, 630
MARK_X, MARK_W = 90, 330
TEXT_X = MARK_X + MARK_W + 70
BAR_H = 14
# (text, font, size, letter spacing, colour key, baseline)
CARD_TEXT = [
    ("TABLEMATE", MONO, 19, 2.7, "accent", 178),
    ("State it as a table.", SANS_BOLD, 62, -1.9, "text", 259),
    ("The solver fills", SANS_BOLD, 62, -1.9, "accent", 328),
    ("the blanks.", SANS_BOLD, 62, -1.9, "accent", 397),
    ("tablemate.dev", MONO, 26, 0, "muted", 464),
]


def colour(value):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise argparse.ArgumentTypeError(f"not a #rrggbb colour: {value}")
    return value.lower()


def magick(*args):
    subprocess.run(["magick", *map(str, args)], check=True)


def mark(path, width, fill):
    """The logo's shape (its alpha) in one colour, `width` pixels wide."""
    w, h = (int(n) for n in subprocess.run(["magick", "identify", "-format", "%w %h", LOGO],
                                           check=True, capture_output=True, text=True).stdout.split())
    magick("-size", f"{w}x{h}", f"xc:{fill}", "(", LOGO, "-alpha", "extract", ")",
           "-compose", "CopyOpacity", "-composite", "-resize", f"{width}x", path)
    return round(width * h / w)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("accent", nargs="?", type=colour, default="#16817c",
                        help="the mark's and the headline's colour (default %(default)s)")
    parser.add_argument("--strong", type=colour, default="#16817c", help="the card's bottom bar (default %(default)s)")
    parser.add_argument("--text", type=colour, default="#1a2827", help="the card's first line (default %(default)s)")
    parser.add_argument("--muted", type=colour, default="#4d6160", help="the card's address (default %(default)s)")
    parser.add_argument("--bg", type=colour, default="#f4f7f6", help="the card's background (default %(default)s)")
    parser.add_argument("--out", type=Path, default=ASSETS, help="where to write the PNGs (default: assets/)")
    args = parser.parse_args()
    if not shutil.which("magick"):
        sys.exit("make_assets: needs ImageMagick 7 (the `magick` command)")
    args.out.mkdir(parents=True, exist_ok=True)
    colours = {"accent": args.accent, "text": args.text, "muted": args.muted}

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        png8 = ["-strip", "-depth", "8", "-define", "png:color-type=6"]

        mark(tmp / "m64.png", 64, args.accent)
        magick("-size", "64x64", "xc:none", tmp / "m64.png", "-gravity", "center", "-compose", "Over", "-composite",
               *png8, args.out / "favicon.png")

        mark(tmp / "m136.png", 136, args.accent)
        magick("-size", "180x180", "xc:white", tmp / "m136.png", "-gravity", "center", "-compose", "Over", "-composite",
               "-alpha", "off", "-strip", "-depth", "8", args.out / "apple-touch-icon.png")

        mark_h = mark(tmp / "card-mark.png", MARK_W, args.accent)
        card = ["-size", f"{CARD_W}x{CARD_H}", f"xc:{args.bg}",
                tmp / "card-mark.png", "-geometry", f"+{MARK_X}+{(CARD_H - mark_h) // 2}", "-composite",
                "-fill", args.strong, "-draw", f"rectangle 0,{CARD_H - BAR_H} {CARD_W},{CARD_H}"]
        for text, font, size, spacing, key, baseline in CARD_TEXT:
            card += ["-font", font, "-pointsize", size, "-kerning", spacing, "-fill", colours[key],
                     "-annotate", f"+{TEXT_X}+{baseline}", text]
        magick(*card, "-alpha", "off", "-strip", "-depth", "8", "-define", "png:compression-level=9",
               args.out / "og-card.png")

    for name in ("favicon.png", "apple-touch-icon.png", "og-card.png"):
        print(args.out / name)


if __name__ == "__main__":
    main()
