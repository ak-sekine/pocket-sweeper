#!/usr/bin/env python3
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "font.png"
OUTPUT = ROOT / "obj" / "help_font.png"

# The shared font atlas puts hiragana at tile 65.  Keep this extraction
# explicit so the ROM has a dedicated Japanese asset and cannot accidentally
# depend on the Latin-only font conversion range.
TILE = 8
FIRST = 65
COUNT = 46

def main() -> None:
    source = Image.open(SOURCE).convert("P")
    output = Image.new("P", (COUNT * TILE, TILE), 0)
    output.putpalette(source.getpalette())
    for index in range(COUNT):
        x = (FIRST + index) % 16 * TILE
        y = (FIRST + index) // 16 * TILE
        output.paste(source.crop((x, y, x + TILE, y + TILE)), (index * TILE, 0))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    output.save(OUTPUT, optimize=False)

if __name__ == "__main__":
    main()
