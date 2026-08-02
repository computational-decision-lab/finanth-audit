from pathlib import Path
import unittest


PUBLIC_ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = PUBLIC_ROOT / ".github" / "workflows" / "pages.yml"


class PagesWorkflowContractTests(unittest.TestCase):
    def test_pages_workflow_uploads_only_site_and_scans_for_secrets(self) -> None:
        workflow = WORKFLOW.read_text(encoding="utf-8")
        for token in (
            "workflow_dispatch:",
            "actions/upload-pages-artifact@v3",
            "actions/deploy-pages@v4",
            "path: site",
            "find site -type f",
            "*.key",
            "pages: write",
            "id-token: write",
        ):
            self.assertIn(token, workflow)


if __name__ == "__main__":
    unittest.main()
