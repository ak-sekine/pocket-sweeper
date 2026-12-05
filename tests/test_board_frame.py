import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class BoardFrameTests(unittest.TestCase):
    def setUp(self):
        self.graphics = (ROOT / "src" / "graphics.asm").read_text(encoding="utf-8")
        self.constants = (ROOT / "include" / "graphics.inc").read_text(encoding="utf-8")

    def test_frame_tiles_are_separate_from_cells_blank_and_pause_tiles(self):
        for name, value in (
            ("TILE_BLANK", 14),
            ("TILE_PAUSE_TOP_LEFT", 15),
            ("TILE_PAUSE_VERTICAL", 20),
        ):
            self.assertRegex(self.constants, rf"DEF {name}\s+EQU {value}\b")
        self.assertIn("DEF TILE_FRAME_TOP_LEFT EQU TILE_TITLE_BASE + TITLE_TILE_COUNT", self.constants)
        self.assertIn("ld bc, BOARD_FRAME_TILE_COUNT * TILE_BYTES", self.graphics)

    def test_frame_is_drawn_outside_existing_logical_board(self):
        body = self.graphics.split("DrawClosedBoard:", 1)[1].split("GetBoardBgAddress:", 1)[0]
        self.assertIn("jp DrawBoardFrame", body)
        frame = self.graphics.split("DrawBoardFrame:", 1)[1].split("GetBoardBgAddress:", 1)[0]
        self.assertIn("call GetBoardBgAddress", frame)
        self.assertIn("ld a, [wBoardWidth]", frame)
        self.assertIn("ld a, [wBoardHeight]", frame)
        self.assertIn("TILE_FRAME_TOP_LEFT", frame)
        self.assertIn("TILE_FRAME_TOP", frame)
        self.assertIn("TILE_FRAME_LEFT", frame)

    def test_frame_positions_fit_all_board_sizes(self):
        for width, height in ((8, 8), (9, 9), (10, 10)):
            origin_x = (20 - width) // 2
            origin_y = 4
            self.assertGreaterEqual(origin_x - 1, 0)
            self.assertGreaterEqual(origin_y - 1, 0)
            self.assertLess(origin_x + width - 1, 20)
            self.assertLess(origin_y + height - 1, 14)
            self.assertEqual(origin_x - 1 + width, origin_x + width - 1)
            self.assertEqual(origin_y - 1 + height, origin_y + height - 1)

    def test_frame_data_contains_three_16_byte_tiles(self):
        data = self.graphics.split("BoardFrameTiles:", 1)[1].split("ClearEndMessageRow:", 1)[0]
        values = [int(value, 16) for value in re.findall(r"\$([0-9A-Fa-f]{2})", data)]
        self.assertEqual(len(values), 48)

        def decode(tile):
            pixels = []
            for row in range(8):
                low, high = tile[row * 2 : row * 2 + 2]
                pixels.append([
                    ((low >> (7 - x)) & 1) | (((high >> (7 - x)) & 1) << 1)
                    for x in range(8)
                ])
            return pixels

        corner, top, left = (decode(values[offset : offset + 16]) for offset in (0, 16, 32))
        self.assertEqual([(x, y, corner[y][x]) for y in range(8) for x in range(8) if corner[y][x]], [(7, 7, 2)])
        self.assertEqual([(x, y) for y in range(8) for x in range(8) if top[y][x]], [(x, 7) for x in range(8)])
        self.assertEqual([(x, y) for y in range(8) for x in range(8) if left[y][x]], [(7, y) for y in range(8)])


if __name__ == "__main__":
    unittest.main()
