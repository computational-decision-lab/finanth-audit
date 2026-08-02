from pathlib import Path
import unittest


SITE_ROOT = Path(__file__).resolve().parents[1] / "site"


class ReviewerSiteContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.html = (SITE_ROOT / "index.html").read_text(encoding="utf-8")
        self.css = (SITE_ROOT / "assets" / "site.css").read_text(encoding="utf-8")
        self.js = (SITE_ROOT / "assets" / "site.js").read_text(encoding="utf-8")

    def test_page_has_reviewer_reading_landmarks_and_public_paths(self) -> None:
        for token in (
            '<main id="main-content"',
            'id="problem"',
            'id="concepts"',
            'id="design"',
            'id="mechanics"',
            'id="results"',
            'id="limitations"',
            'id="applications"',
            'id="materials"',
            'paper/FinAuth-Audit.pdf',
            'REVIEWER_GUIDE.md',
            'real-agent-v06_verification.md',
            'github.com/colin-wang-research/finanth-audit',
        ):
            self.assertIn(token, self.html)

    def test_page_excludes_private_workspace_references(self) -> None:
        site_text = "\n".join((self.html, self.css, self.js))
        for forbidden in (
            "finauth_kdd_private",
            "real_agent_v06_hidden",
            "/opt/projects",
            "private logs",
        ):
            self.assertNotIn(forbidden, site_text)

    def test_page_supports_no_script_search_and_figure_dialog(self) -> None:
        self.assertIn('<noscript>', self.html)
        self.assertIn('id="site-search"', self.html)
        self.assertIn('<dialog id="figure-dialog"', self.html)
        self.assertIn('filterReadableSections', self.js)
        self.assertIn('prefers-reduced-motion: reduce', self.css)
        self.assertIn(':focus-visible', self.css)


if __name__ == "__main__":
    unittest.main()
