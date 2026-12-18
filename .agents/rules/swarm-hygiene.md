---
trigger: always_on
---

# Swarm Isolation & Verification Rules

- Coding workers editing in parallel MUST use `share` or `branch` workspaces (`inherit` is read-only/verifiers only).
- Assign non-overlapping file slices per worker.
- Never self-approve: route finished diffs through `security-auditor` before merging.
