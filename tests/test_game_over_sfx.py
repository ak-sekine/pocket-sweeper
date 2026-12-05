import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class GameOverSfxContractTests(unittest.TestCase):
    def test_game_over_asset_is_single_noise_cue_with_short_decay(self):
        data = json.loads((ROOT / "assets" / "se_game_over.json").read_text(encoding="utf-8"))
        self.assertEqual(data["type"], "sfx")
        self.assertEqual(data["priority"], 5)
        events = data["patterns"]["main"]["channels"]["noise"]
        self.assertEqual(len(events), 2)
        self.assertEqual(sum(event["length"] for event in events), 18)
        self.assertEqual(data["patterns"]["main"]["channels"]["pulse1"], [])
        self.assertEqual(data["patterns"]["main"]["channels"]["pulse2"], [])
        self.assertEqual(data["patterns"]["main"]["channels"]["wave"], [])

    def test_game_over_stops_bgm_before_starting_sfx_once(self):
        body = (ROOT / "src" / "game.asm").read_text(encoding="utf-8")
        section = body[body.index("Game_TriggerGameOver:"):body.index("Game_IsOver::")]
        self.assertEqual(section.count("call Sound_StopBgm"), 1)
        self.assertEqual(section.count("call Sound_PlaySfx"), 1)
        self.assertLess(section.index("call Sound_StopBgm"), section.index("call Sound_PlaySfx"))
        self.assertIn("ld a, SFX_GAME_OVER", section)


if __name__ == "__main__":
    unittest.main()
