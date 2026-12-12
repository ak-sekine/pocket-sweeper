import json
import os
import re
import unittest
from pathlib import Path

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright


BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/")
ROOT = Path(__file__).parents[1]
SYM_PATH = Path(os.environ.get("POCKET_SWEEPER_SYM", "obj/pocket-sweeper.sym"))


def symbols():
    wanted = {
        "wBoard", "wBoardWidth", "wBoardHeight", "wMineCount", "wMinesPlaced",
        "wPuzzleSelect", "wPuzzleNumber", "wPuzzleLastStarted", "wPuzzleSelectStageRow", "wGamePaused",
        "wGameOver", "wGameClear", "wGameElapsedSecondsLow", "wGameTitle",
        "wGameTitleSelection", "wGameTitleStageRow", "wGameDifficultySelect", "wGameDifficultyStageRow", "wGamePauseSelection", "wGamePauseStageRow", "wGameHowToPlay", "wGameHowToPage", "wGameHowToStageRow", "wGameTitleFromHowToStageRow",
        "wGamePlayfieldStageRow", "wGamePauseStageRow", "wGameDrawHead", "wGameDrawTail",
        "wBoardBgX", "wBoardBgY", "wCursorX", "wCursorY", "wJoyCurrent", "wJoyPressed",
    }
    found = {}
    for line in SYM_PATH.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^[0-9a-fA-F]{2}:([0-9a-fA-F]{4}) (\w+)$", line)
        if m and m.group(2) in wanted:
            found[m.group(2)] = int(m.group(1), 16)
    missing = wanted - found.keys()
    if missing:
        raise AssertionError(f"missing symbols: {sorted(missing)}")
    return found


def expected_cells(puzzle):
    width = puzzle["width"]
    height = puzzle["height"]
    mines = {tuple(x) for x in puzzle["mines"]}
    opened = {tuple(x) for x in puzzle["initially_open"]}
    cells = []
    for y in range(height):
        for x in range(width):
            if (x, y) in mines:
                value = 1 << 4
            else:
                value = sum((x + dx, y + dy) in mines for dx in (-1, 0, 1)
                            for dy in (-1, 0, 1) if (dx or dy))
            if (x, y) in opened:
                value |= 1 << 5
            cells.append(value)
    return cells


