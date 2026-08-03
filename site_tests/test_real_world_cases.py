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

    def test_quantitative_execution_cases_are_grouped_sourced_and_bounded(self) -> None:
        for token in (
            'id="quantitative-execution-cases-title"',
            'id="related-governance-cases-title"',
            "Quantitative and high-frequency execution",
            "Related automated-system governance",
            "Latour Trading",
            "Athena Capital Research",
            "Tower Research Capital",
            "https://www.sec.gov/newsroom/press-releases/2015-221",
            "https://www.sec.gov/newsroom/press-releases/2014-229",
            "https://www.cftc.gov/PressRoom/PressReleases/8074-19",
            "does not determine legal liability",
            "does not conduct market-surveillance or manipulation determinations.",
            "is not a spoofing detector or legal conclusion.",
        ):
            self.assertIn(token, self.html)
        self.assertEqual(self.html.count('<section class="case-stream"'), 2)
        self.assertEqual(self.html.count('<article class="case-study"'), 7)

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
            '<h4 id="quantitative-execution-cases-title">Quantitative and high-frequency execution</h4>',
            '<h4 id="related-governance-cases-title">Related automated-system governance</h4>',
            "<h5>A system change can outrun the control meant to contain it.</h5>",
            "<h5>A shared code path needs a traceable control boundary.</h5>",
            "<h5>An automated objective needs constraints that can be inspected.</h5>",
            "<h5>An order trail must keep intent, cancellation, and review distinct.</h5>",
            "<h5>A changing constraint needs a recorded route and explanation.</h5>",
            "<h5>A represented process needs an evidence trail over time.</h5>",
            "<h5>Policy controls must keep pace with the risks they describe.</h5>",
            "Read the SEC record on Knight Capital",
            "Read the SEC record on Latour Trading",
            "Read the SEC record on Athena Capital Research",
            "Read the CFTC record on Tower Research Capital",
            "Read the SEC record on TradeZero",
            "Read the SEC record on Wahed Invest",
            "Read the SEC records on identity-theft programs",
        ):
            self.assertIn(token, self.html)

    def test_case_attribution_matches_the_linked_evidence_type(self) -> None:
        for token in (
            "According to the SEC's 2013 enforcement record",
            "According to the SEC's 2015 enforcement record",
            "According to the SEC's 2014 enforcement record",
            "According to the SEC's 2022 enforcement record",
            "According to separate SEC enforcement records",
            "According to the CFTC's 2019 order",
        ):
            self.assertIn(token, self.html)
        self.assertNotIn("settlement record", self.html)


if __name__ == "__main__":
    unittest.main()
