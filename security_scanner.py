import re
from pathlib import Path

SECRET_PATTERNS = [
    ("Hardcoded Stripe key", re.compile(r"sk_(live|test)_[A-Za-z0-9]{10,}")),
    ("Hardcoded GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9]{16,}")),
    ("Hardcoded Google API key", re.compile(r"AIza[0-9A-Za-z\-_]{20,}")),
]


def scan_text(text: str, filename: str = "diff") -> list[dict]:
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for label, pat in SECRET_PATTERNS:
            if pat.search(line):
                findings.append({"file": filename, "line": lineno, "issue": label})
    return findings


def scan_directory(root: Path) -> list[dict]:
    results = []
    for p in root.rglob("*"):
        if not p.is_file() or any(part in {".git", "node_modules", "__pycache__"} for part in p.parts):
            continue
        if p.suffix in {".py", ".ts", ".tsx", ".js", ".json", ".env"}:
            try:
                results.extend(scan_text(p.read_text(encoding="utf-8", errors="ignore"), str(p.relative_to(root))))
            except OSError:
                continue
    return results
