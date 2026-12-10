import unittest
from pathlib import Path
import os

from playwright.sync_api import sync_playwright

from tests.issue24_browser_smoke import symbols

BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/")


class Issue51HowToPlayBrowserSmoke(unittest.TestCase):
    def test_japanese_pages_use_real_input_and_preserve_title_return(self):
        s = symbols()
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

            def tap(key):
                page.keyboard.down(key)
                page.wait_for_timeout(80)
                page.keyboard.up(key)
                page.wait_for_timeout(100)

            def wait_value(name, value):
                page.wait_for_function("(x) => { const e=window.eval('emulator'); return (e.module._emulator_read_mem(e.e,x[0])&255)===x[1]; }", arg=[s[name], value])

            def vram(address, values):
                page.wait_for_function("""(x) => {
                    const e=window.eval('emulator');
                    if ((e.module._emulator_read_mem(e.e,0xff41)&3)!==1) return false;
                    return x[1].every((v,i)=> (e.module._emulator_read_mem(e.e,x[0]+i)&255)===v);
                }""", arg=[address, values])

            wait_value("wGameTitleStageRow", 255)
            tap("ArrowDown"); tap("ArrowDown"); tap("x")
            wait_value("wGameHowToPlay", 1)
            wait_value("wGameHowToPage", 1)
            help = 0x9C00
            vram(help + 1 * 32 + 7, [139, 143, 169, 145, 170, 169])
            vram(help + 4 * 32 + 1, [49, 32, 45, 35, 46, 44, 14, 172, 173, 174, 175, 176])
            tap("ArrowRight")
            wait_value("wGameHowToPage", 2)
            vram(help + 4 * 32 + 1, [90, 101, 102, 103, 14, 92, 93, 94, 95])
            tap("ArrowRight")
            wait_value("wGameHowToPage", 3)
            vram(help + 4 * 32 + 1, [147, 148, 149, 150, 14, 32, 49, 49, 46, 54])
            tap("ArrowRight")
            wait_value("wGameHowToPage", 3)
            tap("ArrowLeft"); tap("ArrowLeft")
            wait_value("wGameHowToPage", 1)
            tap("z")
            wait_value("wGameHowToPlay", 0)
            wait_value("wGameTitle", 1)
            tap("ArrowDown"); tap("ArrowDown"); tap("x")
            wait_value("wGameHowToPage", 1)
            vram(help + 4 * 32 + 1, [49, 32, 45, 35, 46, 44, 14, 172, 173, 174, 175, 176])
            browser.close()


if __name__ == "__main__":
    unittest.main()
