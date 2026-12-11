import unittest
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Issue40RuntimeSfxTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = (ROOT / "src" / "game.asm").read_text(encoding="utf-8")

    def test_candidate_ids_and_priorities_are_exported(self):
        assets = [
            "se_cursor.json", "se_game_over.json", "se_decision.json",
            "se_cancel.json", "se_open.json", "se_flag_on.json", "se_flag_off.json",
        ]
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "trial_sfx.asm"
            subprocess.run(
                ["python3", "tools/json_to_sfx_asm.py", *(f"assets/{name}" for name in assets), str(output)],
                cwd=ROOT, check=True, capture_output=True, text=True,
            )
            sfx = output.read_text(encoding="utf-8")
        for name, priority in (("DECISION", 2), ("CANCEL", 2), ("OPEN", 3), ("FLAG_ON", 3), ("FLAG_OFF", 3)):
            self.assertIn(f"DEF SFX_{name} EQU", sfx)
            self.assertIn(f"db 3, {priority}", sfx)

    def test_game_events_call_only_after_valid_operations(self):
        title = self.game.split(".checkTitleConfirm:", 1)[1].split(".checkEnded:", 1)[0]
        self.assertIn("ld a, SFX_DECISION", title)
        difficulty = self.game.split("Game_HandleDifficultySelectInput:", 1)[1].split("Game_HandlePauseInput:", 1)[0]
        self.assertIn("ld a, SFX_CANCEL", difficulty)
        start = self.game.split("Game_StartFromDifficultySelect:", 1)[1].split("Game_ReturnToTitleFromDifficultySelect:", 1)[0]
        self.assertIn("ld a, SFX_DECISION", start)
        opening = self.game.split("Game_OpenWorkIndex:", 1)[1].split("Game_ProcessOpenQueue:", 1)[0]
        self.assertIn("bit CELL_MINE_BIT, a\n    jp nz, Game_TriggerGameOver\n\n    ld a, SFX_OPEN", opening)
        neighbor = self.game.split("Game_TryOpenNeighbor:", 1)[1].split("Game_ToggleCursorFlag:", 1)[0]
        self.assertNotIn("SFX_OPEN", neighbor)
        flags = self.game.split("Game_ToggleCursorFlag:", 1)[1].split("Game_TriggerGameOver:", 1)[0]
        self.assertIn("SFX_FLAG_ON", flags)
        self.assertIn("SFX_FLAG_OFF", flags)

    def test_bgm_reinitialization_precedes_decision_sfx(self):
        for label, bgm in (("Game_StartFromDifficultySelect:", "Sound_PlayTestBgm"),
                           ("Game_RestartFromPause:", "Sound_PlayTestBgm"),
                           ("Game_ReturnToTitleFromPause:", "Sound_PlayTitleBgm"),
                           ("Game_ReturnToTitleAfterEnd:", "Sound_PlayTitleBgm")):
            section = self.game.split(label, 1)[1].split("\nGame_", 1)[0]
            self.assertLess(section.index(f"call {bgm}"), section.index("ld a, SFX_DECISION"))

    def test_fixed_puzzle_restart_starts_bgm_once_before_decision_sfx(self):
        restart = self.game.split("Game_RestartPuzzleFromPause:", 1)[1].split("\nGame_", 1)[0]
        start = self.game.split("Game_StartPuzzle:", 1)[1].split("\nGame_", 1)[0]
        self.assertEqual(start.count("call Sound_PlayTestBgm"), 1)
        self.assertEqual(restart.count("call Game_StartPuzzle"), 1)
        self.assertNotIn("call Sound_PlayTestBgm", restart)
        self.assertLess(restart.index("call Sound_StopBgm"), restart.index("call Game_StartPuzzle"))
        self.assertLess(restart.index("call Game_StartPuzzle"), restart.index("ld a, SFX_DECISION"))
        self.assertLess(restart.index("ld a, SFX_DECISION"), restart.index("call Sound_PlaySfx"))

    def test_ended_start_does_not_preplay_decision_sfx(self):
        ended = self.game.split(".checkEnded:", 1)[1].split(".handlePlaying:", 1)[0]
        self.assertNotIn("SFX_DECISION", ended)


if __name__ == "__main__":
    unittest.main()
