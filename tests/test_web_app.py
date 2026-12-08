import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
WEB = ROOT / "web"


class WebAppContractTests(unittest.TestCase):
    def test_fixed_rom_subpath_and_no_rom_picker(self):
        html = (WEB / "index.html").read_text(encoding="utf-8")
        js = (WEB / "vendor" / "binjgb-simple.js").read_text(encoding="utf-8")
        self.assertIn('src="./vendor/binjgb.js"', html)
        self.assertIn('src="./vendor/binjgb-simple.js?v=20261208-audio-foreground-rearm-v4"', html)
        self.assertIn('ROM_FILENAME = \'./rom/pocket-sweeper.gb\'', js)
        self.assertNotRegex(html + js, r'<input[^>]+type=["\']file')
        self.assertNotIn("FileReader", html + js)

    def test_game_boy_screen_and_controls_exist(self):
        html = (WEB / "index.html").read_text(encoding="utf-8")
        self.assertIn('width="160" height="144"', html)
        for control in ("controller_dpad", "controller_a", "controller_b", "controller_start", "controller_select"):
            self.assertIn(f'id="{control}"', html)

    def test_vendor_licenses_and_build_metadata_contract(self):
        self.assertIn("MIT", (WEB / "vendor" / "BINJGB-LICENSE.txt").read_text(encoding="utf-8"))
        self.assertIn("MIT", (WEB / "vendor" / "GB-STUDIO-LICENSE.txt").read_text(encoding="utf-8"))
        metadata = (WEB / "metadata.js").read_text(encoding="utf-8")
        self.assertIn("build-info.json", metadata)
        self.assertRegex(metadata, r"source_sha")

    def test_pages_paths_are_relative(self):
        html = (WEB / "index.html").read_text(encoding="utf-8")
        self.assertIn('binjgb-simple.css?v=20261205-portrait-layout', html)
        for path in re.findall(r'(?:src|href)="([^"]+)"', html):
            self.assertFalse(path.startswith("/"), path)

    def test_startup_requires_game_screen_gesture(self):
        html = (WEB / "index.html").read_text(encoding="utf-8")
        js = (WEB / "vendor" / "binjgb-simple.js").read_text(encoding="utf-8")
        self.assertIn('id="mainCanvas"', html)
        self.assertIn('tabindex="0"', html)
        self.assertNotIn('id="startup-gate"', html)
        self.assertNotIn('id="start-with-sound"', html)
        self.assertNotIn('id="start-without-sound"', html)
        self.assertIn("window.__pocketSweeperStartup", js)
        self.assertIn("Audio.ctx.resume()", js)
        self.assertIn("statechange", js)
        self.assertIn("visibilitychange", js)
        self.assertIn("pageshow", js)
        self.assertIn("pagehide", js)
        self.assertIn("foregroundSuspendState", js)
        self.assertIn("recoverFromPageResume", js)
        self.assertIn("resume-timeout", js)
        self.assertIn("recoveryClockCheck", js)
        self.assertIn("recoveryBufferCheck", js)
        self.assertIn("recoveryState", js)
        self.assertIn("bufferPushes", js)
        self.assertIn("resumeResult", js)
        self.assertIn('id="audio-retry"', html)
        self.assertIn('id="web-info"', html)
        self.assertIn("addEventListener('click'", js)
        self.assertIn("startupRequested", js)
