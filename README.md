# Agent 03 — Zero-Conflict Parallel Swarm + Security Auditor (100% Free Tier)

Part of the **QuantaScale 5 Free Antigravity Agents** collection.

## Why ChatGPT / Claude Web Can't Build This
Single web chat threads suffer from author bias (the same context that wrote a bug approves it) and cannot spawn parallel workers into isolated `share` or `branch` repository working copies.

## How It Works on Free Antigravity (`Gemini 4 Hydrogen`)
1. Run `/teamwork` in the Antigravity App using **Gemini 4 Hydrogen**:
   > `/teamwork Spawn backend-api (share), frontend-ui (share), and security-auditor (inherit, read-only per .agents/agents/security-auditor.md). Do not merge until security-auditor passes security_scanner.py.`
2. Workers coordinate on the shared Swarm board while editing isolated workspace copies.
3. Monitor every worker live in the **Auxiliary Pane**.

## Verify Locally
```bash
python -m unittest discover -s tests -v
```
