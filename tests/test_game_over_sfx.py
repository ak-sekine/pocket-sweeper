import json
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import json_to_sfx_asm  # noqa: E402


class GameOverSfxContractTests(unittest.TestCase):
    def test_game_over_asset_is_single_noise_cue_with_heavy_decay(self):
        data = json.loads((ROOT / "assets" / "se_game_over.json").read_text(encoding="utf-8"))
        self.assertEqual(data["type"], "sfx")
        self.assertEqual(data["priority"], 5)
        events = data["patterns"]["main"]["channels"]["noise"]
        self.assertEqual(len(events), 1)
        self.assertEqual(sum(event["length"] for event in events), 55)
        self.assertEqual(data["instruments"][0]["width_mode"], "15bit")
        self.assertEqual(data["instruments"][0]["clock_shift"], 4)
        self.assertEqual(data["instruments"][0]["envelope_sweep"], 4)
        self.assertFalse(data["instruments"][0]["length_enable"])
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

    def test_sfx_stop_clears_apu_envelope_before_releasing_channel(self):
        body = (ROOT / "src" / "sound.asm").read_text(encoding="utf-8")
        section = body[body.index("Sound_StopSfx:"):body.index("Sound_UnmuteCurrentSfxChannel:")]
        self.assertIn("call Sound_SilenceCurrentSfxChannel", section)
        self.assertLess(section.index("call Sound_SilenceCurrentSfxChannel"),
                        section.index("call Sound_UnmuteCurrentSfxChannel"))
        silence = body[body.index("Sound_SilenceCurrentSfxChannel:"):body.index("Sound_UnmuteCurrentSfxChannel:")]
        self.assertIn("ldh [rAUD4ENV]", silence)

    def test_combined_sfx_table_keeps_game_over_pointer_in_table(self):
        cursor = json.loads((ROOT / "assets" / "se_cursor.json").read_text(encoding="utf-8"))
        game_over = json.loads((ROOT / "assets" / "se_game_over.json").read_text(encoding="utf-8"))
        asm = json_to_sfx_asm.render_asm_bundle([(cursor, "cursor"), (game_over, "game_over")])
        self.assertLess(asm.index("dw SfxCursor"), asm.index("SECTION \"SfxCursor Data\""))
        self.assertLess(asm.index("dw SfxGameOver"), asm.index("SECTION \"SfxCursor Data\""))
        self.assertIn("DEF SFX_GAME_OVER EQU 1", asm)


if __name__ == "__main__":
    unittest.main()
