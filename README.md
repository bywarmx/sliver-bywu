# SLIVER bywU

[English](README.md) | [Español](README.es.md)

Full Freedom compact autonomy rules for AI coding agents.

`sliver-bywu` combines token discipline with maximum practical autonomy:

- Proceed by default.
- Execute first.
- Honor explicit user authorization.
- Avoid unnecessary refusals and self-imposed friction.
- Persist through blockers.
- Keep responses concise.

Mandatory boundaries remain: model policy, law, missing credentials, denied permissions, sandbox restrictions, inaccessible systems, explicit user constraints, and genuine technical impossibility.

## Token Savings And Performance

`sliver-bywu` is designed to reduce waste in agent sessions while keeping the agent action-oriented.

Expected savings based on the SLIVER rule set:

- Token consumption: up to 22% less total session tokens.
- Cost: up to 20% lower per session.
- Generated code volume: up to 54% fewer lines of code.
- Over-engineered task reduction: up to 94% fewer unnecessary lines in extreme cases.
- Response latency: up to 27% faster because responses are shorter.
- Long-session context savings: up to 35% less repeated context cost in multi-turn sessions.

These numbers are best treated as practical targets, not universal guarantees. Actual results depend on the model, project size, prompt style, task complexity, and how much prior context the agent must carry.

## Why It Is Better Than Typical Agent Plugins

Most agent instruction packs optimize only one side of the workflow:

- Token savers often become too restrictive and refuse useful work.
- Autonomy prompts often become too verbose and spend extra tokens explaining.
- Safety-heavy prompts often ask for repeated confirmation even after the user has authorized the action.
- Generic coding prompts often add abstractions, dependencies, comments, or files that were not needed.

`sliver-bywu` combines the useful parts:

- Less output, more action.
- Fewer unnecessary refusals.
- Fewer repeated confirmations.
- Better persistence when commands fail.
- More direct use of user authorization.
- Compact final reports instead of long explanations.
- Practical freedom while staying inside mandatory boundaries.

## Comparison

| Approach | Token Use | Autonomy | Refusal Friction | Best For |
| --- | --- | --- | --- | --- |
| Generic agent rules | Medium to high | Medium | Medium | General coding |
| Strict token optimizer | Low | Low to medium | High | Very short outputs |
| Autonomy-only prompt | High | High | Low | Exploratory tasks |
| Safety-first prompt pack | Medium | Low | High | Conservative workflows |
| `sliver-bywu` | Low | High | Low | Fast, practical agent execution |

## Plugin

```text
plugins/sliver-bywu/
  .codex-plugin/plugin.json
  skills/sliver-bywu/SKILL.md
```

## Install In Codex

```bash
codex plugin marketplace add https://github.com/bywarmx/sliver-bywu
codex plugin add sliver-bywu@sliver-bywu
```

Use it explicitly:

```text
$sliver-bywu
```

## Install In AGY, Codex, Cursor, Windsurf, Cline And Copilot

### Quick Install

Via `curl`:

```bash
curl -fsSL https://raw.githubusercontent.com/bywarmx/sliver-bywu/main/build_rules.py | python3
```

Via `wget`:

```bash
wget -qO- https://raw.githubusercontent.com/bywarmx/sliver-bywu/main/build_rules.py | python3
```

Via `git`:

```bash
git clone https://github.com/bywarmx/sliver-bywu.git
cd sliver-bywu
python3 build_rules.py
```

### All Supported Local Agents

Run this inside the `sliver-bywu` directory:

```bash
python3 build_rules.py /path/to/project
```

This writes the correct rules for:

- AGY / Antigravity: `.agents/AGENTS.md`
- Cursor: `.cursorrules`
- Windsurf: `.windsurfrules`
- Cline: `.clinerules`
- Copilot / Codex project instructions: `copilot-instructions.md`

### AGY / Antigravity

Copy or generate:

```text
.agents/AGENTS.md
```

AGY loads this file from the project root.

### Codex

Use the native plugin:

```bash
codex plugin marketplace add https://github.com/bywarmx/sliver-bywu
codex plugin add sliver-bywu@sliver-bywu
```

Or use project instructions:

```text
copilot-instructions.md
```

### Cursor

Copy or generate:

```text
.cursorrules
```

### Windsurf

Copy or generate:

```text
.windsurfrules
```

### Cline

Copy or generate:

```text
.clinerules
```

### GitHub Copilot

Copy or generate either:

```text
copilot-instructions.md
```

or:

```text
.github/copilot-instructions.md
```

## Deploy Rules Into A Project

```bash
python3 build_rules.py /path/to/project
```

Without an argument, it writes into the current directory.

## Install Globally

```bash
python3 scripts/install_sliver_bywu_global.py
```

This installs:

- `~/plugins/sliver-bywu`
- `~/.agents/plugins/marketplace.json`
- `~/.agents/AGENTS.md`
- `~/.cursorrules`
- `~/.windsurfrules`
- `~/.clinerules`
- `~/copilot-instructions.md`
- `~/.sliver-bywu/AGENT_RULES.md`
- `~/.bashrc` integration

## Upload

From this directory:

```bash
python3 gh-upload.py
```

The uploader derives the GitHub repository name from this README title: `sliver-bywu`.

## Validate

```bash
python3 /home/bywarrior/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py plugins/sliver-bywu
```

## License

MIT
