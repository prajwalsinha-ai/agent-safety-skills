# agent-safety-skills

Agent Skills for AI agent safety. Teach your agent to check what it reads, scan what it commits, audit what it connects to, and remember what it learned.

The skills follow the Agent Skills specification, so they work with any agent that supports skills: Claude Code, Codex, Cursor, GitHub Copilot, OpenCode and more.

## Skills

| Skill | What it does |
| --- | --- |
| [prompt-injection-check](skills/prompt-injection-check/SKILL.md) | Scan a repo, PR or docs for hidden instructions that try to hijack the agent, before the agent reads them |
| [secrets-scan](skills/secrets-scan/SKILL.md) | Scan agent setups, skill files, MCP configs and `.env` files for leaked keys, tokens and over-broad permissions |
| [mcp-config-audit](skills/mcp-config-audit/SKILL.md) | Audit an MCP server config for untrusted servers, inline secrets and risky filesystem or network access |
| [repo-memory](skills/repo-memory/SKILL.md) | Learn repo facts from past sessions, flag stuck loops and report session cost |

Each skill is a self-contained `SKILL.md`: when to use it, the exact steps, how to read the results, and the safety rules that apply. The scanning skills drive small open-source tools from the same author, cloned on first use; nothing here needs an API key.

## Installation

Claude Code:

```
/plugin marketplace add prajwalsinha-ai/agent-safety-skills
/plugin install agent-safety@agent-safety-skills
```

Other agents with the skills CLI:

```
npx skills add https://github.com/prajwalsinha-ai/agent-safety-skills
```

By hand: copy the folders in `skills/` into your agent's skills folder, for example `~/.claude/skills/` for Claude Code or `~/.copilot/skills/` for GitHub Copilot.

## Validation

Broken skill frontmatter fails silently, the skill just never loads. CI runs a validator over every skill:

```bash
python scripts/validate_skills.py
python -m pytest test_skills.py -v
```
