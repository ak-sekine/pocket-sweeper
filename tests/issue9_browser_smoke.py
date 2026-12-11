import os
import re
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright


BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/")
SYM_PATH = Path(os.environ.get("POCKET_SWEEPER_SYM", "obj/pocket-sweeper.sym"))


def symbols():
    result = {}
    wanted = {"wBoard", "wMinesPlaced", "wGameDifficultySelect", "wGameCurrentDifficulty", "wGameDifficultyStageRow", "wGamePlayfieldStageRow", "wGamePauseStageRow", "wGamePauseSelection", "wGameTitleStageRow", "wGameTitleSelection", "wGameTitle", "wGameHowToPlay",
              "wBoardWidth", "wBoardHeight", "wGameOver", "wGamePaused", "wCursorX", "wCursorY",
              "wGameDrawHead", "wGameDrawTail", "wBoardBgX", "wBoardBgY"}
    for line in SYM_PATH.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^[0-9a-fA-F]{2}:([0-9a-fA-F]{4}) (\w+)$", line)
        if match and match.group(2) in wanted:
            result[match.group(2)] = int(match.group(1), 16)
    missing = wanted - result.keys()
    if missing:
        raise AssertionError(f"missing symbols: {sorted(missing)}")
    return result


class Issue9BrowserSmoke(unittest.TestCase):
    def test_first_open_safe_zone_cases_and_restart(self):
        s = symbols()
        rom_path = Path(os.environ.get("POCKET_SWEEPER_ROM", "build/pocket-sweeper.gb"))
        rom = rom_path.read_bytes()
        self.assertEqual(rom[0x143], 0x00, "ROM is not DMG-only at 0x143")
        self.assertEqual(rom[0x146], 0x00, "ROM is not DMG-only at 0x146")
        cases = (("easy-center", 0, 8, 8, 4, 4, 10),
                 ("normal-edge", 1, 9, 9, 0, 4, 15),
                 ("hard-corner", 2, 10, 10, 0, 0, 20))
        with sync_playwright() as playwright:
            launch_options = {"headless": True}
            if os.environ.get("POCKET_SWEEPER_CHROMIUM_PATH"):
                launch_options["executable_path"] = os.environ["POCKET_SWEEPER_CHROMIUM_PATH"]
            browser = playwright.chromium.launch(**launch_options)
            for name, difficulty, width, height, target_x, target_y, mine_count in cases:
                context = browser.new_context(viewport={"width": 960, "height": 720})
                page = context.new_page()
                page.goto(BASE_URL, wait_until="networkidle", timeout=30_000)
                page.wait_for_function("window.__pocketSweeperStartup && ['started', 'waiting-for-user'].includes(window.__pocketSweeperStartup.state)")
                startup = page.evaluate("window.__pocketSweeperStartup")
                if startup["state"] == "waiting-for-user":
                    self.assertFalse(startup["emulatorStarted"], name + " emulator advanced before startup choice")
                    page.locator("#mainCanvas").click(position={"x": 80, "y": 72})
                    page.wait_for_function("window.__pocketSweeperStartup.state === 'started'")
                page.wait_for_function("document.querySelector('#mainCanvas').toDataURL().length > 1000")

                def read_memory():
                    addresses = [s["wMinesPlaced"], s["wGameDifficultySelect"], s["wGameCurrentDifficulty"],
                                 s["wGamePlayfieldStageRow"],
                                 s["wBoardWidth"], s["wBoardHeight"], s["wGameOver"], s["wGamePaused"], s["wCursorX"], s["wCursorY"]]
                    values = page.evaluate("""(addresses) => { const em = window.eval('emulator');
                        return addresses.map((address) => em.module._emulator_read_mem(em.e, address) & 255); }""", addresses)
                    return dict(zip(("mines", "difficulty_select", "difficulty", "playfield_stage", "width", "height", "game_over", "paused", "x", "y"), values))

                def tap(key):
                    page.keyboard.down(key)
                    page.wait_for_timeout(80)
                    page.keyboard.up(key)
                    page.wait_for_timeout(80)

                def read_map(base):
                    return page.wait_for_function("""(base) => {
                        const em = window.eval('emulator');
                        const read = (addr) => em.module._emulator_read_mem(em.e, addr) & 255;
                        if ((read(0xff41) & 3) !== 1) return false;
                        return Array.from({length: 32 * 18}, (_, i) => read(base + i));
                    }""", arg=base).json_value()

                page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 255", arg=s["wGameTitleStageRow"])
                page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 0", arg=s["wGameTitleSelection"])
                initial_title_map = read_map(0x9800)
                tap("Enter")
                page.wait_for_function("(a) => window.eval('typeof emulator') === 'object' && window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 1", arg=s["wGameDifficultySelect"])
                if name == "easy-center":
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 18", arg=s["wGameDifficultyStageRow"])
                    tap("z")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 255", arg=s["wGameTitleStageRow"])
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 1", arg=s["wGameTitle"])
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 0", arg=s["wGameDifficultySelect"])
                    page.wait_for_function("() => (window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, 0xff40) & 8) === 0")
                    returned_title = read_map(0x9800)
                    for row in range(18):
                        for col in range(20):
                            self.assertEqual(returned_title[row * 32 + col], initial_title_map[row * 32 + col],
                                             f"difficulty B title differs at {col},{row}")
                    tap("ArrowDown")
                    tap("ArrowDown")
                    tap("Enter")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 1", arg=s["wGameHowToPlay"])
                    page.wait_for_function("() => (window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, 0xff40) & 8) !== 0")
                    tap("z")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 0", arg=s["wGameHowToPlay"])
                    page.wait_for_function("() => (window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, 0xff40) & 8) === 0")
                    tap("Enter")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 1", arg=s["wGameDifficultySelect"])
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 18", arg=s["wGameDifficultyStageRow"])
                for _ in range(difficulty):
                    tap("ArrowDown")
                tap("x")
                page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 0", arg=s["wGameDifficultySelect"])
                page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 255", arg=s["wGamePlayfieldStageRow"])
                self.assertEqual(read_memory()["difficulty"], difficulty, name)
                self.assertEqual((read_memory()["width"], read_memory()["height"]), (width, height), name)
                self.assertEqual(read_memory()["mines"], 0, name + " placed mines before first open")

                if name == "easy-center":
                    initial_map = read_map(0x9800)
                    tap("Enter")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 1", arg=s["wGamePaused"])
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 255", arg=s["wGamePauseStageRow"])
                    page.wait_for_function("() => (window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, 0xff40) & 8) !== 0")
                    initial_pause_map = read_map(0x9c00)
                    self.assertEqual(initial_pause_map[4 * 32 + 1], 15, "initial pause top-left frame missing")
                    self.assertEqual(initial_pause_map[4 * 32 + 19], 16, "initial pause top-right frame missing")
                    self.assertEqual(initial_pause_map[13 * 32 + 1], 17, "initial pause bottom-left frame missing")
                    self.assertEqual(initial_pause_map[13 * 32 + 19], 18, "initial pause bottom-right frame missing")
                    self.assertEqual(initial_pause_map[8 * 32 + 10], 14, "initial pause interior background missing")
                    for row in range(18):
                        for col in range(20):
                            if not (1 <= col <= 19 and 4 <= row <= 13):
                                self.assertEqual(initial_pause_map[row * 32 + col], initial_map[row * 32 + col],
                                                 f"initial pause changed outside menu at {col},{row}")
                    tap("Enter")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 0", arg=s["wGamePaused"])
                    page.wait_for_function("() => (window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, 0xff40) & 8) === 0")
                    resumed_initial = read_map(0x9800)
                    for row in range(18):
                        for col in range(20):
                            self.assertEqual(resumed_initial[row * 32 + col], initial_map[row * 32 + col],
                                             f"initial resume changed visible map at {col},{row}")

                for _ in range(target_x):
                    tap("ArrowRight")
                for _ in range(target_y):
                    tap("ArrowDown")
                page.wait_for_function("(args) => { const em = window.eval('emulator'); return em.module._emulator_read_mem(em.e, args[0]) === args[1] && em.module._emulator_read_mem(em.e, args[2]) === args[3]; }", arg=[s["wCursorX"], target_x, s["wCursorY"], target_y])
                tap("x")
                page.wait_for_function("(a) => emulator.module._emulator_read_mem(emulator.e, a) === 1", arg=s["wMinesPlaced"])

                board = page.evaluate("""(args) => {
                    const [base, count] = args;
                    const em = window.eval('emulator');
                    return Array.from({length: count}, (_, i) => em.module._emulator_read_mem(em.e, base + i) & 255);
                }""", [s["wBoard"], width * height])
                self.assertEqual(sum(bool(cell & 0x10) for cell in board), mine_count, name + " mine count")
                self.assertEqual(read_memory()["game_over"], 0, name + " game over on safe first open")
                for y in range(height):
                    for x in range(width):
                        if abs(x - target_x) <= 1 and abs(y - target_y) <= 1:
                            cell = board[y * width + x]
                            self.assertFalse(cell & 0x10, f"{name} mine in safe zone at {x},{y}")
                            self.assertTrue(cell & 0x20, f"{name} safe cell not opened at {x},{y}")
                self.assertEqual(board[target_y * width + target_x] & 0x0F, 0, name + " first cell is not zero")

                if name == "easy-center":
                    tap("Enter")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 1", arg=s["wGamePaused"])
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 255", arg=s["wGamePauseStageRow"])
                    page.wait_for_function("() => (window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, 0xff40) & 8) !== 0")
                    tap("ArrowDown")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 1", arg=s["wGamePauseSelection"])
                    tap("x")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 0", arg=s["wMinesPlaced"])
                    self.assertEqual(read_memory()["difficulty"], difficulty, "restart changed difficulty")
                    tap("Enter")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 1", arg=s["wGamePaused"])
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 255", arg=s["wGamePauseStageRow"])
                    tap("ArrowDown")
                    tap("ArrowDown")
                    tap("x")
                    page.wait_for_function("(a) => window.eval('emulator').module._emulator_read_mem(window.eval('emulator').e, a) === 255", arg=s["wGameTitleStageRow"])
                    title_map = read_map(0x9800)
                    for row in range(18):
                        for col in range(20):
                            self.assertEqual(title_map[row * 32 + col], initial_title_map[row * 32 + col],
                                             f"returned title differs at {col},{row}")
                context.close()
            browser.close()

    def test_random_game_over_reveals_mines_and_wrong_flags(self):
        s = symbols()
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 960, "height": 720})
            page.goto(BASE_URL, wait_until="networkidle", timeout=30_000)
            page.wait_for_function("window.__pocketSweeperStartup && ['started', 'waiting-for-user'].includes(window.__pocketSweeperStartup.state)")
            if page.evaluate("window.__pocketSweeperStartup.state") == "waiting-for-user":
                page.locator("#mainCanvas").click(position={"x": 80, "y": 72})
                page.wait_for_function("window.__pocketSweeperStartup.state === 'started'")
            page.wait_for_function("document.querySelector('#mainCanvas').toDataURL().length > 1000")

            def read(a):
                return page.evaluate("(a) => { const e=window.eval('emulator'); return e.module._emulator_read_mem(e.e,a)&255; }", a)

            def tap(key):
                page.keyboard.down(key)
                page.wait_for_timeout(80)
                page.keyboard.up(key)
                page.wait_for_timeout(80)

            def wait_value(name, value):
                page.wait_for_function("(x) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,x[0])&255)===x[1]; }", arg=[s[name], value])

            def move_to(x, y):
                for _ in range(x - read(s["wCursorX"])): tap("ArrowRight")
                for _ in range(read(s["wCursorX"]) - x): tap("ArrowLeft")
                for _ in range(y - read(s["wCursorY"])): tap("ArrowDown")
                for _ in range(read(s["wCursorY"]) - y): tap("ArrowUp")

            def read_board():
                count = read(s["wBoardWidth"]) * read(s["wBoardHeight"])
                return page.evaluate("(args) => { const e=window.eval('emulator'); return Array.from({length:args[1]},(_,i)=>e.module._emulator_read_mem(e.e,args[0]+i)&255); }", [s["wBoard"], count])

            def read_visible():
                return page.wait_for_function("""(s) => {
                    const e=window.eval('emulator'); const read=a=>e.module._emulator_read_mem(e.e,a)&255;
                    if ((read(0xff41)&3)!==1 || read(s.head)!==read(s.tail)) return false;
                    const base=(read(0xff40)&8)?0x9c00:0x9800, x=read(s.bgx), y=read(s.bgy);
                    return Array.from({length:s.width*s.height},(_,i)=>read(base+(y+Math.floor(i/s.width))*32+x+i%s.width));
                }""", arg={"head":s["wGameDrawHead"],"tail":s["wGameDrawTail"],"bgx":s["wBoardBgX"],"bgy":s["wBoardBgY"],"width":read(s["wBoardWidth"]),"height":read(s["wBoardHeight"])}).json_value()

            wait_value("wGameTitleStageRow", 255)
            wait_value("wGameTitleSelection", 0)
            tap("Enter")
            wait_value("wGameDifficultySelect", 1)
            wait_value("wGameDifficultyStageRow", 18)
            tap("x")
            wait_value("wGameDifficultySelect", 0)
            wait_value("wGamePlayfieldStageRow", 255)
            move_to(4, 4)
            tap("x")
            wait_value("wMinesPlaced", 1)
            board = read_board()
            width, height = read(s["wBoardWidth"]), read(s["wBoardHeight"])
            mines = [(i % width, i // width) for i, cell in enumerate(board) if cell & 0x10]
            safe_closed = [(i % width, i // width) for i, cell in enumerate(board) if not (cell & 0x10 or cell & 0x20)]
            self.assertGreaterEqual(len(mines), 3)
            self.assertTrue(safe_closed)
            triggered, correct_flag, wrong_flag = mines[0], mines[1], safe_closed[0]
            move_to(*wrong_flag); tap("z")
            move_to(*correct_flag); tap("z")
            move_to(*triggered); tap("x")
            wait_value("wGameOver", 1)
            visible = read_visible()
            self.assertEqual(visible[triggered[1] * width + triggered[0]], 12)
            for x, y in mines[1:]:
                self.assertEqual(visible[y * width + x], 11, "random loss no longer reveals an untriggered mine")
            self.assertEqual(visible[wrong_flag[1] * width + wrong_flag[0]], 13,
                             "random loss no longer marks a wrong flag")
            browser.close()


if __name__ == "__main__":
    unittest.main()
