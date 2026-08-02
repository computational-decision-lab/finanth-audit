from pathlib import Path
import unittest


SITE_ROOT = Path(__file__).resolve().parents[1] / "site"


class ReaderInteractionContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.html = (SITE_ROOT / "index.html").read_text(encoding="utf-8")
        self.css = (SITE_ROOT / "assets" / "site.css").read_text(encoding="utf-8")
        self.js = (SITE_ROOT / "assets" / "site.js").read_text(encoding="utf-8")

    def test_depth_controls_are_native_and_progressive(self) -> None:
        for token in (
            'aria-label="Reading depth"',
            'data-reading-depth="guide"',
            'data-reading-depth="review"',
            'data-depth="review"',
        ):
            self.assertIn(token, self.html)
        self.assertNotIn('data-depth="review" hidden', self.html)
        self.assertIn("function setReadingDepth(depth)", self.js)
        self.assertIn("aria-pressed", self.js)

    def test_dialog_restores_focus_and_layout_has_required_hooks(self) -> None:
        self.assertIn("lastDialogTrigger", self.js)
        self.assertIn("lastDialogTrigger?.focus()", self.js)
        for token in (
            ".mechanism-rail",
            ".experiment-flow",
            ".application-flow",
            "@media (max-width: 760px)",
            "prefers-reduced-motion: reduce",
        ):
            self.assertIn(token, self.css)
        self.assertNotIn("linear-gradient", self.css)


if __name__ == "__main__":
    unittest.main()
