from pathlib import Path
import unittest


SITE_ROOT = Path(__file__).resolve().parents[1] / "site"


class RealWorldCasesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.html = (SITE_ROOT / "index.html").read_text(encoding="utf-8")
        self.css = (SITE_ROOT / "assets" / "site.css").read_text(encoding="utf-8")

    def test_public_cases_are_sourced_and_deliberately_bounded(self) -> None:
        for token in (
            'id="case-studies"',
            "Knight Capital",
            "TradeZero",
            "Wahed Invest",
            "Identity-theft programs",
            "https://www.sec.gov/newsroom/press-releases/2013-222",
            "https://www.sec.gov/newsroom/press-releases/2022-88",
            "https://www.sec.gov/newsroom/press-releases/2022-24",
            "https://www.sec.gov/newsroom/press-releases/2022-131",
            "These public records are not FinAuth-Audit data points.",
            "does not reconstruct, adjudicate, or claim to prevent these episodes.",
            "According to the SEC",
        ):
            self.assertIn(token, self.html)

    def test_adoption_path_stays_offline_and_responsive(self) -> None:
        for token in (
            'id="application-outlook"',
            "Pre-deployment rule review",
            "Change-control drills",
            "Human-review capacity design",
            "Evidence handoff",
            "The path ends before deployment:",
            "cannot certify a control, approve a trade, establish compliance, or validate a historical episode.",
        ):
            self.assertIn(token, self.html)
        for token in (
            ".case-study-grid",
            ".case-study",
            ".outlook-path",
            "@media (max-width: 900px)",
            "@media (max-width: 760px)",
        ):
            self.assertIn(token, self.css)

    def test_case_content_uses_nested_headings_and_descriptive_source_links(self) -> None:
        for token in (
            "<h4>A system change can outrun the control meant to contain it.</h4>",
            "<h4>A changing constraint needs a recorded route and explanation.</h4>",
            "<h4>A represented process needs an evidence trail over time.</h4>",
            "<h4>Policy controls must keep pace with the risks they describe.</h4>",
            "Read the SEC record on Knight Capital",
            "Read the SEC record on TradeZero",
            "Read the SEC record on Wahed Invest",
            "Read the SEC records on identity-theft programs",
        ):
            self.assertIn(token, self.html)

    def test_case_attribution_matches_the_linked_evidence_type(self) -> None:
        for token in (
            "According to the SEC's 2013 enforcement record",
            "According to the SEC's 2022 enforcement record",
            "According to separate SEC enforcement records",
        ):
            self.assertIn(token, self.html)


if __name__ == "__main__":
    unittest.main()
