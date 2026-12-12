#!/usr/bin/env python3
"""Build Japanese help tiles and staged BG-map records."""
from pathlib import Path
import sys
import unicodedata
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from assets.misaki_help_glyphs import GLYPHS

TEXT = ROOT / "assets" / "help_text.txt"
TEXT_EN = ROOT / "assets" / "help_text_en.txt"
PNG = ROOT / "obj" / "help_font.png"
INC = ROOT / "obj" / "help_text.inc"
BASE_TILE = 138
MAX_TILES = 118
MARKS = {
    # These tiles are staged one map row above the base kana.  Keep the
    # marks in the lower part of that tile so they read as the diacritic of
    # the kana below, rather than as punctuation on the preceding line.
    "\u3099": ("HELP_DAKUTEN_TILE", (0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x12, 0x09)),
    "\u309a": ("HELP_HANDAKUTEN_TILE", (0x00, 0x00, 0x00, 0x00, 0x00, 0x0c, 0x12, 0x0c)),
}
DIAGRAM = [
    (["TILE_OPEN_0 + 1", "TILE_MINE", "TILE_OPEN_0 + 1"], 9, 8),
    (["TILE_OPEN_0 + 1", "TILE_OPEN_0 + 1", "TILE_OPEN_0 + 1"], 10, 8),
    (["TILE_OPEN_0", "TILE_OPEN_0", "TILE_OPEN_0"], 11, 8),
]
ASCII_TILES = {
    **{chr(ord("A") + i): f"TILE_LETTER_A + '{chr(ord('A') + i)}' - 'A'" for i in range(26)},
    **{str(i): f"TILE_DIGIT_0 + {i}" for i in range(10)},
    ":": "TILE_COLON",
}
MENU_TEXT = {
    "PauseResumeText": ("つづける", 14),
    "PauseRestartText": ("はじめから　やりなおす", 11),
    "PauseBackToTitleText": ("タイトルへ", 14),
    "PuzzleSelectHelpLine1": ("↑↓:ばんごうを　1ずつ　かえる", 19),
    "PuzzleSelectHelpLine2": ("←→:ばんごうを　10ずつ　かえる", 19),
    "PuzzleSelectHelpLine3": ("A:はじめる B:もどる", 19),
}
MENU_TEXT_EN = {
    "PuzzleSelectHelpLine1": ("↑↓: 1 STEP", 19),
    "PuzzleSelectHelpLine2": ("←→: 10 STEPS", 19),
    "PuzzleSelectHelpLine3": ("A: START B: BACK", 19),
}
VOICED = "がぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽ"
FOOTER = " ← →:ページ B:もどる"


def parse(path):
    pages, page = [], None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if line.startswith("["):
            page = []
            pages.append(page)
        elif line.strip():
            page.append(line)
    return pages


def visual_line(line):
    cells, marks = [], []
    for char in unicodedata.normalize("NFD", line):
        if char in MARKS:
            if not cells:
                raise ValueError("combining mark without a base")
            marks.append((len(cells) - 1, MARKS[char][0]))
        else:
            cells.append(char)
    return cells, marks


def expression(char):
    if char in (" ", "\u3000"):
        return "TILE_BLANK"
    if char in ASCII_TILES:
        return ASCII_TILES[char]
    return None


def compile_pages(path, footer, chars):
    pages = parse(path)
    if len(pages) != 5:
        raise ValueError(f"{path.name}: expected five help pages")
    records = []
    for page_number, page in enumerate(pages, 1):
        page_records, row = [], 1
        last_text_row = None
        for source in page:
            if source.startswith("@row"):
                row = int(source[4:])
                continue
            if source == "@diagram":
                # Keep the three diagram rows packed, but leave the same
                # one-row rhythm for the preceding text and following help.
                page_records.extend((f"HelpPage{page_number}Diagram{i}", values, r + 2, c, []) for i, (values, r, c) in enumerate(DIAGRAM, 1))
                row = 14
                last_text_row = None
                continue
            cells, marks = visual_line(source)
            if len(cells) > 19:
                raise ValueError(f"line exceeds 19 tiles: {source}")
            if row < 1 or row > 17:
                raise ValueError(f"line does not fit 18-row DMG screen: row {row}: {source}")
            if marks and row == 1:
                raise ValueError(f"no row above voiced line: {source}")
            while marks:
                occupied_now = {(r, c) for _, values, r, c, _ in page_records for c in range(c, c + len(values))}
                if not any((row - 1, 1 + mark_column) in occupied_now for mark_column, _ in marks):
                    break
                row += 1
            if row > 17:
                raise ValueError(f"line or mark does not fit 18-row DMG screen: row {row}: {source}")
            if last_text_row is not None and row - last_text_row < 2:
                raise ValueError(f"text lines must have one blank tile row: page {page_number}, row {row}: {source}")
            for char in cells:
                if expression(char) is None:
                    if char not in GLYPHS or char in VOICED:
                        raise ValueError(f"Misaki source has no unvoiced glyph for {char!r}")
                    if char not in chars:
                        chars.append(char)
            label = f"HelpPage{page_number}Line{len(page_records) + 1}"
            page_records.append((label, cells, row, 1, marks))
            last_text_row = row
            row += 2
        # The navigation hint is one shared definition, always staged on the
        # last visible text row for every page.
        cells, marks = visual_line(footer)
        for char in cells:
            if expression(char) is None:
                if char not in GLYPHS or char in VOICED:
                    raise ValueError(f"Misaki source has no unvoiced glyph for {char!r}")
                if char not in chars:
                    chars.append(char)
        page_records.append((f"HelpPage{page_number}Footer", cells, 17, 1, marks))
        occupied = set()
        for _, values, r, c, _ in page_records:
            for cell in ((r, column) for column in range(c, c + len(values))):
                if cell in occupied:
                    raise ValueError(f"本文セルが重複しています on page {page_number}: row {r}, column {cell[1]}")
                occupied.add(cell)
        mark_cells = set()
        for _, _, r, c, marks in page_records:
            for mark_column, _ in marks:
                if (r - 1, c + mark_column) in occupied:
                    raise ValueError(f"dakuten would overwrite an earlier row on page {page_number}: row {r}, column {c + mark_column}")
                if r - 1 < 0:
                    raise ValueError("mark would be outside the DMG screen")
                cell = (r - 1, c + mark_column)
                if cell in mark_cells:
                    raise ValueError("multiple marks would overlap")
                mark_cells.add(cell)
        records.append(page_records)

    return records


