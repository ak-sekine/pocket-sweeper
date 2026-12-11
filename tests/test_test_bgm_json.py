import copy
import json
import unittest
from pathlib import Path

from tools.json_to_test_bgm_asm import render

ROOT = Path(__file__).resolve().parents[1]


class TestTestBgmJson(unittest.TestCase):
    def setUp(self):
        self.song = json.loads((ROOT / "assets/bgm_test.json").read_text(encoding="utf-8"))

    def test_checked_in_song_renders_deterministically(self):
        output = render(self.song)
        self.assertEqual(output, render(self.song))
        self.assertIn("TestBgm::", output)
        self.assertEqual(sum(line.startswith(" dn ") for line in output.splitlines()),
                         64 * len(self.song["patterns"]))

    def test_note_instrument_and_effect_edits_are_not_discarded(self):
        edited = copy.deepcopy(self.song)
        edited["patterns"][0][0] = ["A_4", 1, 0xC08]
        output = render(edited)
        self.assertIn("TestBgm_P0:\n dn A_4,1,$C08\n", output)
        self.assertNotEqual(output, render(self.song))

    def test_invalid_pattern_reference_is_rejected(self):
        self.song["orders"][0][0] = len(self.song["patterns"])
        with self.assertRaisesRegex(ValueError, "pattern reference"):
            render(self.song)

    def test_invalid_effect_and_incomplete_pattern_are_rejected(self):
        edited = copy.deepcopy(self.song)
        edited["patterns"][0][0][2] = 0x1000
        with self.assertRaisesRegex(ValueError, "invalid cell"):
            render(edited)
        self.song["patterns"][0].pop()
        with self.assertRaisesRegex(ValueError, "64 rows"):
            render(self.song)
