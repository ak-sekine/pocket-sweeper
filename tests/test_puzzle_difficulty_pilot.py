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
        self.assertIn(result.returncode, (0, 3), result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["count"], 12)
        self.assertEqual(len(report["results"]), 12)
        for row in report["results"]:
            self.assertIn(row["lower"]["status"], {"pass", "stopped", "unknown"})
            self.assertIn(row["target"]["status"], {"pass", "stopped", "unknown"})
            self.assertIn("log", row["target"])

if __name__ == "__main__":
    unittest.main()
