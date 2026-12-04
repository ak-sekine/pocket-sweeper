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
        self.assertIn('src="./vendor/binjgb-simple.js"', html)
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
        for path in re.findall(r'(?:src|href)="([^"]+)"', html):
            self.assertFalse(path.startswith("/"), path)

    def test_startup_audio_gate_is_explicit_and_fixed(self):
        html = (WEB / "index.html").read_text(encoding="utf-8")
        js = (WEB / "vendor" / "binjgb-simple.js").read_text(encoding="utf-8")
        for control in ("startup-gate", "start-with-sound", "start-without-sound"):
            self.assertIn(f'id="{control}"', html)
        self.assertIn("waitForAutoplayPermission", js)
        self.assertIn("window.__pocketSweeperStartup", js)
        self.assertIn("Audio.ctx.resume()", js)
        self.assertIn("Start without sound", html)
