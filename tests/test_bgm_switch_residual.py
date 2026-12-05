import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class BgmSwitchResidualTests(unittest.TestCase):
    def test_song_starts_silence_previous_bgm_before_driver_init(self):
        sound = (ROOT / "src" / "sound.asm").read_text(encoding="utf-8")
        for label, descriptor in (
            ("Sound_PlayTestBgm::", "TestBgm"),
            ("Sound_PlayTitleBgm::", "bgm_title"),
            ("Sound_PlayClearBgm::", "bgm_clear"),
        ):
            body = sound.split(label, 1)[1].split("ret", 1)[0]
            self.assertIn("call Sound_StopBgm", body)
            self.assertLess(body.index("call Sound_StopBgm"), body.index("call hUGE_init_v2"))
            self.assertIn(f"ld hl, {descriptor}", body)

    def test_clear_stops_play_bgm_and_starts_one_shot_clear_song(self):
        game = (ROOT / "src" / "game.asm").read_text(encoding="utf-8")
        body = game.split("Game_TriggerClear:", 1)[1].split("Game_RestartAfterEnd:", 1)[0]
        self.assertIn("call Sound_StopBgm\n    call Sound_PlayClearBgm", body)

    def test_difficulty_selection_does_not_restart_title_song(self):
        game = (ROOT / "src" / "game.asm").read_text(encoding="utf-8")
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


if __name__ == "__main__":
    unittest.main()
