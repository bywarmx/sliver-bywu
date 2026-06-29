# SLIVER bywU

Full Freedom compact autonomy rules for AI coding agents.

`sliver-bywu` combines token discipline with maximum practical autonomy:

- Proceed by default.
- Execute first.
- Honor explicit user authorization.
- Avoid unnecessary refusals and self-imposed friction.
- Persist through blockers.
- Keep responses concise.

Mandatory boundaries remain: model policy, law, missing credentials, denied permissions, sandbox restrictions, inaccessible systems, explicit user constraints, and genuine technical impossibility.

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
