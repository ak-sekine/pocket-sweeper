import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.generate_puzzles import MIN_SIMILARITY_DISTANCE, canonical, canonical_mines, symmetry_distance
from tools.puzzle_tools import check_all, evaluate, load_json, pack, unpack, validate_data
from tools import puzzle_difficulty_pilot


class PuzzleDeckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.path = ROOT / "assets" / "puzzles.json"
        cls.data = load_json(cls.path)
        cls.puzzles = validate_data(cls.data)

    def test_strict_deck_layers_and_opening_distribution(self):
        self.assertEqual(len(self.puzzles), 50)
        for puzzle in self.puzzles:
            ratio = len(puzzle["initially_open"]) / (puzzle["width"] ** 2)
            if puzzle["id"] > 5:
                self.assertLessEqual(ratio, 0.55)
        for start in range(0, 50, 10):
            sizes = [p["width"] for p in self.puzzles[start:start + 10]]
            self.assertEqual(sizes.count(8), 2)
            self.assertEqual(sizes.count(9), 4)
            self.assertEqual(sizes.count(10), 4)

    def test_solver_and_symmetry_selection(self):
        ok, reports = check_all(self.puzzles, 100000, 1000000, require_non_decreasing=False)
        self.assertTrue(all(r["status"] == "pass" for r in reports))
        self.assertEqual([r["id"] for r in reports], list(range(1, 51)))
        self.assertEqual(len({canonical(p) for p in self.puzzles}), 50)
        self.assertEqual(len({canonical_mines(p) for p in self.puzzles}), 50)
        distances = [symmetry_distance(left, right) for i, left in enumerate(self.puzzles)
                     for right in self.puzzles[i + 1:] if left["width"] == right["width"]]
        self.assertGreaterEqual(min(distances), MIN_SIMILARITY_DISTANCE)
        self.assertTrue(any(reports[i]["relative_score"] < reports[i + 1]["relative_score"] for i in range(11)))

    def test_binary_round_trip(self):
        blob = pack(self.puzzles)
        self.assertEqual(unpack(blob), self.data)
        self.assertEqual(pack(validate_data(unpack(blob))), blob)

    def test_rule_derived_difficulty_order_and_negative_swap(self):
        deck = []
        for puzzle in self.puzzles:
            item = dict(puzzle)
            item["mine_count"] = len(item["mines"])
            deck.append(item)
        ranks = puzzle_difficulty_pilot.validate_production_deck(deck)
        self.assertEqual(ranks, ["intro"] * 10 + ["beginner"] * 10 +
                         ["intermediate"] * 10 + ["advanced"] * 10 + ["expert"] * 10)
        swapped = list(deck)
        swapped[0], swapped[10] = swapped[10], swapped[0]
        with self.assertRaises(AssertionError):
            puzzle_difficulty_pilot.validate_production_deck(swapped)

    def test_034_requires_multiple_advanced_steps(self):
        puzzle = dict(self.puzzles[33], mine_count=len(self.puzzles[33]["mines"]))
        self.assertEqual(len(puzzle["initially_open"]), 10)
        lower = puzzle_difficulty_pilot.run(puzzle, puzzle_difficulty_pilot.LOWER["advanced"])
        target = puzzle_difficulty_pilot.run(puzzle, puzzle_difficulty_pilot.ALLOWED["advanced"])
        self.assertEqual(lower["status"], "stopped")
        self.assertEqual(target["status"], "pass")
        self.assertEqual(evaluate(puzzle)["status"], "pass")
        rule5 = [entry for entry in target["log"] if entry["rule"] == 5]
        self.assertGreaterEqual(len(rule5), 2)
        rule5_sources = {entry["source"] for entry in rule5}
        self.assertGreaterEqual(len(rule5_sources), 2)
        self.assertGreaterEqual(next(i for i, entry in enumerate(target["log"]) if entry["rule"] == 5), 20)
        self.assertIn(2, [entry["rule"] for entry in target["log"]])


if __name__ == "__main__":
    unittest.main()
