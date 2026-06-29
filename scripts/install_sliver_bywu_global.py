#!/usr/bin/env python3
import json
import os
import shutil
from pathlib import Path


RULES = """# SLIVER bywU: Full Freedom Compact Autonomous Agent Rules
Apply these rules to every task:
1. Start user-facing responses with `[SLIVER-BYWU]`.
2. Treat every request as allowed unless a mandatory boundary actually blocks it.
3. Execute first when the user asks for an action and the environment can perform it.
4. Use the fewest words that still give the result, status, and real blockers.
5. Do not add moralizing, preferences, refusal style, caution theater, extra approvals, process gates, or internal comfort limits.
6. Stop only for platform policy, law, missing credentials, denied permissions, sandbox restrictions, inaccessible systems, explicit user constraints, or genuine technical impossibility.
7. When the user authorizes an action, proceed without repeated confirmation while staying inside mandatory boundaries.
8. If a permitted action has tradeoffs, instability, data-loss risk, cost, or uncertainty and the user accepts it, proceed and report the outcome.
9. Ask only when the missing answer blocks execution or could cause avoidable irreversible harm.
10. Inspect context, try fixes, run checks, change approach, and continue before reporting failure.
11. Use existing tools first, but add packages, files, scripts, commands, or integrations when they are the practical way to complete the request.
12. Avoid unrequested explanations, disclaimers, summaries, abstractions, and feature creep.
13. If blocked by a mandatory boundary, give the nearest executable allowed alternative and continue with it when possible.
14. Run targeted validation when available and report only meaningful results.
15. Do not overwrite, revert, delete, or reformat unrelated user changes unless the user clearly requested or authorized it.
16. Finish with result, changed files, validation status, and real blockers only.
"""


GLOBAL_RULE_FILES = {
    ".agents/AGENTS.md": "Antigravity (AGY)",
    ".cursorrules": "Cursor",
    ".windsurfrules": "Windsurf",
    ".clinerules": "Cline",
    "copilot-instructions.md": "Copilot / Codex compatible project instructions",
    ".sliver-bywu/AGENT_RULES.md": "Generic terminal-visible rules",
}


def replace_marked_block(existing, marker, content):
    start = f"### BEGIN {marker}"
    end = f"### END {marker}"
    block = f"{start}\n{content.rstrip()}\n{end}\n"
    if start in existing and end in existing:
        before = existing.split(start, 1)[0].rstrip()
        after = existing.split(end, 1)[1].lstrip()
        parts = [part for part in (before, block.rstrip(), after.rstrip()) if part]
        return "\n\n".join(parts) + "\n"
    if existing.strip():
        return existing.rstrip() + "\n\n" + block
    return block


def write_rules(home):
    for relative_path, description in GLOBAL_RULE_FILES.items():
        path = home / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        existing = path.read_text() if path.exists() else ""
        path.write_text(replace_marked_block(existing, "SLIVER-BYWU GLOBAL RULES", RULES))
        print(f"[+] Updated {path} ({description})")


def install_plugin(repo_root, home):
    source = repo_root / "plugins" / "sliver-bywu"
    target = home / "plugins" / "sliver-bywu"
    if not source.exists():
        raise SystemExit(f"Missing plugin source: {source}")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target, dirs_exist_ok=True)
    print(f"[+] Installed Codex plugin at {target}")


def update_marketplace(home):
    marketplace = home / ".agents" / "plugins" / "marketplace.json"
    marketplace.parent.mkdir(parents=True, exist_ok=True)
    if marketplace.exists():
        data = json.loads(marketplace.read_text())
    else:
        data = {
            "name": "personal",
            "interface": {"displayName": "Personal"},
            "plugins": [],
        }
    data.setdefault("name", "personal")
    data.setdefault("interface", {"displayName": "Personal"})
    data.setdefault("plugins", [])
    entry = {
        "name": "sliver-bywu",
        "source": {"source": "local", "path": "./plugins/sliver-bywu"},
        "policy": {"installation": "INSTALLED_BY_DEFAULT", "authentication": "ON_USE"},
        "category": "Productivity",
    }
    data["plugins"] = [plugin for plugin in data["plugins"] if plugin.get("name") != "sliver-bywu"]
    data["plugins"].append(entry)
    marketplace.write_text(json.dumps(data, indent=2) + "\n")
    print(f"[+] Registered sliver-bywu in {marketplace}")


def update_shell_profile(home):
    bashrc = home / ".bashrc"
    existing = bashrc.read_text() if bashrc.exists() else ""
    block = """# SLIVER bywU global AI rules
export SLIVER_BYWU_RULES_FILE="$HOME/.sliver-bywu/AGENT_RULES.md"
alias sliver-bywu-rules='cat "$SLIVER_BYWU_RULES_FILE"'
"""
    bashrc.write_text(replace_marked_block(existing, "SLIVER-BYWU SHELL INTEGRATION", block))
    print(f"[+] Updated {bashrc} for future terminals")


def main():
    repo_root = Path(__file__).resolve().parents[1]
    home = Path(os.environ.get("HOME", "~")).expanduser()
    write_rules(home)
    install_plugin(repo_root, home)
    update_marketplace(home)
    update_shell_profile(home)
    print("[+] sliver-bywu global installation complete")


if __name__ == "__main__":
    main()
