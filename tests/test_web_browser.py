import os
import sys
import unittest

from playwright.sync_api import sync_playwright


BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/")


class BrowserSmokeTests(unittest.TestCase):
    def _check_browser(self, browser_type, mobile=False):
        with sync_playwright() as playwright:
            browser = getattr(playwright, browser_type).launch(headless=True)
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
            page.wait_for_function("document.querySelector('#mainCanvas').toDataURL().length > 1000")
            page.wait_for_timeout(500)

            self.assertTrue(any(url.endswith("/rom/pocket-sweeper.gb") for url in requests))
            self.assertTrue(any(url.endswith("/vendor/binjgb.wasm") for url in requests))
            self.assertFalse(errors, errors)
            self.assertEqual(page.locator("#mainCanvas").get_attribute("width"), "160")
            self.assertGreater(page.locator("#mainCanvas").screenshot().__len__(), 100)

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


if __name__ == "__main__":
    unittest.main()
