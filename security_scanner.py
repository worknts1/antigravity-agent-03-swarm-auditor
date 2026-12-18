import argparse
import json
import re
import sys
from pathlib import Path

SECURITY_RULES = [
    ("CRITICAL", "Hardcoded Stripe key", re.compile(r"sk_(live|test)_[A-Za-z0-9]{10,}")),
    ("CRITICAL", "Hardcoded GitHub token", re.compile(r"(gh[pousr]_[A-Za-z0-9]{16,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("CRITICAL", "Hardcoded Google API key", re.compile(r"AIza[0-9A-Za-z\-_]{20,}")),
    ("CRITICAL", "Hardcoded AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("CRITICAL", "Private Key Material", re.compile(r"-----BEGIN (RSA|EC|OPENSSH|DSA|PGP|PRIVATE) KEY-----")),
    ("CRITICAL", "Hardcoded Slack token", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}")),
    ("HIGH", "Shell injection risk (shell=True)", re.compile(r"\bsubprocess\.[A-Za-z_]+\([^)]*shell\s*=\s*True")),
    ("HIGH", "Unsafe dynamic eval/exec", re.compile(r"(?<![.\w])(eval|exec)\s*\(")),
    ("HIGH", "React dangerouslySetInnerHTML", re.compile(r"\bdangerouslySetInnerHTML\b")),
    ("HIGH", "Unsafe pickle deserialization", re.compile(r"\bpickle\.loads?\s*\(")),
    ("MEDIUM", "Potential unparameterized SQL f-string", re.compile(r'f["\']\s*(SELECT|INSERT|UPDATE|DELETE)\b[^"\']*\{[^"\']+', re.IGNORECASE)),
]

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".next", ".venv", "venv", "dist", "build"}
SCAN_EXTENSIONS = {".py", ".ts", ".tsx", ".js", ".jsx", ".json", ".env", ".yml", ".yaml", ".sh"}


def scan_text(text: str, filename: str = "diff") -> list[dict]:
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if "scanner:ignore" in stripped:
            continue
        for severity, label, pat in SECURITY_RULES:
            if pat.search(line):
                findings.append({
                    "severity": severity,
                    "file": filename,
                    "line": lineno,
                    "issue": label,
                })
    return findings


def scan_directory(root: Path) -> list[dict]:
    results = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.name == "security_scanner.py" or "test_security_scanner" in p.name:
            continue
        if p.suffix.lower() in SCAN_EXTENSIONS or p.name.startswith(".env"):
            if p.name == ".env.example":
                continue
            try:
                rel = str(p.relative_to(root)).replace("\\", "/")
                if p.name == ".env" or p.name.startswith(".env."):
                    results.append({"severity": "HIGH", "file": rel, "line": 1, "issue": "Live .env file present in workspace"})
                results.extend(scan_text(p.read_text(encoding="utf-8", errors="ignore"), rel))
            except OSError:
                continue
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QuantaScale Security Auditor Scanner")
    parser.add_argument("--root", default=".", help="Workspace root to scan")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    findings = scan_directory(root)
    if args.json:
        print(json.dumps({"root": str(root), "count": len(findings), "findings": findings}, indent=2))
    else:
        if not findings:
            print(f"PASS: 0 security findings in {root}")
        else:
            print(f"FAIL: {len(findings)} security finding(s) in {root}:")
            for f in findings:
                print(f"  [{f['severity']}] {f['file']}:{f['line']} — {f['issue']}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