def compile_menu(text, chars):
    menu_rows = {}
    for label, (source, width) in text.items():
        cells, marks = visual_line(source)
        if len(cells) > width:
            raise ValueError(f"menu text exceeds its tile width: {source}")
        for char in cells:
            if expression(char) is None:
                if char not in GLYPHS:
                    raise ValueError(f"Misaki source has no glyph for {char!r}")
                if char not in chars:
                    chars.append(char)
        menu_rows[label] = (cells, marks)
    return menu_rows


def assemble_menu(rows, lookup):
    lines = []
    for label, (cells, marks) in rows.items():
        mark_map = dict(marks)
        mark_row = [mark_map.get(i, "TILE_BLANK") for i in range(len(cells))] if marks else []
        lines.append(f"{label}Marks:: db {', '.join(mark_row + ['$FF'])}")
        values = [expression(char) or lookup[char] for char in cells]
        lines.append(f"{label}:: db {', '.join(values + ['$FF'])}")
    return lines


def main():
    chars = []
    records = compile_pages(TEXT, FOOTER, chars)
    menu_rows = compile_menu(MENU_TEXT, chars)

    # The English layout reuses the established shared font tiles. Compile
    # after JP so the current ROM keeps exactly the same tile ordering.
    jp_chars = chars.copy()
    records_en = compile_pages(TEXT_EN, " ← →:PAGE B:BACK", chars)
    menu_en = compile_menu(MENU_TEXT_EN, chars)
    if chars != jp_chars:
        raise ValueError("English help must use the shared font tiles")

    # Reserve $FF as the DrawText terminator, even if another glyph is added.
    if len(chars) + len(MARKS) >= MAX_TILES:
        raise ValueError(f"help glyph count exceeds VRAM budget: {len(chars) + len(MARKS)} > {MAX_TILES}")
    all_chars = chars + list(MARKS)
    image = Image.new("P", (len(all_chars) * 8, 8), 0)
    image.putpalette([0xE0, 0xF8, 0xD0, 0x88, 0xC0, 0x70, 0x34, 0x68, 0x56, 0x08, 0x18, 0x20] + [0] * 756)
    pixels = image.load()
    for index, char in enumerate(all_chars):
        bitmap = MARKS[char][1] if char in MARKS else GLYPHS[char]
        for y, bits in enumerate(bitmap):
            for x in range(8):
                if bits & (0x80 >> x):
                    pixels[index * 8 + x, y] = 3
    PNG.parent.mkdir(parents=True, exist_ok=True)
    image.save(PNG, optimize=False)

    lines = [
        "; generated from assets/help_text*.txt and Misaki bitmaps; do not edit",
        f"DEF HELP_FONT_TILE_COUNT EQU {len(all_chars)}",
        f"DEF HELP_DAKUTEN_TILE EQU {BASE_TILE + len(chars)}",
        f"DEF HELP_HANDAKUTEN_TILE EQU {BASE_TILE + len(chars) + 1}",
    ]
    lookup = {char: str(BASE_TILE + index) for index, char in enumerate(chars)}
    lines.append("IF !DEF(POCKET_SWEEPER_EN)")
    lines.extend(assemble_pages(records, lookup))
    lines.extend(assemble_menu(menu_rows, lookup))
    lines.append("ELSE")
    lines.extend(assemble_pages(records_en, lookup))
    lines.extend(assemble_menu(menu_en, lookup))
    lines.append("ENDC")
    INC.write_text("\n".join(lines), encoding="utf-8")


def assemble_pages(records, lookup):
    lines = []
    for page_number, page_records in enumerate(records, 1):
        stage_entries = []
        for label, values, row, col, marks in page_records:
            rendered = values if values and values[0].startswith("TILE_") else [expression(char) or lookup[char] for char in values]
            lines.append(f"{label}: db {', '.join(rendered)}, $FF")
            for mark_number, (mark_column, mark_name) in enumerate(marks, 1):
                mark_label = f"{label}Mark{mark_number}"
                lines.append(f"{mark_label}: db {mark_name}, $FF")
                stage_entries.append((mark_label, row - 1, col + mark_column))
            stage_entries.insert(len(stage_entries) - len(marks), (label, row, col))
        lines.append(f"DEF HELP_PAGE{page_number}_STAGE_COUNT EQU {len(stage_entries)}")
        lines.append(f"HowToPage{page_number}StageTable:")
        for label, row, col in stage_entries:
            lines.append(f"    dw {label}")
            lines.append(f"    db {row}, {col}")
        lines.append("")
    return lines


if __name__ == "__main__":
    main()
