"""Exercise the English ROM through the same Web player and normal inputs."""
import os
import unittest

from playwright.sync_api import sync_playwright

from tests.issue24_browser_smoke import symbols


BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/en/")


def text_tiles(text):
    def tile(c):
        if c == " ":
            return 14
        if c == ":":
            return 31
        if "0" <= c <= "9":
            return 21 + int(c)
        return 32 + ord(c) - ord("A")

    return [tile(c) for c in text]


class Issue54EnglishBrowserSmoke(unittest.TestCase):
    def test_english_help_selector_pause_and_resume(self):
        s = symbols()
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 960, "height": 720})
            page.goto(BASE_URL, wait_until="networkidle")
            self.assertIn("English Preview", page.title())
            page.wait_for_function("window.__pocketSweeperStartup && ['started', 'waiting-for-user'].includes(window.__pocketSweeperStartup.state)")
            if page.evaluate("window.__pocketSweeperStartup.state") == "waiting-for-user":
                page.locator("#mainCanvas").click(position={"x": 80, "y": 72})
                page.wait_for_function("window.__pocketSweeperStartup.state === 'started'")

            def wait(name, value):
                page.wait_for_function(
                    "([addr, value]) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,addr)&255)===value; }",
                    arg=[s[name], value])

            def tap(key):
                masks = {"ArrowRight": 1, "ArrowLeft": 2, "ArrowDown": 8,
                         "x": 16, "z": 32, "Enter": 128}
                wait("wJoyCurrent", 0)
                page.keyboard.down(key)
                wait("wJoyCurrent", masks[key])
                page.keyboard.up(key)
                wait("wJoyCurrent", 0)

            def check(row, col, expected):
                got = page.wait_for_function("""([row, col, count]) => {
                    const e=window.eval('emulator');
                    const read=a=>e.module._emulator_read_mem(e.e,a)&255;
                    if ((read(0xff41)&3)!==1) return false;
                    const base=(read(0xff40)&8) ? 0x9c00 : 0x9800;
                    return Array.from({length:count}, (_,i)=>read(base+row*32+col+i));
                }""", arg=[row, col, len(expected)]).json_value()
                self.assertEqual(got, expected, f"screen row {row} col {col}")

            wait("wGameTitleStageRow", 255)
            tap("ArrowDown")
            tap("ArrowDown")
            tap("x")
            wait("wGameHowToPlay", 1)
            strings = [
                (5, " OPEN A MINE AND"),
                (7, " MINES IN ALL 8"),
                (7, " A: OPEN A SQUARE"),
                (7, " MINES ARE PLACED"),
                (15, " NO GUESSING NEEDED"),
            ]
            for number, (row, line) in enumerate(strings, 1):
                wait("wGameHowToPage", number)
                wait("wGameHowToStageRow", 255)
                check(1, 1, text_tiles("HOW TO PLAY ") + [21 + number, 138, 26])
                check(row, 1, text_tiles(line))
                check(17, 6, text_tiles("PAGE B:BACK"))
                if number < len(strings):
                    tap("ArrowRight")
            tap("ArrowLeft")
            wait("wGameHowToPage", 4)
            wait("wGameHowToStageRow", 255)
            tap("z")
            wait("wGameHowToPlay", 0)
            wait("wGameTitleFromHowToStageRow", 255)
            tap("ArrowDown")
            tap("x")
            wait("wPuzzleSelect", 1)
            wait("wPuzzleSelectStageRow", 255)
            check(12, 1, [205, 206] + text_tiles(": 1 STEP"))
            check(14, 1, [174, 175] + text_tiles(": 10 STEPS"))
            tap("ArrowRight")
            wait("wPuzzleNumber", 11)
            tap("ArrowLeft")
            wait("wPuzzleNumber", 1)
            tap("x")
            wait("wPuzzleSelect", 0)
            wait("wGamePlayfieldStageRow", 255)
            tap("Enter")
            wait("wGamePaused", 1)
            wait("wGamePauseStageRow", 255)
            check(5, 1, [15] + [19] * 16 + [16])
            check(6, 1, [20] + [14] * 16 + [20])
            check(12, 1, [17] + [19] * 16 + [18])
            for row, label in ((7, "RESUME"), (9, "RESTART"), (11, "BACK TO TITLE")):
                check(row, 5, text_tiles(label))
            tap("z")
            wait("wGamePaused", 0)
            browser.close()
