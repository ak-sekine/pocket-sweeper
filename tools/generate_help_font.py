#!/usr/bin/env python3
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
TEXT = ROOT / "assets" / "help_text.txt"
FONT = ROOT / "assets" / "NuKinakoMochi-Reg.otf"
PNG = ROOT / "obj" / "help_font.png"
INC = ROOT / "obj" / "help_text.inc"
BASE_TILE = 138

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
    if len(chars) > 110:
        raise ValueError(f"help glyph count exceeds VRAM budget: {len(chars)} > 110")
    charset = subprocess.check_output(
        ["fc-query", "--format=%{charset}", str(FONT)], text=True
    ).strip()
    cmap = set()
    for token in charset.split():
        bounds = [int(part, 16) for part in token.split("-")]
        cmap.update(range(bounds[0], bounds[-1] + 1))
    for ch in chars:
        if ch != " " and ord(ch) not in cmap:
            raise ValueError(f"font cmap has no glyph for {ch!r}")
    font = ImageFont.truetype(str(FONT), 8)
    rendered = {}
    for ch in chars:
        if ch != " ":
            mask = font.getmask(ch)
            if not mask.getbbox():
                raise ValueError(f"font has empty glyph for {ch!r}")
            rendered[ch] = bytes(mask)
    if rendered.get("あ") == rendered.get("ん"):
        raise ValueError("distinct Japanese glyphs rendered identically")
    palette = [0xE0, 0xF8, 0xD0, 0x88, 0xC0, 0x70, 0x34, 0x68, 0x56, 0x08, 0x18, 0x20] + [0] * 756
    image = Image.new("P", (len(chars) * 8, 8), 0)
    image.putpalette(palette)
    draw = ImageDraw.Draw(image)
    for index, ch in enumerate(chars):
        if ch != " ":
            box = draw.textbbox((0, 0), ch, font=font)
            x = index * 8 + (8 - (box[2] - box[0])) // 2 - box[0]
            y = (8 - (box[3] - box[1])) // 2 - box[1]
            draw.text((x, y), ch, font=font, fill=3)
    PNG.parent.mkdir(parents=True, exist_ok=True)
    image.save(PNG, optimize=False)
    lookup = {ch: BASE_TILE + i for i, ch in enumerate(chars)}
    lines = ["; generated from assets/help_text.txt; do not edit"]
    for page_index, page in enumerate(pages, 1):
        for line_index, line in enumerate(page, 1):
            values = [str(lookup[ch]) if ch != " " else "TILE_BLANK" for ch in line]
            lines.append(f"HelpPage{page_index}Line{line_index}: db {', '.join(values)}, $FF")
    INC.write_text("\n".join(lines) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
