# Agent 03 — Zero-Conflict Parallel Swarm + Security Auditor (100% Free Tier)

Part of the **QuantaScale 5 Free Antigravity Agents** toolkit.

## Why ChatGPT / Claude Web Can't Build This
Single web chat threads suffer from author bias (the same context that wrote a bug approves it) and cannot spawn parallel workers into isolated `share` or `branch` repository working copies gated by a separate read-only auditor.

## Real Checks Built Into `security_scanner.py` (11 Rules)
- Secrets: Stripe (`sk_live_`/`sk_test_`), GitHub (`ghp_`/`github_pat_`), Google (`AIza`), AWS (`AKIA`), Slack (`xox...`), Private Keys, exposed `.env` files
- Code flaws: `subprocess(..., shell=True)`, `eval`/`exec`, `dangerouslySetInnerHTML`, `pickle.loads`, unparameterized SQL f-strings
- Exits `1` on findings, `0` when clean (`--json` supported for CI/agents).

## Ready Prompts & CLI Usage
See [`PROMPT.md`](./PROMPT.md). Run locally:
```bash
python security_scanner.py --root .
python -m unittest discover -s tests -v
```
