import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import json_to_sfx_asm  # noqa: E402


class Issue40SfxCandidateTests(unittest.TestCase):
    CANDIDATES = {
        "se_decision.json": ("decision", 2),
        "se_cancel.json": ("cancel", 2),
        "se_open.json": ("open", 3),
        "se_flag_on.json": ("flag_on", 3),
        "se_flag_off.json": ("flag_off", 3),
    }

    def test_candidates_are_single_noise_cues(self):
        for filename, (label, priority) in self.CANDIDATES.items():
            with self.subTest(filename=filename):
                data = json.loads((ROOT / "assets" / filename).read_text(encoding="utf-8"))
                self.assertEqual(data["version"], 1)
                self.assertEqual(data["type"], "sfx")
                self.assertEqual(data["priority"], priority)
                self.assertEqual(data["order"], ["main"])
                channels = data["patterns"]["main"]["channels"]
                self.assertEqual(channels["pulse1"], [])
                self.assertEqual(channels["pulse2"], [])
                self.assertEqual(channels["wave"], [])
                self.assertEqual(len(channels["noise"]), 1)
                self.assertEqual(json_to_sfx_asm.active_channel(data), "noise")
                asm = json_to_sfx_asm.render_asm(data, label)
                self.assertIn(f"Sfx{''.join(part.title() for part in label.split('_'))}", asm)


if __name__ == "__main__":
    unittest.main()
