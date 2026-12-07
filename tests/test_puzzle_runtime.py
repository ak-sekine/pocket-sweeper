import hashlib
import pathlib
import re
import subprocess
import unittest


ROOT = pathlib.Path(__file__).parents[1]


class PuzzleRuntimeTests(unittest.TestCase):
    def test_packed_deck_is_the_approved_100_record_block(self):
        out = ROOT / "obj" / "puzzles-runtime-test.bin"
        if out.exists():
            out.unlink()
        subprocess.run(
            ["python3", "tools/puzzle_tools.py", "pack", "assets/puzzles.json", str(out)],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        try:
            self.assertEqual(out.stat().st_size, 2704)
            self.assertEqual(
                hashlib.sha256(out.read_bytes()).hexdigest(),
                "725b9c9abddb6ab797ad921f8947d18991c8eb461001bd56efa60c3d81e96cfb",
            )
        finally:
            out.unlink(missing_ok=True)

    def test_runtime_links_data_and_has_separate_puzzle_state(self):
        game = (ROOT / "src" / "game.asm").read_text()
        makefile = (ROOT / "Makefile").read_text()
        puzzles = (ROOT / "src" / "puzzles.asm").read_text()
        self.assertIn("wPuzzleLastStarted", game)
        self.assertIn("Game_LoadPuzzle", game)
        self.assertIn("Game_StartPuzzle", game)
        self.assertIn("INCBIN \"obj/puzzles.bin\"", puzzles)
        self.assertIn("$(PUZZLE_BIN): assets/puzzles.json", makefile)

    def test_title_and_selector_contract_is_present(self):
        graphics = (ROOT / "src" / "graphics.asm").read_text()
        inc = (ROOT / "include" / "graphics.inc").read_text()
        self.assertIn("Graphics_DrawPuzzleSelectScreen::", graphics)
        self.assertIn("PuzzleModeMenuText:", graphics)
        self.assertIn("TITLE_MENU_PUZZLE_Y", inc)
        self.assertIn("and PAD_A | PAD_START", (ROOT / "src" / "game.asm").read_text())

    def test_puzzle_text_uses_explicit_letter_tiles(self):
        graphics = (ROOT / "src" / "graphics.asm").read_text()
        expected = {
            "PuzzleModeMenuText:": "db TILE_LETTER_A + 'P' - 'A', TILE_LETTER_U\n    db TILE_LETTER_Z, TILE_LETTER_Z",
            "PuzzleSelectTitleText:": "db TILE_LETTER_A + 'P' - 'A', TILE_LETTER_U\n    db TILE_LETTER_Z, TILE_LETTER_Z",
            "PuzzleSelectHelpLine1:": "db TILE_LETTER_U, TILE_LETTER_A + 'P' - 'A', TILE_BLANK",
            "PuzzleResultGuideText:": "db TILE_LETTER_A + 'E' - 'A', TILE_LETTER_X, TILE_LETTER_A + 'T' - 'A'",
            "PuzzleResultRetryGuideText:": "db TILE_LETTER_Y, TILE_BLANK, TILE_LETTER_A + 'B' - 'A'",
        }
        for label, line in expected.items():
            start = graphics.index(label)
            match = re.search(r"\n[A-Za-z0-9_]+:\n", graphics[start + len(label) :])
            end = start + len(label) + (match.start() if match else len(graphics))
            self.assertIn(line, graphics[start:end])

        inc = (ROOT / "include" / "graphics.inc").read_text()
        self.assertIn("DEF TILE_LETTER_U     EQU TILE_LETTER_A + 20", inc)
        self.assertIn("DEF TILE_LETTER_X     EQU TILE_LETTER_U + 3", inc)
        self.assertIn("DEF TILE_LETTER_Y     EQU TILE_LETTER_U + 4", inc)
        self.assertIn("DEF TILE_LETTER_Z     EQU TILE_LETTER_U + 5", inc)

    def test_font_and_cursor_tiles_are_contiguous_and_disjoint(self):
        inc = (ROOT / "include" / "graphics.inc").read_text()
        graphics = (ROOT / "src" / "graphics.asm").read_text()
        self.assertIn("DEF FONT_UI_TILE_COUNT EQU 39", inc)
        self.assertIn("DEF TILE_LETTER_U     EQU TILE_LETTER_A + 20", inc)
        self.assertIn("DEF TILE_CURSOR_TL    EQU TILE_BLACK_RIGHT_TRIANGLE + 1", inc)
        self.assertIn("ld bc, FONT_UI_TILE_COUNT * TILE_BYTES", graphics)
        self.assertIn("ld de, $8000 + TILE_CURSOR_TL * TILE_BYTES", graphics)
        self.assertNotIn("FONT_UI_BEFORE_CURSOR_TILE_COUNT", inc + graphics)
        self.assertNotIn("FONT_UI_AFTER_CURSOR_TILE_COUNT", inc + graphics)

    def test_title_loader_ignores_converter_sheet_padding(self):
        graphics = (ROOT / "src" / "graphics.asm").read_text()
        self.assertIn("ld bc, TITLE_TILE_COUNT * TILE_BYTES", graphics)
        self.assertIn("ASSERT TitleTilesEnd - TitleTiles >= TITLE_TILE_COUNT * TILE_BYTES", graphics)
        self.assertNotIn("ld bc, TitleTilesEnd - TitleTiles", graphics)

    def test_title_bg_tiles_do_not_overlap_cursor_sprites(self):
        inc = (ROOT / "include" / "graphics.inc").read_text()
        self.assertIn("DEF TILE_CURSOR_TL    EQU TILE_BLACK_RIGHT_TRIANGLE + 1", inc)
        self.assertIn("DEF TILE_TITLE_BASE   EQU TILE_CURSOR_BR + 1", inc)
        self.assertIn("ASSERT TILE_TITLE_BASE > TILE_CURSOR_BR", inc)
        self.assertIn("ASSERT TILE_TITLE_BASE + TITLE_TILE_COUNT + 3 <= 256", inc)

    def test_puzzle_selector_hides_board_cursor(self):
        cursor = (ROOT / "src" / "cursor.asm").read_text()
        self.assertIn("call Game_IsPuzzleSelect\n    ret nz", cursor)
        self.assertIn("call Game_IsPuzzleSelect\n    jp nz, Cursor_HideSprite", cursor)


if __name__ == "__main__":
    unittest.main()
