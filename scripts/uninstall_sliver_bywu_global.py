#!/usr/bin/env python3
import json
import os
import shutil
from pathlib import Path

GLOBAL_RULE_FILES = {
    ".agents/AGENTS.md": "Antigravity (AGY)",
    ".cursorrules": "Cursor",
    ".windsurfrules": "Windsurf",
    ".clinerules": "Cline",
    "copilot-instructions.md": "Copilot / Codex compatible project instructions",
}

def remove_marked_block(existing, marker):
    start = f"### BEGIN {marker}"
    end = f"### END {marker}"
    if start in existing and end in existing:
        before = existing.split(start, 1)[0].rstrip()
        after = existing.split(end, 1)[1].lstrip()
        parts = [part for part in (before, after) if part]
        if parts:
            return "\n\n".join(parts) + "\n"
        return ""
    return existing

def clean_rules(home):
    for relative_path, description in GLOBAL_RULE_FILES.items():
        path = home / relative_path
        if path.exists():
            existing = path.read_text()
            cleaned = remove_marked_block(existing, "SLIVER-BYWU GLOBAL RULES")
            if not cleaned.strip():
                try:
                    path.unlink()
                    print(f"[-] Deleted empty rules file: {path} ({description})")
                except Exception as e:
                    print(f"[!] Error deleting {path}: {e}")
            else:
                try:
                    path.write_text(cleaned)
                    print(f"[-] Removed sliver-bywu rules from {path} ({description})")
                except Exception as e:
                    print(f"[!] Error updating {path}: {e}")

    # Remove generic rules file and its directory
    sliver_dir = home / ".sliver-bywu"
    if sliver_dir.exists():
        try:
            shutil.rmtree(sliver_dir)
            print(f"[-] Removed directory {sliver_dir}")
        except Exception as e:
            print(f"[!] Error removing {sliver_dir}: {e}")

def remove_plugin(home):
    target = home / "plugins" / "sliver-bywu"
    if target.exists():
        try:
            shutil.rmtree(target)
            print(f"[-] Removed Codex plugin directory: {target}")
        except Exception as e:
            print(f"[!] Error removing plugin directory {target}: {e}")

def update_marketplace(home):
    marketplace = home / ".agents" / "plugins" / "marketplace.json"
    if marketplace.exists():
        try:
            data = json.loads(marketplace.read_text())
            if "plugins" in data:
                original_len = len(data["plugins"])
                data["plugins"] = [plugin for plugin in data["plugins"] if plugin.get("name") != "sliver-bywu"]
                if len(data["plugins"]) < original_len:
                    marketplace.write_text(json.dumps(data, indent=2) + "\n")
                    print(f"[-] Deregistered sliver-bywu from {marketplace}")
        except Exception as e:
            print(f"[!] Error updating marketplace {marketplace}: {e}")

def update_shell_profile(home):
    bashrc = home / ".bashrc"
    if bashrc.exists():
        try:
            existing = bashrc.read_text()
            cleaned = remove_marked_block(existing, "SLIVER-BYWU SHELL INTEGRATION")
            bashrc.write_text(cleaned)
            print(f"[-] Removed sliver-bywu shell integration from {bashrc}")
        except Exception as e:
            print(f"[!] Error updating {bashrc}: {e}")

def main():
    home = Path(os.environ.get("HOME", "~")).expanduser()
    clean_rules(home)
    remove_plugin(home)
    update_marketplace(home)
    update_shell_profile(home)
    print("[-] sliver-bywu global uninstallation complete")

if __name__ == "__main__":
    main()
