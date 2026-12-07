import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]

class DifficultyPilotTests(unittest.TestCase):
    def test_rule_bounded_checker_executes_all_twelve(self):
        result = subprocess.run(
            [sys.executable, "tools/puzzle_difficulty_pilot.py",
             "assets/puzzles_difficulty_pilot.json"],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = json.loads(result.stdout)
        self.assertTrue(report["ok"])
        self.assertEqual(report["count"], 12)
        self.assertEqual(len(report["results"]), 12)
        for row in report["results"]:
            self.assertIn(row["lower"]["status"], {"pass", "stopped", "unknown"})
            self.assertIn(row["target"]["status"], {"pass", "stopped", "unknown"})
            self.assertIn("log", row["target"])
            if row["difficulty"] != "intro":
                self.assertEqual(row["lower"]["status"], "stopped")
                self.assertGreaterEqual(sum(x["status"] == "stopped" for x in row["exclusions"].values()), 2)

if __name__ == "__main__":
    unittest.main()
