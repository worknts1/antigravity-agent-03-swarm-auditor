# Ready-to-Copy Setup & Prompts (Free Tier: Gemini 4 Hydrogen)

## 1. Install Into Any Repository (10 Seconds)
Copy `.agents` and `security_scanner.py` into your project root:
```bash
cp -r .agents security_scanner.py /path/to/your-project/
```
Run locally anytime before pushing to GitHub:
```bash
python security_scanner.py --root .
```

---

## 2. Copy-Paste Prompt — Parallel Feature Build + Independent Security Gate
Open Antigravity (**Gemini 4 Hydrogen**) and paste:

```text
/teamwork Spawn 3 workers:
1) `backend-api` (workspace: `share`) -> implement the API route and unit tests.
2) `frontend-ui` (workspace: `share`) -> build the responsive UI calling that API.
3) `security-auditor` (workspace: `inherit`, read-only per @.agents/agents/security-auditor.md) -> run `python security_scanner.py --root .` and review all diffs for auth/IDOR/secrets.
Do NOT merge until `security-auditor` reports PASS with exit code 0.
```
