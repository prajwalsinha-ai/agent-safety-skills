---
name: secrets-scan
description: Scan AI agent setups, skill files, MCP configs, prompts and .env files for leaked API keys, tokens, passwords and over-broad permissions. Use before committing agent configuration, sharing a skill or MCP config, or auditing a repo an agent will run in.
---

# Secrets Scan

Agent setups collect credentials: API keys in MCP configs, tokens in
`.env` files, passwords pasted into skill files. One commit can publish
all of them.

## Steps

1. Get the scanner (once):
   `git clone https://github.com/prajwalsinha-ai/agent-secrets-scanner`
2. Scan the target:
   `python agent-secrets-scanner/scanner.py <path>`
   Add `--json` for machine-readable output.
3. Read the exit code: `0` clean, `1` findings, `2` error.
4. For each finding, report the file, line and rule id only. Never print
   the secret value itself, not even partially, into the conversation,
   a commit message or a log.
5. Fix in this order:
   - Move the secret to an environment variable or a secret manager and
     reference it, never inline it.
   - If the secret was ever committed or shared, treat it as leaked:
     rotate it at the provider first, then clean the file. Deleting the
     line does not un-leak it; git history keeps it.
   - Add the file pattern to `.gitignore` so it cannot be committed
     again.
6. Re-scan and confirm exit code `0` before committing.

## Rules

- Over-broad permissions are findings too: a token with delete or admin
  scope where read-only would do is a risk even if it never leaks.
- Test fixtures must use obviously fake values built at runtime, never
  real-looking keys. Secret scanners at GitHub will flag them, and real
  ones must never be fixtures.
- If you find a live secret in someone else's public repo, do not use
  it. Tell the owner privately if you can, and move on.
