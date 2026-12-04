from pathlib import Path
import unittest


SITE_ROOT = Path(__file__).resolve().parents[1] / "site"
PROJECT_ROOT = SITE_ROOT.parent
CANONICAL_REPOSITORY = "https://github.com/computational-decision-lab/finanth-audit"
CANONICAL_PAGES = "https://computational-decision-lab.github.io/finanth-audit/"
LEGACY_REPOSITORY = "https://github.com/colin-wang-research/finanth-audit"
LEGACY_PAGES = "https://colin-wang-research.github.io/finanth-audit/"


class ReviewerSiteContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.html = (SITE_ROOT / "index.html").read_text(encoding="utf-8")
        self.css = (SITE_ROOT / "assets" / "site.css").read_text(encoding="utf-8")
        self.js = (SITE_ROOT / "assets" / "site.js").read_text(encoding="utf-8")
        self.site_readme = (SITE_ROOT / "README.md").read_text(encoding="utf-8")
        self.project_readme = (PROJECT_ROOT / "README.md").read_text(encoding="utf-8")
        self.citation = (PROJECT_ROOT / "CITATION.cff").read_text(encoding="utf-8")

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
            'github.com/computational-decision-lab/finanth-audit',
        ):
            self.assertIn(token, self.html)

    def test_current_reader_entries_use_canonical_repository_identity(self) -> None:
        self.assertIn(
            f'<link rel="canonical" href="{CANONICAL_PAGES}">', self.html
        )
        self.assertIn(
            f'<meta property="og:url" content="{CANONICAL_PAGES}">', self.html
        )
        self.assertIn(CANONICAL_REPOSITORY, self.html)
        self.assertIn(CANONICAL_PAGES, self.site_readme)
        self.assertIn(f"git clone {CANONICAL_REPOSITORY}.git", self.project_readme)
        self.assertIn(f'repository-code: "{CANONICAL_REPOSITORY}"', self.citation)
        self.assertIn(f'url: "{CANONICAL_REPOSITORY}"', self.citation)

        reader_entries = "\n".join(
            (self.html, self.site_readme, self.project_readme, self.citation)
        )
        self.assertNotIn(LEGACY_REPOSITORY, reader_entries)
        self.assertNotIn(LEGACY_PAGES, reader_entries)

    def test_page_excludes_private_workspace_references(self) -> None:
        site_text = "\n".join((self.html, self.css, self.js))
        self.assertNotRegex(site_text, r"finauth_[a-z0-9_]*private")
        for forbidden in (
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
