import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.generate_puzzles import MIN_SIMILARITY_DISTANCE, canonical, canonical_mines, symmetry_distance
from tools.puzzle_tools import check_all, load_json, pack, unpack, validate_data


class PuzzleDeckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.path = ROOT / "assets" / "puzzles.json"
        cls.data = load_json(cls.path)
        cls.puzzles = validate_data(cls.data)

    def test_strict_deck_layers_and_opening_distribution(self):
        self.assertEqual(len(self.puzzles), 15)
        for puzzle in self.puzzles:
            ratio = len(puzzle["initially_open"]) / (puzzle["width"] ** 2)
            if puzzle["id"] > 5:
                self.assertLessEqual(ratio, 0.55)
        for start in (0, 3, 6, 9, 12):
            self.assertEqual({p["width"] for p in self.puzzles[start:start + 3]}, {8, 9, 10})

    def test_solver_and_symmetry_selection(self):
        ok, reports = check_all(self.puzzles, 100000, 1000000)
        self.assertTrue(all(r["status"] == "pass" for r in reports))
        self.assertEqual([r["id"] for r in reports], list(range(1, 16)))
        self.assertEqual(len({canonical(p) for p in self.puzzles}), 15)
        self.assertEqual(len({canonical_mines(p) for p in self.puzzles}), 15)
        distances = [symmetry_distance(left, right) for i, left in enumerate(self.puzzles)
                     for right in self.puzzles[i + 1:] if left["width"] == right["width"]]
        self.assertGreaterEqual(min(distances), MIN_SIMILARITY_DISTANCE)
        self.assertTrue(any(reports[i]["relative_score"] < reports[i + 1]["relative_score"] for i in range(11)))

    def test_binary_round_trip(self):
        blob = pack(self.puzzles)
        self.assertEqual(unpack(blob), self.data)
        self.assertEqual(pack(validate_data(unpack(blob))), blob)


if __name__ == "__main__":
    unittest.main()
