import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from security_scanner import scan_text, scan_directory  # noqa


class TestSecurityScanner(unittest.TestCase):
    def test_detects_secret_patterns(self):
        sample = "const ok = process.env.KEY;\nconst bad = 'sk_test_1234567890abcdef';\n"
        hits = scan_text(sample, "api.ts")
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["line"], 2)
        self.assertEqual(hits[0]["issue"], "Hardcoded Stripe key")

    def test_clean_directory_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "clean.ts"
            p.write_text("export const x = process.env.STRIPE_SECRET_KEY;\n", encoding="utf-8")
            self.assertEqual(scan_directory(Path(tmp)), [])


if __name__ == "__main__":
    unittest.main()
