import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Issue40RuntimeSfxTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = (ROOT / "src" / "game.asm").read_text(encoding="utf-8")
        cls.sfx = (ROOT / "obj" / "se_cursor_sfx.asm").read_text(encoding="utf-8")

    def test_candidate_ids_and_priorities_are_exported(self):
        for name, priority in (("DECISION", 2), ("CANCEL", 2), ("OPEN", 3), ("FLAG_ON", 3), ("FLAG_OFF", 3)):
            self.assertIn(f"DEF SFX_{name} EQU", self.sfx)
            self.assertIn(f"db 3, {priority}", self.sfx)

    def test_game_events_call_only_after_valid_operations(self):
        title = self.game.split(".checkTitleConfirm:", 1)[1].split(".checkEnded:", 1)[0]
        self.assertIn("ld a, SFX_DECISION", title)
        difficulty = self.game.split("Game_HandleDifficultySelectInput:", 1)[1].split("Game_HandlePauseInput:", 1)[0]
        self.assertIn("ld a, SFX_CANCEL", difficulty)
        self.assertIn("ld a, SFX_DECISION", difficulty)
        opening = self.game.split("Game_OpenWorkIndex:", 1)[1].split("Game_ProcessOpenQueue:", 1)[0]
        self.assertIn("bit CELL_MINE_BIT, a\n    jp nz, Game_TriggerGameOver\n\n    ld a, SFX_OPEN", opening)
        neighbor = self.game.split("Game_TryOpenNeighbor:", 1)[1].split("Game_ToggleCursorFlag:", 1)[0]
        self.assertNotIn("SFX_OPEN", neighbor)
        flags = self.game.split("Game_ToggleCursorFlag:", 1)[1].split("Game_TriggerGameOver:", 1)[0]
        self.assertIn("SFX_FLAG_ON", flags)
        self.assertIn("SFX_FLAG_OFF", flags)


if __name__ == "__main__":
    unittest.main()
