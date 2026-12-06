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

    def test_unpack_rejects_padding_in_both_masks_for_each_size(self):
        for size in (8, 9, 10):
            for mask_offset in (4 + 1, 4 + 1 + 13):
                blob = bytearray(puzzle_tools.pack([{"id": i, "width": size, "height": size,
                    "mines": [[size - 1, size - 1]], "initially_open": [[0, 0]]}
                    for i in range(1, 101)]))
                blob[mask_offset + (size * size) // 8] |= 1 << ((size * size) % 8)
                with self.assertRaises(puzzle_tools.PuzzleError):
                    puzzle_tools.unpack(bytes(blob))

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
        self.assertEqual(result["status"], "ambiguous")
        self.assertEqual(puzzle_tools.evaluate(ambiguous["puzzles"][0], branch_limit=1)["status"], "unknown")

    def test_check_all_requires_pass_and_non_decreasing_score(self):
        puzzles = fixture_puzzles()["puzzles"]
        ok, reports = puzzle_tools.check_all(puzzles, 100000, 1000000)
        self.assertTrue(ok)
        self.assertEqual(len(reports), 100)
        failing = list(puzzles)
        failing[0] = {"id": 1, "width": 8, "height": 8,
                      "mines": [[1, 1]], "initially_open": [[0, 0]]}
        failing[1] = {"id": 2, "width": 8, "height": 8,
                      "mines": [[7, 7]], "initially_open": [[0, 0]]}
        ok, reports = puzzle_tools.check_all(failing, 100000, 1000000)
        self.assertFalse(ok)
        self.assertEqual(reports[0]["id"], 1)

    def test_cli_check_exit_codes_and_explicit_reverse_id(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "puzzles.json"
            source.write_text(json.dumps(fixture_puzzles()), encoding="utf-8")
            self.assertEqual(puzzle_tools.main(["check", str(source)]), 0)
            data = fixture_puzzles()
            data["puzzles"][0]["mines"] = [[1, 1]]
            data["puzzles"][1]["mines"] = [[7, 7]]
            source.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(puzzle_tools.main(["check", str(source)]), 3)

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
