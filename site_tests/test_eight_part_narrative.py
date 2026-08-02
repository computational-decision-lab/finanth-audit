from pathlib import Path
import unittest


SITE_ROOT = Path(__file__).resolve().parents[1] / "site"


class EightPartNarrativeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.html = (SITE_ROOT / "index.html").read_text(encoding="utf-8")

    def test_page_has_the_required_reader_first_sequence(self) -> None:
        anchors = (
            'id="problem"',
            'id="concepts"',
            'id="design"',
            'id="mechanics"',
            'id="results"',
            'id="limitations"',
            'id="applications"',
            'id="materials"',
        )
        positions = [self.html.index(anchor) for anchor in anchors]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("A recommendation is not authorization.", self.html)

    def test_mechanics_and_findings_are_grounded_in_released_claims(self) -> None:
        for token in (
            'id="coverage-collapse"',
            'id="lineage-laundering"',
            'id="transfer-invalidity"',
            'id="evidence-insufficiency"',
            "zero certification volume",
            "does not reproduce the 60-date pilot inverse-transfer pattern",
            "offline evaluation and release workflow",
        ):
            self.assertIn(token, self.html)


if __name__ == "__main__":
    unittest.main()
