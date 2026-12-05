import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SolaceTitleTransitionTests(unittest.TestCase):
    def test_difficulty_select_preserves_title_bgm(self):
        game = (ROOT / "src" / "game.asm").read_text(encoding="utf-8")
        main = (ROOT / "src" / "main.asm").read_text(encoding="utf-8")

        enter = game.split("Game_EnterDifficultySelectFromTitle:", 1)[1].split(
            "Game_StartFromDifficultySelect:", 1
        )[0]
        back = game.split("Game_ReturnToTitleFromDifficultySelect:", 1)[1].split(
            "Game_ApplyCurrentDifficultySettings:", 1
        )[0]
        self.assertNotIn("Sound_StopBgm", enter)
        self.assertNotIn("Sound_PlayTitleBgm", enter)
        self.assertNotIn("Sound_StopBgm", back)
        self.assertNotIn("Sound_PlayTitleBgm", back)

        self.assertIn("call Game_InitTitle", main)
        self.assertIn("call Sound_PlayTitleBgm", main)
        self.assertLess(main.index("call Game_InitTitle"), main.index("call Sound_PlayTitleBgm"))
        self.assertIn("call Sound_PlayTestBgm", game.split("Game_StartFromDifficultySelect:", 1)[1])

    def test_actual_title_returns_restart_title_bgm(self):
        game = (ROOT / "src" / "game.asm").read_text(encoding="utf-8")
        for label in ("Game_ReturnToTitleAfterEnd:", "Game_ReturnToTitleFromPause:"):
            body = game.split(label, 1)[1].split("\n\n", 1)[0]
            self.assertIn("call Game_InitTitle", body)
            self.assertIn("call Sound_PlayTitleBgm", body)


if __name__ == "__main__":
    unittest.main()
