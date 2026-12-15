#!/usr/bin/env python3
"""Build native Codex packages from shared skills, agents, principles and hooks.

No installed cache is edited. Output directories must be empty or freshly scaffolded.
"""
import argparse
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]


def build(layer, output):
    source = ROOT / "plugins" / layer
    manifest = json.loads((source / ".claude-plugin/plugin.json").read_text())
    target = output / manifest["name"]
    # Refuse to merge new artifacts into an old build with potentially stale hooks.
    if target.exists() and any(p.name not in (".codex-plugin", "skills") or
                               (p.name == "skills" and any(p.iterdir())) for p in target.iterdir()):
        raise SystemExit("Output contains an earlier build; choose a fresh output directory")
    target.mkdir(parents=True, exist_ok=True)
    for name in ("skills", "agents", "principles", "docs", "hook-templates", "hooks", "adapters"):
        if (source / name).exists():
            shutil.copytree(source / name, target / name, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    native = json.loads((source / "adapters/codex/plugin.json").read_text())
    native["version"] = manifest["version"]
    (target / ".codex-plugin").mkdir(exist_ok=True)
    (target / ".codex-plugin/plugin.json").write_text(json.dumps(native, indent=2) + "\n")
    if (source / "hooks/hooks.json").exists():
        wiring = json.loads((source / "hooks/hooks.json").read_text())
        for event, groups in wiring["hooks"].items():
            for group in groups:
                for hook in group["hooks"]:
                    if hook["type"] != "command":
                        raise ValueError("No automatic translation for non-command hooks")
                    match = re.fullmatch(r'bash "\$\{CLAUDE_PLUGIN_ROOT\}/hooks/scripts/([\w-]+\.sh)"', hook["command"])
                    if not match:
                        raise ValueError("Unrecognized shared hook command")
                    hook["command"] = ('python3 "${PLUGIN_ROOT}/adapters/codex/hook_bridge.py" ' + match[1])
                    hook["timeout"] = 60
        (target / "hooks/hooks.json").write_text(json.dumps(wiring, indent=2) + "\n")
    # Native skill entry points expose the shared review roles. The original agent
    # instruction remains the only methodology source; no assumed Claude Task tool.
    for agent in sorted((source / "agents").glob("*.md")):
        match = re.search(r"^description:\s*(.+)$", agent.read_text(), re.M)
        description = match[1].strip().strip('"') if match else "Run the " + agent.stem + " review"
        skill = target / "skills" / agent.stem
        if skill.exists():
            raise ValueError("Agent/skill name collision: " + agent.stem)
        skill.mkdir()
        (skill / "SKILL.md").write_text(
            "---\nname: " + agent.stem + "\ndescription: " + json.dumps(description) + "\n---\n\n"
            "Read and follow [the shared review role](../../agents/" + agent.name + ").\n"
            "Resolve its project artifacts through dotclaude.yml. Use tools actually available.\n"
            "If delegation is permitted and useful, give a reviewer this same source; otherwise\n"
            "perform the review inline and disclose that it was not an independent review.\n"
            "Claude-specific tool names, model names and agent frontmatter do not configure Codex.\n")
    for skill in (target / "skills").glob("*/SKILL.md"):
        skill.write_text(skill.read_text() + "\nCodex: read [platform mapping](../../CODEX.md) once per session before using this skill.\n")
        agentdir = skill.parent / "agents"
        agentdir.mkdir(exist_ok=True)
        label = skill.parent.name.replace("-", " ").title()
        (agentdir / "openai.yaml").write_text(
            "interface:\n  display_name: " + json.dumps(label) +
            "\n  short_description: " + json.dumps("Use the dotclaude " + label + " workflow.") +
            "\npolicy:\n  allow_implicit_invocation: true\n")
    shutil.copy2(ROOT / "docs/codex.md", target / "CODEX.md")
    shutil.copy2(ROOT / "docs/codex-installation.md", target / "codex-installation.md")
    for name in ("LICENSE",):
        if (ROOT / name).exists():
            shutil.copy2(ROOT / name, target / name)
    print(str(target))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    for layer in ("core", "design"):
        build(layer, args.output.expanduser().resolve())
