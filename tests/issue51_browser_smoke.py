import unittest
from pathlib import Path
import os
import re

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

from tests.issue24_browser_smoke import symbols

BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/")


class Issue51HowToPlayBrowserSmoke(unittest.TestCase):
    def test_japanese_pages_use_real_input_and_preserve_title_return(self):
        s = symbols()
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 960, "height": 720})
            console_messages = []
            page.on("console", lambda message: console_messages.append(f"{message.type}: {message.text}"))
            page.on("pageerror", lambda error: console_messages.append(f"pageerror: {error}"))
            page.goto(BASE_URL, wait_until="networkidle", timeout=30_000)
            page.wait_for_function("window.__pocketSweeperStartup && ['started', 'waiting-for-user'].includes(window.__pocketSweeperStartup.state)")
            if page.evaluate("window.__pocketSweeperStartup.state") == "waiting-for-user":
                page.locator("#mainCanvas").click(position={"x": 80, "y": 72})
                page.wait_for_function("window.__pocketSweeperStartup.state === 'started'")

            def read(address):
                return page.evaluate("(a) => { const e=window.eval('emulator'); return e.module._emulator_read_mem(e.e,a)&255; }", address)

            key_masks = {
                "ArrowRight": 0x01, "ArrowLeft": 0x02, "ArrowUp": 0x04,
                "ArrowDown": 0x08, "x": 0x10, "z": 0x20, "Enter": 0x80,
            }

            def tap(key):
                mask = key_masks[key]
                page.wait_for_function("(a) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,a)&255)===0; }", arg=s["wJoyCurrent"])
                page.keyboard.down(key)
                page.wait_for_function("(x) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,x[0])&x[1])===x[1]; }", arg=[s["wJoyCurrent"], mask])
                page.keyboard.up(key)
                page.wait_for_function("(a) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,a)&255)===0; }", arg=s["wJoyCurrent"])

            def wait_value(name, value):
                try:
                    page.wait_for_function("(x) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,x[0])&255)===x[1]; }", arg=[s[name], value])
                except PlaywrightTimeoutError as error:
                    addresses = {key: s[key] for key in (
                        "wJoyCurrent", "wJoyPressed", "wGameTitle", "wGameTitleSelection",
                        "wGameTitleStageRow", "wGameHowToPlay", "wGameHowToPage",
                        "wGameHowToStageRow", "wGameTitleFromHowToStageRow",
                        "wGamePaused", "wGamePauseStageRow", "wGamePauseSelection") if key in s}
                    state = page.evaluate("""(addresses) => {
                        const e = window.eval('emulator');
                        const read = a => e.module._emulator_read_mem(e.e, a) & 255;
                        const values = Object.fromEntries(Object.entries(addresses).map(([k, a]) => [k, read(a)]));
                        return {values, lcdc: read(0xff40), stat: read(0xff41), active: document.activeElement && {
                            tag: document.activeElement.tagName, id: document.activeElement.id,
                            tabindex: document.activeElement.getAttribute('tabindex')
                        }, startup: window.__pocketSweeperStartup};
                    }""", addresses)
                    raise AssertionError(
                        f"timeout waiting for {name}={value}; state={state}; "
                        f"console={console_messages[-20:]}"
                    ) from error

            def vram(address, values):
                page.wait_for_function("""(x) => {
                    const e=window.eval('emulator');
                    if ((e.module._emulator_read_mem(e.e,0xff41)&3)!==1) return false;
                    return x[1].every((v,i)=> (e.module._emulator_read_mem(e.e,x[0]+i)&255)===v);
                }""", arg=[address, values])

            def vram_tile_matches(tile):
                expected = list((Path(__file__).parents[1] / "obj" / "help_font.2bpp").read_bytes()[(tile - 138) * 16:(tile - 138) * 16 + 16])
                page.wait_for_function("""(x) => {
                    const e=window.eval('emulator');
                    if ((e.module._emulator_read_mem(e.e,0xff41)&3)!==1) return false;
                    return x[1].every((v,i)=> (e.module._emulator_read_mem(e.e,0x8000+x[0]*16+i)&255)===v);
                }""", arg=[tile, expected])

            def generated(label):
                text = (Path(__file__).parents[1] / "obj" / "help_text.inc").read_text()
                line = next(x for x in text.splitlines() if x.startswith(label + ":"))
                values = line.split("db ", 1)[1].split(", $FF", 1)[0].split(", ")
                return [14 if value == "TILE_BLANK" else int(value) for value in values]

            def check_title():
                self.assertEqual(read(0xFF40) & 8, 0, "title must be visible from $9800")
                title_map = 0x9800
                title_tiles = [value + 64 for value in (Path(__file__).parents[1] / "obj" / "title_map.bin").read_bytes()]
                for row in range(6):
                    vram(title_map + (row + 1) * 32, title_tiles[row * 20:(row + 1) * 20])
                vram(title_map + 10 * 32 + 5, [49, 32, 45, 35, 46, 44, 14, 44, 46, 35, 36])
                vram(title_map + 12 * 32 + 5, [47, 52, 57, 57, 43, 36, 14, 44, 46, 35, 36])
                vram(title_map + 14 * 32 + 5, [39, 46, 54, 14, 51, 46, 14, 47, 43, 32, 56])
                vram(title_map + 10 * 32 + 2, [59])

            def check_page(prefix, layout):
                for number, (row, column) in enumerate(layout, 1):
                    vram(help + row * 32 + column, generated(f"{prefix}Line{number}"))

            wait_value("wGameTitleStageRow", 255)
            wait_value("wGameTitle", 1)
            wait_value("wGameTitleSelection", 0)
            tap("ArrowDown")
            wait_value("wGameTitleSelection", 1)
            tap("ArrowDown")
            wait_value("wGameTitleSelection", 2)
            tap("x")
            wait_value("wGameHowToPlay", 1)
            wait_value("wGameHowToPage", 1)
            wait_value("wGameHowToStageRow", 255)
            help = 0x9C00 if read(0xFF40) & 8 else 0x9800
            check_page("HelpPage1", [(1, 2), (3, 1), (4, 1), (5, 1), (7, 1), (8, 1), (9, 1), (10, 1), (11, 1), (16, 1), (17, 1)])
            vram_tile_matches(generated("HelpPage1Line3")[0])
            tap("ArrowRight")
            wait_value("wGameHowToPage", 2)
            wait_value("wGameHowToStageRow", 255)
            help = 0x9C00 if read(0xFF40) & 8 else 0x9800
            check_page("HelpPage2", [(1, 2), (3, 7), (5, 0), (7, 2), (9, 0), (11, 2), (16, 1), (17, 1)])
            tap("z")
            wait_value("wGameHowToPlay", 0)
            wait_value("wGameTitleFromHowToStageRow", 255)
            wait_value("wGameTitle", 1)
            check_title()
            tap("ArrowDown")
            wait_value("wGameTitleSelection", 1)
            tap("x")
            wait_value("wPuzzleSelect", 1)
            wait_value("wPuzzleSelectStageRow", 255)
            tap("z")
            wait_value("wGameTitle", 1)
            wait_value("wGameTitleStageRow", 255)
            check_title()
            tap("ArrowDown")
            wait_value("wGameTitleSelection", 1)
            tap("ArrowDown")
            wait_value("wGameTitleSelection", 2)
            tap("x")
            wait_value("wGameHowToPlay", 1)
            wait_value("wGameHowToPage", 1)
            wait_value("wGameHowToStageRow", 255)
            tap("ArrowRight")
            wait_value("wGameHowToPage", 2)
            wait_value("wGameHowToStageRow", 255)
            tap("ArrowRight")
            wait_value("wGameHowToPage", 3)
            wait_value("wGameHowToStageRow", 255)
            tap("ArrowLeft")
            wait_value("wGameHowToPage", 2)
            wait_value("wGameHowToStageRow", 255)
            tap("ArrowRight")
            wait_value("wGameHowToPage", 3)
            wait_value("wGameHowToStageRow", 255)
            help = 0x9C00 if read(0xFF40) & 8 else 0x9800
            check_page("HelpPage3", [(1, 2), (3, 7), (5, 3), (7, 3), (9, 3), (11, 2), (16, 1), (17, 1)])
            tap("z")
            wait_value("wGameHowToPlay", 0)
            wait_value("wGameTitleFromHowToStageRow", 255)
            wait_value("wGameTitle", 1)
            check_title()
            tap("ArrowDown")
            wait_value("wGameTitleSelection", 1)
            tap("ArrowUp")
            wait_value("wGameTitleSelection", 0)
            tap("x")
            wait_value("wGameDifficultySelect", 1)
            wait_value("wGameDifficultyStageRow", 18)
            tap("x")
            wait_value("wGameTitle", 0)
            wait_value("wGamePlayfieldStageRow", 255)
            tap("Enter")
            wait_value("wGamePaused", 1)
            wait_value("wGamePauseStageRow", 255)
            tap("ArrowDown")
            wait_value("wGamePauseSelection", 1)
            tap("ArrowDown")
            wait_value("wGamePauseSelection", 2)
            tap("x")
            wait_value("wGameTitle", 1)
            wait_value("wGameTitleStageRow", 255)
            check_title()
            tap("ArrowDown")
            wait_value("wGameTitleSelection", 1)
            tap("ArrowDown")
            wait_value("wGameTitleSelection", 2)
            tap("x")
            wait_value("wGameHowToPlay", 1)
            wait_value("wGameHowToStageRow", 255)
            help = 0x9C00 if read(0xFF40) & 8 else 0x9800
            check_page("HelpPage1", [(1, 2), (3, 1), (4, 1), (5, 1), (7, 1), (8, 1), (9, 1), (10, 1), (11, 1), (16, 1), (17, 1)])
            browser.close()


if __name__ == "__main__":
    unittest.main()