class Issue24BrowserSmoke(unittest.TestCase):
    def test_fixed_puzzle_selection_loading_restart_and_real_game_over(self):
        s = symbols()
        deck = {p["id"]: p for p in json.loads((ROOT / "assets/puzzles.json").read_text())["puzzles"]}
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 960, "height": 720})
            page.goto(BASE_URL, wait_until="networkidle", timeout=30_000)
            page.wait_for_function("window.__pocketSweeperStartup && ['started', 'waiting-for-user'].includes(window.__pocketSweeperStartup.state)")
            if page.evaluate("window.__pocketSweeperStartup.state") == "waiting-for-user":
                page.locator("#mainCanvas").click(position={"x": 80, "y": 72})
                page.wait_for_function("window.__pocketSweeperStartup.state === 'started'")

            def read(address):
                return page.evaluate("(a) => { const e=window.eval('emulator'); return e.module._emulator_read_mem(e.e,a)&255; }", address)

            def read_vram_block(address, length):
                # binjgb intentionally returns FF for VRAM reads during mode 3.
                # Synchronize and read in one JS callback so the mode cannot
                # change between the wait and the actual reads.
                return page.wait_for_function("""(args) => {
                    const e = window.eval('emulator');
                    const read = (a) => e.module._emulator_read_mem(e.e, a) & 255;
                    if ((read(0xff41) & 3) !== 1) return false;
                    return Array.from({length: args[1]}, (_, i) => read(args[0] + i));
                }""", arg=[address, length]).json_value()

            def wait_vram_values(address, expected):
                return page.wait_for_function("""(args) => {
                    const e = window.eval('emulator');
                    const read = (a) => e.module._emulator_read_mem(e.e, a) & 255;
                    if ((read(0xff41) & 3) !== 1) return false;
                    return args[1].every((value, i) => read(args[0] + i) === value);
                }""", arg=[address, expected])

            def read_board_tiles(puzzle):
                return page.wait_for_function("""(p) => {
                    const e = window.eval('emulator');
                    const read = a => e.module._emulator_read_mem(e.e, a) & 255;
                    if ((read(0xff41) & 3) !== 1) return false;
                    if (read(p.head) !== read(p.tail)) return false;
                    const base = (read(0xff40) & 8) ? 0x9c00 : 0x9800;
                    const x = read(p.bgx), y = read(p.bgy);
                    return Array.from({length: p.width * p.height}, (_, i) =>
                        read(base + (y + Math.floor(i / p.width)) * 32 + x + (i % p.width)));
                }""", arg={"head": s["wGameDrawHead"], "tail": s["wGameDrawTail"],
                              "bgx": s["wBoardBgX"], "bgy": s["wBoardBgY"],
                              "width": puzzle["width"], "height": puzzle["height"]}).json_value()

            def tap(key):
                page.keyboard.down(key)
                page.wait_for_timeout(80)
                page.keyboard.up(key)
                page.wait_for_timeout(80)

            def wait_value(name, value):
                page.wait_for_function("(x) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,x[0])&255)===x[1]; }", arg=[s[name], value])

            def generated(label):
                text = (ROOT / "obj" / "help_text.inc").read_text(encoding="utf-8")
                line = next(x for x in text.splitlines() if x.startswith(label + ":"))
                values = line.split("db ", 1)[1].split(", $FF", 1)[0].split(", ")
                def tile(value):
                    if value in ("HELP_DAKUTEN_TILE", "HELP_HANDAKUTEN_TILE"):
                        return int(re.search(fr"DEF {value} EQU (\d+)", text).group(1))
                    if value == "TILE_BLANK":
                        return 14
                    if value == "TILE_COLON":
                        return 31
                    match = re.fullmatch(r"TILE_LETTER_A \+ '([A-Z])' - 'A'", value)
                    if match:
                        return 32 + ord(match.group(1)) - ord("A")
                    match = re.fullmatch(r"TILE_DIGIT_0 \+ (\d+)", value)
                    if match:
                        return 21 + int(match.group(1))
                    return int(value)
                return [tile(value) for value in values]

            wait_value("wGameTitleStageRow", 255)
            wait_value("wGameTitle", 1)
            wait_value("wGameTitleSelection", 0)
            title_map = 0x9C00 if (read(0xFF40) & 0x08) else 0x9800
            title_puzzle = [47, 52, 57, 57, 43, 36, 14, 44, 46, 35, 36]
            wait_vram_values(title_map + 12 * 32 + 5, title_puzzle)
            # Exercise the real HOW TO PLAY -> B return path.  The returned
            # title must have exactly the current RANDOM marker, with no stale
            # PUZZLE/HOW TO PLAY marker left behind.
            tap("ArrowDown")
            tap("ArrowDown")
            tap("x")
            wait_value("wGameHowToPlay", 1)
            wait_value("wGameHowToStageRow", 255)
            tap("z")
            wait_value("wGameHowToPlay", 0)
            wait_value("wGameTitleFromHowToStageRow", 255)
            wait_value("wGameTitle", 1)
            wait_value("wGameTitleSelection", 0)
            returned_title_map = 0x9C00 if (read(0xFF40) & 0x08) else 0x9800
            self.assertEqual(returned_title_map, 0x9800)
            wait_vram_values(returned_title_map + 10 * 32 + 2, [59])
            wait_vram_values(returned_title_map + 12 * 32 + 2, [14])
            wait_vram_values(returned_title_map + 14 * 32 + 2, [14])
            tap("ArrowDown")
            wait_value("wGameTitleSelection", 1)
            tap("x")
            wait_value("wPuzzleSelect", 1)
            wait_value("wPuzzleSelectStageRow", 255)
            for line, row in enumerate((12, 14, 16), 1):
                label = f"PuzzleSelectHelpLine{line}"
                wait_vram_values(0x9C00 + row * 32 + 1, generated(label))
                wait_vram_values(0x9C00 + (row - 1) * 32 + 1, generated(label + "Marks"))
            selector_cursor = (read(s["wCursorX"]), read(s["wCursorY"]))
            for key, number in (("ArrowUp", 2), ("ArrowDown", 1),
                                ("ArrowRight", 11), ("ArrowLeft", 1)):
                tap(key)
                wait_value("wPuzzleNumber", number)
                wait_vram_values(0x9C00 + 7 * 32 + 8,
                                 [14, *[21 + int(digit) for digit in f"{number:02}"], 14])
            oam_hidden = page.wait_for_function("""() => {
                const e=window.eval('emulator'); const read=a => e.module._emulator_read_mem(e.e,a)&255;
                if ((read(0xff41)&3)!==1) return false;
                const ys=[0,4,8,12].map(o=>read(0xfe00+o));
                return ys.every(y=>y===0) ? ys : false;
            }""").json_value()
            self.assertEqual(oam_hidden, [0, 0, 0, 0])
            tap("ArrowUp")
            tap("ArrowLeft")
            self.assertEqual((read(s["wCursorX"]), read(s["wCursorY"])), selector_cursor)
            self.assertEqual(read_vram_block(0x9C00 + 7 * 32 + 8, 4), [14, 21, 22, 14])
            self.assertEqual(read(s["wPuzzleNumber"]), 1)

            for puzzle_id, right_presses in ((1, 0), (11, 1), (21, 1), (31, 1), (41, 1), (50, 1)):
                if puzzle_id != 1:
                    wait_value("wPuzzleSelect", 1)
                    wait_value("wPuzzleSelectStageRow", 255)
                    for _ in range(right_presses):
                        tap("ArrowRight")
                self.assertEqual(read(s["wPuzzleNumber"]), puzzle_id)
                wait_vram_values(0x9C00 + 7 * 32 + 8,
                                 [14, *[21 + int(digit) for digit in f"{puzzle_id:02}"], 14])
                tap("x")
                wait_value("wPuzzleSelect", 0)
                wait_value("wGamePlayfieldStageRow", 255)
                oam_tiles = page.wait_for_function("""() => {
                    const e=window.eval('emulator');
                    const read = addr => e.module._emulator_read_mem(e.e, addr) & 255;
                    if ((read(0xff41) & 3) !== 1) return false;
                    const tiles = [2, 6, 10, 14].map(offset => read(0xfe00 + offset));
                    return tiles.every((value, i) => value === [60, 61, 62, 63][i]) ? tiles : false;
                }""").json_value()
                self.assertEqual(oam_tiles, [60, 61, 62, 63])
                # Compare the four OAM tile IDs against the actual cursor asset
                # loaded by the build, not merely against tile-number constants.
                cursor_asset = (ROOT / "obj" / "cursor.2bpp").read_bytes()
                self.assertEqual(len(cursor_asset), 4 * 16)
                cursor_vram = read_vram_block(0x8000 + 60 * 16, len(cursor_asset))
                self.assertEqual(cursor_vram, list(cursor_asset))
                puzzle = deck[puzzle_id]
                self.assertEqual((read(s["wBoardWidth"]), read(s["wBoardHeight"])), (puzzle["width"], puzzle["height"]))
                self.assertEqual(read(s["wMinesPlaced"]), 1)
                self.assertEqual(read(s["wMineCount"]), len(puzzle["mines"]))
                mine_count = len(puzzle["mines"])
                expected_mine_digits = [21 + (mine_count // 100),
                                        21 + ((mine_count // 10) % 10),
                                        21 + (mine_count % 10)]
                wait_vram_values(0x9800 + 6, expected_mine_digits)
                board = page.evaluate("(args) => { const e=window.eval('emulator'); return Array.from({length:args[1]},(_,i)=>e.module._emulator_read_mem(e.e,args[0]+i)&255); }", [s["wBoard"], puzzle["width"] * puzzle["height"]])
                self.assertEqual(board, expected_cells(puzzle), f"initial fixed board mismatch for {puzzle_id}")
                self.assertEqual(read(s["wGameElapsedSecondsLow"]), 0)
                if puzzle_id == 1:
                    # Pause/resume and restart are real key paths, not memory fixtures.
                    tap("Enter")
                    wait_value("wGamePaused", 1)
                    wait_value("wGamePauseStageRow", 255)
                    pause_map = 0x9C00
                    wait_vram_values(pause_map + 5 * 32 + 2, [15] + [19] * 14 + [16])
                    wait_vram_values(pause_map + 12 * 32 + 2, [17] + [19] * 14 + [18])
                    interiors = {row: [20] + [14] * 14 + [20] for row in range(6, 12)}
                    for label, row in (("PauseResumeText", 7), ("PauseRestartText", 9),
                                      ("PauseBackToTitleText", 11)):
                        expected = generated(label)
                        if label == "PauseRestartText":
                            self.assertEqual(len(expected), 11)
                            self.assertEqual(expected[5], 14)
                        self.assertTrue(all(tile >= 138 or tile == 14 for tile in expected), label)
                        interiors[row][4:4 + len(expected)] = expected
                        if row != 11:
                            marks = generated(label + "Marks")
                            interiors[row - 1][4:4 + len(marks)] = marks
                    interiors[7][2] = 59
                    for row, expected in interiors.items():
                        wait_vram_values(pause_map + row * 32 + 2, expected)
                    tap("ArrowDown")
                    wait_vram_values(pause_map + 7 * 32 + 4, [14])
                    wait_vram_values(pause_map + 9 * 32 + 4, [59])
                    tap("x")
                    wait_value("wGamePaused", 0)
                    wait_value("wGamePlayfieldStageRow", 255)
                    self.assertEqual(read(s["wPuzzleLastStarted"]), 1)
                    initial_tiles = read_board_tiles(deck[1])
                    # Keep both a wrong flag and a correct flag, then open a
                    # different mine through normal input.
                    mine_x, mine_y = deck[1]["mines"][0]
                    tap("z")
                    correct_x, correct_y = deck[1]["mines"][1]
                    for _ in range(correct_x): tap("ArrowRight")
                    for _ in range(correct_y): tap("ArrowDown")
                    tap("z")
                    for _ in range(correct_y - mine_y): tap("ArrowUp")
                    for _ in range(mine_x - correct_x): tap("ArrowRight")
                    tap("x")
                    wait_value("wGameOver", 1)
                    tiles = read_board_tiles(deck[1])
                    triggered = mine_y * deck[1]["width"] + mine_x
                    correct_flag = correct_y * deck[1]["width"] + correct_x
                    wrong_flag = 0
                    self.assertEqual(tiles[triggered], 12)
                    self.assertEqual(tiles[correct_flag], 10)
                    self.assertEqual(tiles[wrong_flag], 10)
                    for index, cell in enumerate(tiles):
                        if index not in {triggered, correct_flag, wrong_flag}:
                            self.assertNotIn(cell, {11, 12, 13},
                                             "unrelated loss tile was revealed")
                            self.assertEqual(cell, initial_tiles[index],
                                             "unrelated puzzle tile changed on loss")
                    # A retries the same puzzle and restores its initial
                    # state, including removal of both manual flags.
                    tap("x")
                    wait_value("wGameOver", 0)
                    wait_value("wGamePlayfieldStageRow", 255)
                    retry_tiles = read_board_tiles(deck[1])
                    self.assertEqual(retry_tiles, initial_tiles,
                                     "puzzle retry did not restore the complete initial board")
                    for _ in range(mine_x): tap("ArrowRight")
                    for _ in range(mine_y): tap("ArrowDown")
                    tap("x")
                    wait_value("wGameOver", 1)
                    tap("z")
                    wait_value("wPuzzleSelect", 1)
                elif puzzle_id != 50:
                    # Leave the running game through the normal pause/title
                    # route before selecting the next fixed puzzle.
                    tap("Enter")
                    wait_value("wGamePaused", 1)
                    wait_value("wGamePauseStageRow", 255)
                    tap("ArrowDown")
                    tap("ArrowDown")
                    tap("x")
                    wait_value("wGameTitleStageRow", 255)
                    tap("ArrowDown")
                    tap("x")
                    wait_value("wPuzzleSelect", 1)
                    wait_value("wPuzzleSelectStageRow", 255)
            # Also exercise the post-play route: pause, return to title, then
            # enter HOW TO PLAY and verify the same mode explanation.
            tap("Enter")
            wait_value("wGamePaused", 1)
            wait_value("wGamePauseStageRow", 255)
            tap("ArrowDown")
            tap("ArrowDown")
            tap("x")
            wait_value("wGameTitleStageRow", 255)
            tap("ArrowDown")
            tap("ArrowDown")
            tap("x")
            wait_value("wGameHowToPlay", 1)
            browser.close()


if __name__ == "__main__":
    unittest.main()
