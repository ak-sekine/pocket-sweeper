import os
import sys
import unittest
from io import BytesIO

from PIL import Image

from playwright.sync_api import sync_playwright


BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/")


class BrowserSmokeTests(unittest.TestCase):
    def _check_browser(self, browser_type, mobile=False, startup_mode="sound"):
        if browser_type == "webkit" and os.environ.get("POCKET_SWEEPER_WEBKIT_AVAILABLE") != "true":
            self.skipTest("Playwright WebKit binary was unavailable on this runner")
        with sync_playwright() as playwright:
            launch_options = {"headless": True}
            if browser_type == "chromium" and os.environ.get("POCKET_SWEEPER_CHROMIUM_PATH"):
                launch_options["executable_path"] = os.environ["POCKET_SWEEPER_CHROMIUM_PATH"]
            browser = getattr(playwright, browser_type).launch(**launch_options)
            context = browser.new_context(
                viewport={"width": 390 if mobile else 960, "height": 844 if mobile else 720},
                is_mobile=mobile,
                has_touch=mobile,
            )
            page = context.new_page()
            errors = []
            requests = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("requestfinished", lambda request: requests.append(request.url))
            page.goto(BASE_URL, wait_until="networkidle", timeout=30_000)
            page.wait_for_function("['started', 'waiting-for-user'].includes(window.__pocketSweeperStartup.state)")
            if page.evaluate("window.__pocketSweeperStartup.state") == "waiting-for-user":
                self.assertFalse(page.evaluate("window.__pocketSweeperStartup.emulatorStarted"))
                button = "#start-without-sound" if startup_mode == "silent" else "#start-with-sound"
                page.locator(button).click()
                page.wait_for_function("window.__pocketSweeperStartup.state === 'started'")
                audio_state = page.evaluate("window.__pocketSweeperStartup.audio")
                if startup_mode == "silent":
                    self.assertEqual(audio_state, "disabled")
                else:
                    self.assertIn(audio_state, ("enabled", "disabled"))
            page.wait_for_function("document.querySelector('#mainCanvas').toDataURL().length > 1000")
            page.wait_for_timeout(500)

            self.assertTrue(any(url.endswith("/rom/pocket-sweeper.gb") for url in requests))
            self.assertTrue(any(url.endswith("/vendor/binjgb.wasm") for url in requests))
            self.assertFalse(errors, errors)
            self.assertEqual(page.locator("#mainCanvas").get_attribute("width"), "160")
            self.assertGreater(page.locator("#mainCanvas").screenshot().__len__(), 100)
            image = Image.open(BytesIO(page.locator("#mainCanvas").screenshot())).convert("RGB")
            pixels = {f"{r},{g},{b}" for r, g, b in image.getdata()}
            expected = {"198,222,140", "132,165,99", "57,97,57", "8,24,16"}
            self.assertGreaterEqual(len(expected.intersection(pixels)), 3,
                                    "staging canvas did not render SameBoy DMG green palette")

            page.keyboard.press("Enter")
            page.keyboard.press("ArrowDown")
            if mobile:
                page.locator("#controller_a").dispatch_event("touchstart")
                page.locator("#controller_a").dispatch_event("touchend")
                page.locator("#controller_start").dispatch_event("touchstart")
                page.locator("#controller_start").dispatch_event("touchend")
            self.assertFalse(errors, errors)
            browser.close()

    def test_chromium_fixed_rom_keyboard_and_touch_surface(self):
        self._check_browser("chromium", mobile=True)

    def test_webkit_fixed_rom_keyboard_and_touch_surface(self):
        self._check_browser("webkit", mobile=True)

    def test_chromium_can_start_without_audio(self):
        self._check_browser("chromium", mobile=False, startup_mode="silent")


if __name__ == "__main__":
    unittest.main()
