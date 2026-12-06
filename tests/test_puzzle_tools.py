import json
import tempfile
import unittest
from pathlib import Path

from tools import puzzle_tools


def fixture_puzzles():
    puzzles = []
    for puzzle_id in range(1, 101):
        puzzles.append({"id": puzzle_id, "width": 8, "height": 8,
                        "mines": [[7, 7]], "initially_open": [[0, 0]]})
    return {"version": 1, "puzzles": puzzles}


class PuzzleToolTests(unittest.TestCase):
    def test_pack_unpack_boundaries_and_round_trip(self):
        data = fixture_puzzles()
        puzzles = puzzle_tools.validate_data(data)
        blob = puzzle_tools.pack(puzzles)
        self.assertEqual(blob[:4], b"PZ\x01\x64")
        self.assertEqual(len(blob), 2704)
        self.assertEqual(blob[4], 8)
        self.assertEqual(4 + 99 * 27, 2677)
        self.assertEqual(puzzle_tools.unpack(blob), data)

    def test_duplicate_unknown_and_bad_coordinates_are_rejected(self):
        raw = json.dumps(fixture_puzzles()).replace('"version": 1', '"version": 1, "version": 1')
        with self.assertRaises(puzzle_tools.PuzzleError):
            json.loads(raw, object_pairs_hook=puzzle_tools._pairs_no_duplicates)
        bad = fixture_puzzles()
        bad["puzzles"][0]["extra"] = True
        with self.assertRaises(puzzle_tools.PuzzleError):
            puzzle_tools.validate_data(bad)
        bad = fixture_puzzles()
        bad["puzzles"][0]["initially_open"] = [[7, 7]]
        with self.assertRaises(puzzle_tools.PuzzleError):
            puzzle_tools.validate_data(bad)

    def test_solver_passes_for_forced_fixture_and_rejects_ambiguous(self):
        puzzles = fixture_puzzles()
        self.assertEqual(puzzle_tools.evaluate(puzzles["puzzles"][0])["status"], "pass")
        ambiguous = fixture_puzzles()
        ambiguous["puzzles"][0] = {"id": 1, "width": 8, "height": 8,
                                    "mines": [[1, 1], [6, 6]], "initially_open": [[0, 0]]}
        result = puzzle_tools.evaluate(ambiguous["puzzles"][0])
        self.assertIn(result["status"], {"ambiguous", "unknown"})

    def test_invalid_cli_does_not_leave_output(self):
        data = fixture_puzzles()
        data["puzzles"][0]["width"] = 7
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "bad.json"
            output = Path(directory) / "out.pz"
            source.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(puzzle_tools.main(["pack", str(source), str(output)]), 2)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
