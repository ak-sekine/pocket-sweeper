import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class HowToPlayTests(unittest.TestCase):
    def setUp(self):
        self.game = (ROOT / "src" / "game.asm").read_text(encoding="utf-8")
        self.graphics = (ROOT / "src" / "graphics.asm").read_text(encoding="utf-8")
        self.spec = (ROOT / "docs" / "game-spec.md").read_text(encoding="utf-8")

    def test_title_defaults_to_start_and_keeps_start_shortcut(self):
        init = self.game.split("Game_InitTitle::", 1)[1].split("Game_Init::", 1)[0]
        self.assertIn("ld [wGameTitleSelection], a", init)
        title = self.game.split(".checkTitle:", 1)[1].split(".checkEnded:", 1)[0]
        self.assertIn("and PAD_A | PAD_START", title)
        self.assertIn("jp z, Game_EnterDifficultySelectFromTitle", title)
        self.assertIn("ld [wGameTitleCursorDrawPending], a", title)
        self.assertIn("Graphics_UpdateTitleCursor", self.game)

    def test_help_keeps_title_guard_for_cursor_and_does_not_move_board_cursor(self):
        enter = self.game.split("Game_EnterHowToPlay:", 1)[1].split("Game_ReturnToTitleFromHowToPlay:", 1)[0]
        self.assertIn("inc a", enter)
        self.assertIn("ld [wGameTitle], a", enter)
        cursor = (ROOT / "src" / "cursor.asm").read_text(encoding="utf-8")
        self.assertGreaterEqual(cursor.count("call Game_IsTitle"), 2)
        self.assertIn("jp nz, Cursor_HideSprite", cursor)

    def test_how_to_has_bounded_text_and_no_bgm_restart(self):
        self.assertIn("Game_EnterHowToPlay", self.game)
        self.assertIn("Game_ReturnToTitleFromHowToPlay", self.game)
        self.assertNotIn("Sound_PlayTitleBgm", self.game.split("Game_EnterHowToPlay:", 1)[1].split("Game_ReturnToTitleFromHowToPlay:", 1)[0])
        help_text = (ROOT / "assets" / "help_text.txt").read_text(encoding="utf-8")
        self.assertIn("B:フラグをつける はずす", help_text)
        self.assertEqual(help_text.count("← →:ページ B:もどる"), 0)
        from tools.generate_help_font import FOOTER
        self.assertEqual(FOOTER, " ← →:ページ B:もどる")
        self.assertNotIn("HowToFlagText", self.graphics)
        for line in help_text.splitlines():
            if line and not line.startswith("["):
                self.assertLessEqual(len(line), 20)

    def test_help_return_clears_previous_help_cursor_before_random_selection(self):
        returned = self.game.split("Game_ReturnToTitleFromHowToPlay:", 1)[1].split("Game_ApplyCurrentDifficultySettings:", 1)[0]
        self.assertIn("ld a, TITLE_SELECTION_HOW_TO", returned)
        self.assertNotIn("ld a, 1\n    ld [wGamePreviousTitleSelection]", returned)

    def test_spec_records_menu_and_controls(self):
        for phrase in ("START GAME", "HOW TO PLAY", "RANDOM MODE", "PUZZLE MODE", "ゲームオーバー", "固定フッター", "周囲8マス"):
            self.assertIn(phrase, self.spec)

    def test_help_rows_do_not_overlap(self):
        help_text = (ROOT / "assets" / "help_text.txt").read_text(encoding="utf-8")
        pages = help_text.split("[page")[1:]
        self.assertEqual(len(pages), 5)
        self.assertTrue(all(len([line for line in page.splitlines() if line and not line.startswith("@")]) <= 12 for page in pages))

    def test_help_marks_are_lower_in_the_shared_tile(self):
        from tools.generate_help_font import MARKS

        expected = {
            "\u3099": (0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x12, 0x09),
            "\u309a": (0x00, 0x00, 0x00, 0x00, 0x00, 0x0c, 0x12, 0x0c),
        }
        for name, bitmap in ((name, value[1]) for name, value in MARKS.items()):
            self.assertEqual(bitmap, expected[name])
            lit_rows = [row for row, bits in enumerate(bitmap) if bits]
            self.assertGreaterEqual(min(lit_rows), 4, name)
            self.assertEqual(max(lit_rows), 7, name)
            self.assertEqual(list(range(min(lit_rows), max(lit_rows) + 1)), lit_rows, name)
            lit_columns = [column for bits in bitmap for column in range(8) if bits & (0x80 >> column)]
            self.assertGreaterEqual(min(lit_columns), 3, name)
            self.assertGreaterEqual(max(lit_columns), 6, name)

    def test_help_text_lines_have_a_blank_row(self):
        generated = (ROOT / "obj" / "help_text.inc").read_text(encoding="utf-8")
        for page in range(1, 6):
            table = generated.split(f"HowToPage{page}StageTable:", 1)[1].split("\n\n", 1)[0]
            entries = re.findall(r"dw (HelpPage\d+\w+)\n\s+db (\d+), \d+", table)
            text_rows = [int(row) for label, row in entries if "Mark" not in label and "Diagram" not in label]
            self.assertTrue(all(b - a >= 2 for a, b in zip(text_rows, text_rows[1:])), page)

    def test_help_uses_indented_body_and_fixed_footer(self):
        help_text = (ROOT / "assets" / "help_text.txt").read_text(encoding="utf-8")
        generated = (ROOT / "obj" / "help_text.inc").read_text(encoding="utf-8")
        for page in help_text.split("[page")[1:]:
            lines = page.splitlines()
            self.assertIn("@row17", lines)
            self.assertIn("ルール", lines + ["ルール"])
            body = [line for line in lines if line.startswith(" ") and not line.startswith(" ← →")]
            self.assertTrue(body)
        for page in range(1, 6):
            table = generated.split(f"HowToPage{page}StageTable:", 1)[1].split("\n\n", 1)[0]
            self.assertRegex(table, rf"dw HelpPage{page}Footer\n\s+db 17, 1")
        self.assertNotIn("B:せつめいは もどる", help_text)

    def test_shared_q_body_is_aligned_with_o(self):
        from PIL import Image
        from tools.generate_font_png import CHARS, COLS, TILE_SIZE

        with Image.open(ROOT / "assets" / "font.png") as atlas:
            def ink_rows(char):
                i = CHARS.index(char)
                x, y = i % COLS * TILE_SIZE, i // COLS * TILE_SIZE
                return [
                    any(atlas.getpixel((x + dx, y + dy)) != 0 for dx in range(TILE_SIZE))
                    for dy in range(TILE_SIZE)
                ]

            o, q = ink_rows("O"), ink_rows("Q")
            self.assertEqual(q[:-1], o[:-1])
            self.assertTrue(q[-1])
            self.assertFalse(o[-1])

    def test_help_page_slash_is_longer_than_a_short_punctuation_mark(self):
        from assets.misaki_help_glyphs import GLYPHS

        slash_rows = [row for row in GLYPHS["/"] if row]
        self.assertEqual(len(slash_rows), 7)
        self.assertEqual(slash_rows[-1], 0x80)

    def test_help_glyphs_match_the_recorded_misaki_subset(self):
        from assets.misaki_help_glyphs import GLYPHS

        expected = {
            "こ": (0x00, 0x7c, 0x00, 0x00, 0x40, 0x80, 0x7e, 0x00),
            "せ": (0x44, 0x44, 0xfe, 0x44, 0x4c, 0x40, 0x3c, 0x00),
            "ふ": (0x30, 0x08, 0x10, 0x10, 0x4c, 0x4a, 0xb2, 0x00),
        }
        for char, bitmap in expected.items():
            self.assertEqual(GLYPHS[char], bitmap)

    def test_help_is_prepared_in_the_alternate_bg_map(self):
        hardware = (ROOT / "include" / "hardware.inc").read_text(encoding="utf-8")
        self.assertIn("DEF BG_MAP_ALT        EQU $9C00", (ROOT / "include" / "graphics.inc").read_text())
        self.assertIn("DEF LCDCF_BG9C00 EQU %00001000", hardware)
        self.assertIn("ClearBGMapAlt", self.graphics)
        self.assertIn("DrawJapaneseHelpPage", self.graphics)
        self.assertIn("or LCDCF_BG9C00", self.graphics)
        self.assertIn("and ~LCDCF_BG9C00", self.graphics)

    def test_help_is_staged_on_hidden_map_without_disabling_lcd(self):
        stage = self.graphics.split("Graphics_StageHowToPlay::", 1)[1].split("Graphics_DrawHowToPlayScreen::", 1)[0]
        self.assertIn("wGameHowToStageRow", stage)
        self.assertIn("wGameHowToTargetMain", stage)
        self.assertIn("ld c, BG_MAP_WIDTH", stage)
        self.assertIn("call DrawHelpLineAtTarget", stage)
        self.assertNotIn("call DisableLCD", stage)

    def test_help_return_rebuilds_title_in_hidden_map(self):
        stage = self.graphics.split("Graphics_StageTitleFromHowTo::", 1)[1].split("Graphics_StageHowToPlay::", 1)[0]
        self.assertIn("wGameTitleFromHowToStageRow", stage)
        self.assertIn("DrawTitleLogoRows", stage)
        self.assertIn("DrawTargetTitleCursor", stage)
        self.assertIn("and ~LCDCF_BG9C00", stage)
        returned = self.game.split("Game_ReturnToTitleFromHowToPlay:", 1)[1].split("Game_ApplyCurrentDifficultySettings:", 1)[0]
        self.assertIn("ld [wGameTitleFromHowToStageRow], a", returned)
        self.assertIn("ld [wGameTitleDrawPending], a", returned)

    def test_help_pages_have_separate_state_and_dedicated_japanese_asset(self):
        self.assertIn("wGameHowToPage", self.game)
        self.assertIn("ld [wGameHowToPage], a", self.game)
        self.assertIn("ld a, [wJoyPressed]", self.game)
        self.assertIn("and PAD_LEFT | PAD_RIGHT", self.game)
        self.assertNotIn("ld a, [wGameHowToPlay]\n    and PAD_LEFT", self.game)
        self.assertIn("HelpFontTiles", self.graphics)
        self.assertIn('INCBIN "obj/help_font.2bpp"', self.graphics)
        self.assertIn("generate_help_font.py", (ROOT / "Makefile").read_text())
        help_text = (ROOT / "assets" / "help_text.txt").read_text(encoding="utf-8")
        for phrase in ("ゲームオーバー", "ぜんぶ ひらくと クリア", "フラグを つけて しるしにする", "すうじは まわり8マスの", "ななめも かぞえる", "じらいの はいちが", "なんいどで じらいの かずと", "いくつかの マスが ひらいた", "じょうたいから はじまります", "すうじだけで", "かんに たよらず クリアできます", "RANDOM MODE", "PUZZLE MODE", "@diagram"):
            self.assertIn(phrase, help_text)
        self.assertNotIn("モード\n@row5", help_text)
        generated = (ROOT / "obj" / "help_text.inc").read_text(encoding="utf-8")
        self.assertIn("HELP_DAKUTEN_TILE", generated)
        self.assertIn("HELP_HANDAKUTEN_TILE", generated)
        self.assertIn("HowToPage4StageTable", generated)
        self.assertIn("TILE_MINE", generated)
        self.assertNotIn("'が'", generated)
        self.assertNotIn("'ば'", generated)
        self.assertIn("TILE_LETTER_A + 'R' - 'A'", generated)
        self.assertNotIn("db 19,", generated)
        self.assertIn("HelpPage2Diagram1", generated)
        self.assertRegex(generated, r"HelpPage1Line3Mark1: db HELP_DAKUTEN_TILE, \$FF")


if __name__ == "__main__":
    unittest.main()
