import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ClearBgmTests(unittest.TestCase):
    def test_approved_aida_two_voice_phrase_is_preserved(self):
        data = json.loads((ROOT / "assets" / "bgm_clear.json").read_text())
        self.assertEqual(data["version"], 2)
        self.assertEqual(data["tempo"], 3)
        self.assertEqual(data["instruments"][0]["initial_volume"], 10)
        self.assertEqual(data["instruments"][0]["envelope_sweep"], 2)
        self.assertEqual(data["instruments"][1]["initial_volume"], 8)
        self.assertEqual(data["instruments"][1]["envelope_sweep"], 2)
        self.assertEqual(data["loop"], {"mode": "none"})
        self.assertEqual(data["order"], {
            "pulse1": ["clear"], "pulse2": ["clear"],
            "wave": ["clear"], "noise": ["clear"],
        })
        lead = data["patterns"]["pulse1"]["clear"]
        bass = data["patterns"]["pulse2"]["clear"]
        self.assertEqual([(e["note"], e["length"]) for e in lead if e["note"] != "rest"], [
            ("A#4", 3), ("D#4", 3), ("A#4", 3), ("C5", 5),
            ("C5", 5), ("C5", 4), ("C5", 3), ("C#5", 3),
            ("G#4", 4), ("C5", 19),
        ])
        self.assertEqual([(e["note"], e["length"]) for e in bass if e["note"] != "rest"], [
            ("D#3", 8), ("G#3", 4), ("G#3", 4),
            ("G#3", 4), ("D#3", 8), ("G#3", 18),
        ])
        self.assertEqual(sum(e["length"] for e in lead), 56)
        self.assertEqual(sum(e["length"] for e in bass), 56)

    def test_clear_stops_game_bgm_before_playing_jingle(self):
        game = (ROOT / "src" / "game.asm").read_text()
        body = game.split("Game_TriggerClear:", 1)[1].split("Game_RestartAfterEnd:", 1)[0]
        self.assertIn("call Sound_StopBgm\n    call Sound_PlayClearBgm", body)


if __name__ == "__main__":
    unittest.main()
