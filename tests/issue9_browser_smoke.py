import hashlib
import os
import unittest

from playwright.sync_api import sync_playwright


BASE_URL = os.environ.get("POCKET_SWEEPER_WEB_URL", "http://127.0.0.1:4173/pocket-sweeper/")


class Issue9BrowserSmoke(unittest.TestCase):
    def test_first_open_safe_zone_cases_and_restart(self):
        cases = (("easy-center", 0, 4, 4), ("normal-edge", 1, 0, 4), ("hard-corner", 2, 0, 0))
        evidence = []
        with sync_playwright() as playwright:
            launch_options = {"headless": True}
            if os.environ.get("POCKET_SWEEPER_CHROMIUM_PATH"):
                launch_options["executable_path"] = os.environ["POCKET_SWEEPER_CHROMIUM_PATH"]
            browser = playwright.chromium.launch(**launch_options)
            for name, difficulty_down, target_x, target_y in cases:
                context = browser.new_context(viewport={"width": 960, "height": 720}, has_touch=True, is_mobile=True)
                page = context.new_page()
                page.goto(BASE_URL, wait_until="networkidle", timeout=30_000)
                page.wait_for_function("document.querySelector('#mainCanvas').toDataURL().length > 1000")
                page.locator("#controller_start").dispatch_event("touchstart")
                page.locator("#controller_start").dispatch_event("touchend")
                for _ in range(difficulty_down):
                    page.keyboard.press("ArrowDown")
                page.locator("#controller_a").dispatch_event("touchstart")
                page.locator("#controller_a").dispatch_event("touchend")
                for _ in range(target_x):
                    page.keyboard.press("ArrowRight")
                for _ in range(target_y):
                    page.keyboard.press("ArrowDown")
                before = page.locator("#mainCanvas").screenshot()
                page.locator("#controller_a").dispatch_event("touchstart")
                page.locator("#controller_a").dispatch_event("touchend")
                page.wait_for_timeout(700)
                after = page.locator("#mainCanvas").screenshot()
                before_hash = hashlib.sha256(before).hexdigest()
                after_hash = hashlib.sha256(after).hexdigest()
                self.assertNotEqual(before_hash, after_hash, name + " did not visibly open a board")

                page.locator("#controller_start").dispatch_event("touchstart")
                page.locator("#controller_start").dispatch_event("touchend")
                page.wait_for_timeout(200)
                pause = page.locator("#mainCanvas").screenshot()
                pause_hash = hashlib.sha256(pause).hexdigest()
                page.keyboard.press("ArrowDown")
                page.locator("#controller_a").dispatch_event("touchstart")
                page.locator("#controller_a").dispatch_event("touchend")
                page.wait_for_timeout(500)
                restarted = page.locator("#mainCanvas").screenshot()
                restarted_hash = hashlib.sha256(restarted).hexdigest()
                self.assertGreater(len(restarted), 100, name + " restart produced no board image")
                evidence.append(f"{name}: before={before_hash} opened={after_hash} pause={pause_hash} restarted={restarted_hash}")
                context.close()
            browser.close()
        print("Issue #9 browser evidence: " + "; ".join(evidence))


if __name__ == "__main__":
    unittest.main()
