---
name: mcp-config-audit
description: Audit an MCP server configuration for over-broad permissions, untrusted servers, inline secrets and risky filesystem or network access before connecting it to an agent. Use when adding a new MCP server, reviewing a shared config, or hardening an existing agent setup.
---

# MCP Config Audit

Every MCP server is code your agent runs with your permissions. Audit the
config before connecting, the way you would review a dependency.

## Checklist

For each server in the config, answer:

1. **Provenance.** Who publishes it? Is the package name exactly the
   official one, or a lookalike? When was it last updated, and does the
   repository look maintained?
2. **Command.** What actually runs? A pinned version (`@1.2.3`) beats
   `@latest`, which silently changes code under you. Shell wrappers and
   `curl | sh` installs are red flags.
3. **Secrets.** Are keys inline in the config? They belong in
   environment variables or a secret manager. Which scopes do the tokens
   carry, and is read-only enough?
4. **Filesystem.** Which directories can it reach? A server that only
   needs one project folder should not get your whole home directory.
5. **Network.** Does it need internet access? To which hosts? A local
   file tool phoning home is a finding.
6. **Tools.** List the tools it exposes. Write and delete tools deserve
   more scrutiny than read tools. Can individual tools be disabled?
7. **Data flow.** What leaves the machine: file contents, prompts,
   environment variables? Would you send that data to this publisher
   directly?

## Output

Report per server: verdict (connect, connect with changes, do not
connect), the findings behind it, and the smallest config change that
fixes each finding. Prefer least privilege: narrower folders, read-only
tokens, pinned versions, disabled write tools.

## Rules

- Never paste secret values from the config into the report. Name the
  variable, not the value.
- A popular server is not automatically a safe one. Check the exact
  package and version you are about to run.
- Re-audit after upgrades. A server that was safe at one version can add
  tools, scopes or network calls in the next.
