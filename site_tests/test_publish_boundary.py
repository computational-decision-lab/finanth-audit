from pathlib import Path
import unittest


PUBLIC_ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = PUBLIC_ROOT / "site"
FORBIDDEN_TEXT = ("real_agent_v06_hidden", "/opt/projects")


class PublishBoundaryTests(unittest.TestCase):
    def test_production_site_excludes_test_sources_and_private_workspace_text(self) -> None:
        published_files = [path for path in SITE_ROOT.rglob("*") if path.is_file()]
        self.assertFalse([path for path in published_files if "tests" in path.parts])
        for path in published_files:
            if path.suffix not in {".html", ".css", ".js", ".md"}:
                continue
            content = path.read_text(encoding="utf-8")
            self.assertNotRegex(content, r"finauth_[a-z0-9_]*private", str(path))
            for forbidden in FORBIDDEN_TEXT:
                self.assertNotIn(forbidden, content, path)


if __name__ == "__main__":
    unittest.main()
