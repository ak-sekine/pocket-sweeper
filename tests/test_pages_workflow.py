import re
import unittest
from pathlib import Path


class PagesWorkflowTests(unittest.TestCase):
    def test_pages_upload_and_deploy_share_attempt_unique_artifact_name(self):
        text = (Path(__file__).parents[1] / ".github" / "workflows" / "pages.yml").read_text()
        upload = re.search(r"uses: actions/upload-pages-artifact@v3\s+with:\s+name: (.+)\s+path:", text)
        deploy = re.search(r"uses: actions/deploy-pages@v4\s+with:\s+artifact_name: (.+)", text)
        self.assertIsNotNone(upload)
        self.assertIsNotNone(deploy)
        self.assertEqual(upload.group(1), deploy.group(1))
        self.assertIn("${{ github.run_id }}", upload.group(1))
        self.assertIn("${{ github.run_attempt }}", upload.group(1))
        self.assertNotEqual(
            upload.group(1).replace("${{ github.run_attempt }}", "1"),
            upload.group(1).replace("${{ github.run_attempt }}", "2"),
        )


if __name__ == "__main__":
    unittest.main()
