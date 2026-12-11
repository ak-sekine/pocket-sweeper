import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestTestBgmJson(unittest.TestCase):
    def test_manifest_materializes_byte_identical_runtime_source(self):
        manifest = json.loads((ROOT / "assets/bgm_test.json").read_text())
        self.assertEqual(manifest["asm_sha256"], hashlib.sha256((ROOT / "src/bgm_test.asm").read_bytes()).hexdigest())
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "bgm_test.asm"
            subprocess.run(
                [sys.executable, "tools/json_to_test_bgm_asm.py", "assets/bgm_test.json", str(output)],
                cwd=ROOT,
                check=True,
            )
            self.assertEqual(output.read_bytes(), (ROOT / "src/bgm_test.asm").read_bytes())

    def test_manifest_records_lossless_runtime_shape(self):
        data = json.loads((ROOT / "assets/bgm_test.json").read_text())
        self.assertEqual(data["descriptor"]["channels"], 4)
        self.assertEqual(data["descriptor"]["rows_per_pattern"], 64)
        self.assertEqual(data["descriptor"]["effects"], ["E00", "C08"])


if __name__ == "__main__":
    unittest.main()
