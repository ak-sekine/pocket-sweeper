import json
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
NAMES = {name: index for index, name in enumerate(("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"))}


def midi(note: str) -> int:
    name = note[:-1] if len(note) == 2 else note[:-1]
    octave = int(note[-1])
    return (octave + 1) * 12 + NAMES[name]


def events(cells: list[dict]) -> list[tuple[int, int, int]]:
    row = 0
    result = []
    for cell in cells:
        length = cell["length"]
        note = cell["note"]
        if note not in ("rest", "hold"):
            result.append((row, row + length, midi(note)))
        row += length
    return result, row


class SolaceTitleBgmTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = json.loads((ROOT / "tests/fixtures/solace_title_source.json").read_text())
        cls.song = json.loads((ROOT / "assets/bgm_title.json").read_text())

    def test_intro_and_loop_preserve_both_voice_boundaries(self):
        for channel, source_key, instrument in (("pulse1", "p1", 1), ("pulse2", "p2", 2)):
            intro, intro_rows = events(self.song["patterns"][channel]["intro"])
            loop, loop_rows = events(self.song["patterns"][channel]["loop"])
            expected_intro = [tuple(event) for event in self.source[source_key] if event[0] < 32]
            expected_loop = [(start - 32, end - 32, pitch + (12 if instrument == 2 and pitch == 47 else 0))
                             for start, end, pitch in self.source[source_key] if start >= 32]
            self.assertEqual(intro_rows, 32)
            self.assertEqual(loop_rows, 64)
            self.assertEqual(intro, expected_intro)
            self.assertEqual(loop, expected_loop)

    def test_only_b2_is_transposed_and_loop_jump_is_fail_closed(self):
        p2 = self.source["p2"]
        generated = [event for event in self.song["patterns"]["pulse2"]["loop"] if event["note"] not in ("rest", "hold")]
        self.assertEqual(sum(1 for _, _, pitch in p2 if pitch == 47), 5)
        self.assertEqual(generated[0]["note"], "B3")
        asm = (ROOT / "obj/bgm_title.asm").read_text()
        self.assertEqual(asm.count("$B02"), 2)
        p0 = asm.split("bgm_title_P0:\n", 1)[1].split("\nbgm_title_P1:", 1)[0].splitlines()
        self.assertEqual(p0[31].strip(), "dn ___,0,$B02")
