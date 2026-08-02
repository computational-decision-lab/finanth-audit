from pathlib import Path
import re
import unittest


PUBLIC_ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = PUBLIC_ROOT / "site"


class DeployedLinkContractTests(unittest.TestCase):
    def test_site_is_self_contained_or_uses_explicit_public_urls(self) -> None:
        html = (SITE_ROOT / "index.html").read_text(encoding="utf-8")
        resources = re.findall(r'(?:href|src)="([^"]+)"', html)
        self.assertFalse([resource for resource in resources if resource.startswith("../")])
        self.assertTrue((SITE_ROOT / "assets" / "figures" / "benchmark-overview.png").is_file())
        self.assertTrue((SITE_ROOT / "assets" / "figures" / "actual-model-validity.png").is_file())


if __name__ == "__main__":
    unittest.main()
