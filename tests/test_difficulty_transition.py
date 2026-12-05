import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class DifficultyTransitionTests(unittest.TestCase):
    def setUp(self):
        self.game = (ROOT / "src" / "game.asm").read_text(encoding="utf-8")
        self.graphics = (ROOT / "src" / "graphics.asm").read_text(encoding="utf-8")

    def test_difficulty_map_is_staged_before_switch(self):
        self.assertIn("DEF DIFFICULTY_STAGE_DONE EQU 18", (ROOT / "include" / "graphics.inc").read_text())
        self.assertIn("call Graphics_StageDifficultySelect", self.game)
        stage = self.graphics.split("Graphics_StageDifficultySelect::", 1)[1].split("Graphics_DisableLCD::", 1)[0]
        self.assertIn("ld c, 20", stage)
        self.assertIn("or LCDCF_BG9C00", stage)
        self.assertLess(stage.index("DrawDifficultySelectScreenAlt"), stage.index("or LCDCF_BG9C00"))

    def test_staging_uses_16_bit_row_offsets(self):
        stage = self.graphics.split("Graphics_StageDifficultySelect::", 1)[1].split("Graphics_DisableLCD::", 1)[0]
        self.assertIn("rept 5", stage)
        self.assertIn("add hl, hl", stage)
        self.assertIn("ld de, BG_MAP_ALT", stage)
        self.assertNotIn("ld h, HIGH(BG_MAP_ALT)", stage)

    def test_input_is_held_until_staging_finishes(self):
        handle = self.game.split("Game_HandleInput::", 1)[1].split(".checkTitle:", 1)[0]
        self.assertIn("cp DIFFICULTY_STAGE_DONE", handle)
        self.assertIn("ret nz", handle)

    def test_difficulty_cursor_follows_selected_map(self):
        cursor = self.game.split("Game_GetDifficultyCursorAddress:", 1)[1]
        self.assertIn("bit 3, a", cursor)
        self.assertIn("BG_MAP_ALT + DIFFICULTY_EASY_Y", cursor)
        self.assertIn("BG_MAP_ALT + DIFFICULTY_NORMAL_Y", cursor)
        self.assertIn("BG_MAP_ALT + DIFFICULTY_HARD_Y", cursor)

    def test_play_and_title_restore_primary_map(self):
        self.assertIn("and ~LCDCF_BG9C00", self.graphics.split("Graphics_ResetPlayfieldLCDOff::", 1)[1].split("Graphics_DrawTitleScreen::", 1)[0])
        self.assertIn("and ~LCDCF_BG9C00", self.graphics.split("Graphics_DrawTitleScreen::", 1)[1].split("Graphics_UpdateTitleCursor::", 1)[0])

    def test_playfield_start_is_staged_in_primary_map(self):
        self.assertIn("DEF PLAYFIELD_STAGE_DONE EQU $FF", (ROOT / "include" / "graphics.inc").read_text())
        stage = self.graphics.split("Graphics_StagePlayfield::", 1)[1].split("Graphics_DisableLCD::", 1)[0]
        self.assertIn("ld de, BG_MAP", stage)
        self.assertIn("call DrawStatusBar", stage)
        self.assertNotIn("call DrawClosedBoard", stage)
        self.assertIn("wGamePlayfieldBoardRow", stage)
        self.assertIn("call DrawBoardFrame", stage)
        self.assertIn(".boardOffsetDone", stage)
        self.assertIn("and ~LCDCF_BG9C00", stage)
        self.assertIn("wGamePlayfieldStageRow", self.game)

    def test_start_input_and_cursor_are_gated_during_playfield_stage(self):
        handle = self.game.split("Game_HandleInput::", 1)[1].split(".checkTitle:", 1)[0]
        self.assertIn("wGamePlayfieldStageRow", handle)
        cursor = (ROOT / "src" / "cursor.asm").read_text(encoding="utf-8")
        sprite = cursor.split("Cursor_UpdateSprite::", 1)[1]
        self.assertIn("wGamePlayfieldStageRow", sprite)
        self.assertIn("Cursor_HideSprite", sprite)

    def test_pause_uses_hidden_map_and_resume_only_switches_map(self):
        self.assertIn("DEF PAUSE_STAGE_DONE EQU $FF", (ROOT / "include" / "graphics.inc").read_text())
        graphics = self.graphics.split("Graphics_StagePause::", 1)[1].split("Graphics_DisableLCD::", 1)[0]
        self.assertIn("BG_MAP", graphics)
        self.assertIn("BG_MAP_ALT", graphics)
        self.assertIn("call Game_DrawPauseFrameAlt", graphics)
        self.assertIn("call Game_DrawPauseResumeAlt", graphics)
        self.assertIn("or LCDCF_BG9C00", graphics)
        self.assertIn("Graphics_ShowPlayfieldMap", self.game)
        self.assertIn("Game_DrawPauseMenuAlt::", self.game)


if __name__ == "__main__":
    unittest.main()
