import os
import re
import unittest
from pathlib import Path

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

from tests.issue24_browser_smoke import symbols

BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/")
ROOT = Path(__file__).parents[1]


class Issue51HowToPlayBrowserSmoke(unittest.TestCase):
    def test_rules_controls_modes_marks_diagram_and_title_return(self):
        s = symbols()
        generated = (ROOT / "obj" / "help_text.inc").read_text(encoding="utf-8")
        dakuten = int(re.search(r"DEF HELP_DAKUTEN_TILE EQU (\d+)", generated).group(1))
        handakuten = int(re.search(r"DEF HELP_HANDAKUTEN_TILE EQU (\d+)", generated).group(1))
        self.assertNotIn("'が'", generated)
        self.assertNotIn("'ば'", generated)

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

            masks = {"ArrowRight": 1, "ArrowLeft": 2, "ArrowDown": 8, "x": 16, "z": 32}

            def wait(name, value):
                page.wait_for_function("(x) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,x[0])&255)===x[1]; }", arg=[s[name], value], timeout=30_000)

            def tap(key):
                mask = masks[key]
                page.wait_for_function("(a) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,a)&255)===0; }", arg=s["wJoyCurrent"])
                page.keyboard.down(key)
                page.wait_for_function("(x) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,x[0])&x[1])===x[1]; }", arg=[s["wJoyCurrent"], mask])
                page.keyboard.up(key)
                page.wait_for_function("(a) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,a)&255)===0; }", arg=s["wJoyCurrent"])

            def map_bytes(base, row, col, count):
                return page.wait_for_function("""(x) => {
                    const e=window.eval('emulator');
                    const read = a => e.module._emulator_read_mem(e.e,a)&255;
                    if ((read(0xff41)&3)!==1) return false;
                    return Array.from({length:x[2]}, (_,i)=>read(x[0]+x[1]*32+x[3]+i));
                }""", arg=[base, row, count, col]).json_value()

            def active_map():
                return 0x9C00 if read(0xFF40) & 8 else 0x9800

            def assert_header(base, page_number):
                expected = [39, 46, 54, 14, 51, 46, 14, 47, 43, 32, 56, 14, 21 + page_number, 138, 26]
                self.assertEqual(map_bytes(base, 1, 1, len(expected)), expected)

            def scan_map(tile):
                base = active_map()
                return scan_map_base(base, tile)

            def scan_map_base(base, tile):
                return page.wait_for_function("""(x) => {
                    const e=window.eval('emulator');
                    const read = a => e.module._emulator_read_mem(e.e,a)&255;
                    if ((read(0xff41)&3)!==1) return false;
                    const out=[];
                    for(let r=0;r<18;r++) for(let c=0;c<20;c++) if(read(x[0]+r*32+c)===x[1]) out.push([r,c]);
                    return out;
                }""", arg=[base, tile]).json_value()

            def assert_marks_above_kana(tile):
                for row, col in scan_map(tile):
                    self.assertGreater(row, 0)
                    below = read(active_map() + (row + 1) * 32 + col)
                    self.assertNotIn(below, (14, dakuten, handakuten), "mark must sit directly above a kana")

            wait("wGameTitleStageRow", 255)
            tap("ArrowDown")
            tap("ArrowDown")
            tap("x")
            wait("wGameHowToPlay", 1)
            wait("wGameHowToPage", 1)
            wait("wGameHowToStageRow", 255)
            help = active_map()
            assert_header(help, 1)
            dakuten_maps = [base for base in (0x9800, 0x9C00) if scan_map_base(base, dakuten)]
            self.assertEqual(dakuten_maps, [help], "dakuten must be on the displayed help map")
            self.assertTrue(scan_map(dakuten), "page 1 must display a shared dakuten tile")
            assert_marks_above_kana(dakuten)

            tap("ArrowRight")
            wait("wGameHowToPage", 2)
            wait("wGameHowToStageRow", 255)
            help = active_map()
            assert_header(help, 2)
            mines = {(0, 1)}
            expected_diagram = []
            for row in range(3):
                expected_row = []
                for column in range(3):
                    if (row, column) in mines:
                        expected_row.append(11)
                    else:
                        nearby = sum((row + dr, column + dc) in mines for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0))
                        expected_row.append(1 + nearby)
                expected_diagram.append(expected_row)
            for row, expected in enumerate(expected_diagram):
                self.assertEqual(map_bytes(help, 11 + row, 8, 3), expected)

            tap("ArrowRight")
            wait("wGameHowToPage", 3)
            wait("wGameHowToStageRow", 255)
            help = active_map()
            assert_header(help, 3)
            marks = scan_map(handakuten)
            self.assertTrue(marks, "page 3 must display a shared handakuten tile")
            assert_marks_above_kana(handakuten)

            tap("ArrowRight")
            wait("wGameHowToPage", 4)
            wait("wGameHowToStageRow", 255)
            help = active_map()
            assert_header(help, 4)
            tap("ArrowRight")
            wait("wGameHowToPage", 5)
            wait("wGameHowToStageRow", 255)
            help = active_map()
            assert_header(help, 5)
            tap("ArrowRight")
            wait("wGameHowToPage", 5)
            tap("ArrowLeft")
            wait("wGameHowToPage", 4)
            wait("wGameHowToStageRow", 255)
            tap("z")
            wait("wGameHowToPlay", 0)
            wait("wGameTitleFromHowToStageRow", 255)
            self.assertEqual(read(0xFF40) & 8, 0)
            self.assertEqual(map_bytes(0x9800, 10, 5, 11), [49, 32, 45, 35, 46, 44, 14, 44, 46, 35, 36])
            browser.close()


if __name__ == "__main__":
    unittest.main()
