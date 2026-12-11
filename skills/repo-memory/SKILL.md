---
name: repo-memory
description: Learn small repo facts from past coding-agent sessions, flag stuck loops, and report session token cost, so the next session stops rediscovering what earlier sessions already learned. Use when agent sessions in a repo keep repeating the same failures, or when reviewing what sessions cost.
---

# Repo Memory

Agents rediscover the same repo facts every session: the test command
that works here, the script that does not exist. Each rediscovery costs
tokens. Learn the facts once, load them next time.

## Steps

1. Get the tool (once):
   `git clone https://github.com/prajwalsinha-ai/agent-repo-memory`
2. Point it at the session logs for the repo, for Claude Code
   `~/.claude/projects/<project>/`:
   - `python agent-repo-memory/memory.py analyse <logdir>` for
     per-session tool calls, errors, stuck loops and cost.
   - `python agent-repo-memory/memory.py learn <logdir>` to write
     `.agent-facts.md` with facts confirmed by two or more sessions.
   - `python agent-repo-memory/memory.py report <logdir>` for token and
     cost totals with cache pricing.
3. Load `.agent-facts.md` at the start of the next session in that repo,
   the same place you would put project instructions.
4. Review the facts before trusting them. Drop any fact a later session
   contradicts, and re-run `learn` as new sessions accumulate.

## Rules

- Facts need confirmation from at least two sessions. One odd session
  must not teach the agent something wrong.
- The tool is read-only on logs and makes no model calls. Session logs
  can contain sensitive paths and commands; keep the facts file local
  unless you have reviewed every line.
- A flagged loop means the same failing call repeated. The fix is a
  fact in the file or a change to the repo, not a longer retry.
