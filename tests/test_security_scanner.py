import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from security_scanner import main as scanner_main, scan_text, scan_directory  # noqa


class TestSecurityScanner(unittest.TestCase):
    def test_detects_secrets_and_dangerous_patterns(self):
        sample = "\n".join([
            "const ok = process.env.KEY;",
            "const stripe = 'sk_test_1234567890abcdef';",
            "const aws = 'AKIAIOSFODNN7EXAMPLE';",
            "subprocess.run('ls', shell=True)",
            'q = f"SELECT * FROM users WHERE id = {uid}"',
        ])
        hits = scan_text(sample, "api.py")
        issues = [h["issue"] for h in hits]
        self.assertIn("Hardcoded Stripe key", issues)
        self.assertIn("Hardcoded AWS Access Key", issues)
        self.assertIn("Shell injection risk (shell=True)", issues)
        self.assertIn("Potential unparameterized SQL f-string", issues)

    def test_clean_directory_passes_and_cli_exits_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "clean.ts"
            p.write_text("export const x = process.env.STRIPE_SECRET_KEY;\n", encoding="utf-8")
            self.assertEqual(scan_directory(Path(tmp)), [])
            self.assertEqual(scanner_main(["--root", tmp]), 0)

    def test_dirty_directory_fails_cli_exit_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / ".env").write_text("SECRET=123\n", encoding="utf-8")
            self.assertEqual(scanner_main(["--root", tmp]), 1)


if __name__ == "__main__":
    unittest.main()
