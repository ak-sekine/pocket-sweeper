#!/usr/bin/env python3
from pathlib import Path
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from assets.misaki_help_glyphs import GLYPHS
TEXT = ROOT / "assets" / "help_text.txt"
PNG = ROOT / "obj" / "help_font.png"
INC = ROOT / "obj" / "help_text.inc"
BASE_TILE = 138
MAX_TILES = 118


def parse():
    pages, page = [], None
    for raw in TEXT.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("["):
            page = []
            pages.append(page)
        elif line:
            if len(line) > 20:
                raise ValueError(f"line exceeds 20 tiles: {line}")
            page.append(line)
    return pages


def main():
    pages = parse()
    chars = "".join(dict.fromkeys("".join("".join(page) for page in pages)))
    if len(chars) > MAX_TILES:
        raise ValueError(f"help glyph count exceeds VRAM budget: {len(chars)} > {MAX_TILES}")
    for ch in chars:
        if ch != " " and ch not in GLYPHS:
            raise ValueError(f"Misaki source has no glyph for {ch!r}")
    if GLYPHS["あ"] == GLYPHS["ん"]:
        raise ValueError("distinct Japanese glyphs are identical")

    image = Image.new("P", (len(chars) * 8, 8), 0)
    image.putpalette([0xE0, 0xF8, 0xD0, 0x88, 0xC0, 0x70, 0x34, 0x68, 0x56, 0x08, 0x18, 0x20] + [0] * 756)
    pixels = image.load()
    for index, ch in enumerate(chars):
        if ch == " ":
            continue
        for y, row in enumerate(GLYPHS[ch]):
            for x in range(8):
                if row & (0x80 >> x):
                    pixels[index * 8 + x, y] = 3
    PNG.parent.mkdir(parents=True, exist_ok=True)
    image.save(PNG, optimize=False)

    lookup = {ch: BASE_TILE + i for i, ch in enumerate(chars)}
    lines = [
        "; generated from assets/help_text.txt and Misaki bitmaps; do not edit",
        f"DEF HELP_FONT_TILE_COUNT EQU {len(chars)}",
    ]
    for page_index, page in enumerate(pages, 1):
        for line_index, line in enumerate(page, 1):
            values = [str(lookup[ch]) if ch != " " else "TILE_BLANK" for ch in line]
            lines.append(f"HelpPage{page_index}Line{line_index}: db {', '.join(values)}, $FF")
    INC.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
