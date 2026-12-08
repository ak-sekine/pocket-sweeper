import os
import sys
import unittest
from io import BytesIO

from PIL import Image

from playwright.sync_api import sync_playwright


BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/")


class BrowserSmokeTests(unittest.TestCase):
    def _check_browser(self, browser_type, mobile=False, viewport=None):
        if browser_type == "webkit" and os.environ.get("POCKET_SWEEPER_WEBKIT_AVAILABLE") != "true":
            self.skipTest("Playwright WebKit binary was unavailable on this runner")
        with sync_playwright() as playwright:
            launch_options = {"headless": True}
            if browser_type == "chromium" and os.environ.get("POCKET_SWEEPER_CHROMIUM_PATH"):
                launch_options["executable_path"] = os.environ["POCKET_SWEEPER_CHROMIUM_PATH"]
            browser = getattr(playwright, browser_type).launch(**launch_options)
            viewport = viewport or ({"width": 390, "height": 844} if mobile else {"width": 960, "height": 720})
            context = browser.new_context(
                viewport=viewport,
                is_mobile=mobile,
                has_touch=mobile,
            )
            page = context.new_page()
            errors = []
            requests = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("requestfinished", lambda request: requests.append(request.url))
            page.goto(BASE_URL, wait_until="networkidle", timeout=30_000)
            page.wait_for_function("window.__pocketSweeperStartup.state === 'waiting-for-user'")
            self.assertEqual(page.evaluate("window.__pocketSweeperStartup.state"), "waiting-for-user")
            self.assertFalse(page.evaluate("window.__pocketSweeperStartup.emulatorStarted"))
            page.wait_for_timeout(500)
            self.assertFalse(page.evaluate("window.__pocketSweeperStartup.emulatorStarted"))
            page.locator("#license").click()
            self.assertFalse(page.evaluate("window.__pocketSweeperStartup.emulatorStarted"))
            page.locator("#mainCanvas").click(position={"x": 80, "y": 72})
            page.wait_for_function("window.__pocketSweeperStartup.state === 'started'")
            self.assertTrue(page.evaluate("window.__pocketSweeperStartup.emulatorStarted"))
            if page.evaluate("!!window.__pocketSweeperAudio"):
                diagnostics = page.evaluate("window.__pocketSweeperAudio")
                self.assertEqual(diagnostics["version"], "20261208-audio-foreground-rearm-v4")
                self.assertIn(diagnostics["recoveryState"], ("idle", "verified", "recovering", "retry-required", "cancelled"))
                self.assertIsInstance(diagnostics["bufferPushes"], int)
                page.wait_for_timeout(750)
                if page.evaluate("window.__pocketSweeperAudio.contextState === 'running'"):
                    self.assertIsInstance(page.evaluate("window.__pocketSweeperAudio.readLevel()"), int)
                before = page.evaluate("window.__pocketSweeperAudio.foregroundResumeCount")
                page.evaluate("""() => {
                    window.dispatchEvent(new Event('pagehide'));
                    window.dispatchEvent(new Event('pagehide'));
                    window.dispatchEvent(new Event('pageshow'));
                    document.dispatchEvent(new Event('visibilitychange'));
                }""")
                page.wait_for_function("(before) => window.__pocketSweeperAudio.foregroundResumeCount === before + 1", arg=before)
                self.assertEqual(page.evaluate("window.__pocketSweeperAudio.recoveryMode"), "foreground-rearm")
                self.assertTrue(page.evaluate("window.__pocketSweeperStartup.emulatorStarted"))
                self.assertEqual(page.evaluate("window.__pocketSweeperStartup.state"), "started")
            page.wait_for_function("document.querySelector('#mainCanvas').toDataURL().length > 1000")
            page.wait_for_timeout(500)

            self.assertTrue(any(url.endswith("/rom/pocket-sweeper.gb") for url in requests))
            self.assertTrue(any(url.endswith("/vendor/binjgb.wasm") for url in requests))
            self.assertFalse(errors, errors)
            self.assertEqual(page.locator("#mainCanvas").get_attribute("width"), "160")
            box = page.locator("#mainCanvas").bounding_box()
            self.assertIsNotNone(box)
            self.assertLessEqual(box["x"] + box["width"], viewport["width"] + 1)
            self.assertLessEqual(box["y"] + box["height"], viewport["height"] + 1)
            self.assertAlmostEqual(box["width"] / box["height"], 160 / 144, delta=0.02)
            info = page.locator("#web-info").bounding_box()
            self.assertIsNotNone(info)
            self.assertLessEqual(box["y"] + box["height"], info["y"] + 1,
                                 "canvas overlaps build metadata/footer")
            if mobile:
                controller = page.locator("#controller").bounding_box()
                self.assertIsNotNone(controller)
                self.assertGreater(controller["height"], 0)
                self.assertLessEqual(box["y"] + box["height"], controller["y"] + 1,
                                     "canvas overlaps the touch controller")
                self.assertLessEqual(controller["y"] + controller["height"], info["y"] + 1,
                                     "touch controller overlaps build metadata/footer")
                for control_id in ("#controller_dpad", "#controller_a", "#controller_b",
                                   "#controller_start", "#controller_select"):
                    control = page.locator(control_id).bounding_box()
                    self.assertIsNotNone(control)
                    self.assertGreater(control["width"], 0)
                    self.assertGreater(control["height"], 0)
                    self.assertGreaterEqual(control["y"], controller["y"] - 1)
                    self.assertLessEqual(control["y"] + control["height"],
                                         controller["y"] + controller["height"] + 1)
            self.assertGreater(page.locator("#mainCanvas").screenshot().__len__(), 100)
            image = Image.open(BytesIO(page.locator("#mainCanvas").screenshot())).convert("RGB")
            pixels = list(image.getdata())
            green_pixels = sum(1 for r, g, b in pixels if g > r + 8 and g > b + 8)
            self.assertGreater(green_pixels, 100,
                               "staging canvas did not render a green DMG palette")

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

    def test_chromium_short_portrait_keeps_footer_below_controller(self):
        self._check_browser("chromium", mobile=True, viewport={"width": 375, "height": 635})

    def test_chromium_narrow_portrait_keeps_footer_below_controller(self):
        self._check_browser("chromium", mobile=True, viewport={"width": 390, "height": 600})

    def test_chromium_wide_short_viewport_fits_canvas(self):
        self._check_browser("chromium", viewport={"width": 1920, "height": 955})

    def test_chromium_narrow_viewport_fits_canvas(self):
        self._check_browser("chromium", viewport={"width": 640, "height": 480})

if __name__ == "__main__":
    unittest.main()
