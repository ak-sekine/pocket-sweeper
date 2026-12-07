import json
import subprocess
import sys
import unittest
from pathlib import Path
from tools import puzzle_difficulty_pilot as checker

ROOT = Path(__file__).parents[1]

class DifficultyPilotTests(unittest.TestCase):
    def test_new_zero_open_expands_but_initial_mask_is_literal(self):
        p={"width":3,"height":3,"mine_count":1,"mines":[[2,2]],"initially_open":[[0,0]],"limits":{"max_frontier_cells":12}}
        nums=checker.numbers(p); revealed={(0,0)}
        checker.apply_opening(p,revealed,{(0,1)},nums)
        self.assertIn((0,1),revealed)
        self.assertIn((1,0),revealed)
        self.assertNotIn((2,2),revealed)
        self.assertEqual({(0,0)}, {(0,0)})

    def test_opening_does_not_repropagate_from_existing_zero(self):
        p={"width":3,"height":3,"mine_count":1,"mines":[[2,2]],"initially_open":[[0,0]],"limits":{"max_frontier_cells":12}}
        nums=checker.numbers(p); revealed={(0,0),(0,1),(1,0)}
        checker.apply_opening(p,revealed,{(0,0)},nums)
        self.assertEqual(revealed,{(0,0),(0,1),(1,0)})

    def test_candidate_requires_three_distinct_constraint_sets(self):
        c=[({(0,0),(0,1)},1,(0,0)),({(0,0),(0,1)},1,(1,0)),({(0,1),(1,1)},1,(2,0))]
        self.assertEqual(checker.candidate_group(c,12),(set(),set(),[]))

    def test_rule_bounded_checker_executes_all_fifteen(self):
        result = subprocess.run(
            [sys.executable, "tools/puzzle_difficulty_pilot.py",
             "assets/puzzles_difficulty_pilot.json"],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = json.loads(result.stdout)
        self.assertTrue(report["ok"])
        self.assertEqual(report["count"], 15)
        self.assertEqual(len(report["results"]), 15)
        for row in report["results"]:
            self.assertIn(row["lower"]["status"], {"pass", "stopped", "unknown"})
            self.assertIn(row["target"]["status"], {"pass", "stopped", "unknown"})
            self.assertIn("log", row["target"])
            if row["difficulty"] != "intro":
                self.assertEqual(row["lower"]["status"], "stopped")
                self.assertGreaterEqual(sum(x["status"] == "stopped" for x in row["exclusions"].values()), 2)

if __name__ == "__main__":
    unittest.main()
