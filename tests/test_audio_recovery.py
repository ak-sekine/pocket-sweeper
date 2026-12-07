import subprocess
import unittest

class AudioRecoveryMockTests(unittest.TestCase):
    def test_page_resume_state_machine_mocks(self):
        result = subprocess.run(["node", "tests/test_audio_recovery.js"], check=False, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("pending/late-running/delayed/frozen/success/recreate/recreate-pending/pause/stale-context OK", result.stdout)

if __name__ == "__main__":
    unittest.main()
