#!/usr/bin/env python3
"""Translate Codex events to the shared Claude hook contract, without trusting hooks.

The adapter only changes transport, paths and feedback. Policy stays in hooks/scripts.
Patch targets include both sides of a move. Unsupported patch input fails closed.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "hooks" / "scripts"


def git(cwd, *args):
    result = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ""


def project_root(cwd):
    """Nearest config, or config above the main checkout of a linked worktree."""
    for base in (cwd,):
        for parent in (base, *base.parents):
            if (parent / "dotclaude.yml").is_file():
                return parent
    common = git(cwd, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if common:
        base = Path(common).parent
        for parent in (base, *base.parents):
            if (parent / "dotclaude.yml").is_file():
                return parent
    return cwd


def cfg(project, key, default=""):
    return subprocess.check_output(
        [sys.executable, str(SCRIPTS / "_read_dotclaude_yml.py"),
         str(project / "dotclaude.yml"), key, default], text=True).strip()


def target_path(value, cwd):
    if not value or "\n" in value or "\r" in value:
        raise ValueError("invalid patch path")
    path = Path(value)
    return str((path if path.is_absolute() else cwd / path).resolve())


def patch_files(command, cwd):
    """Parse file sections; keep hunks for conservative memory preview.

    Post hooks inspect disk, never the proposed payload. Update previews use exact
    context only: an ambiguous memory edit is refused rather than trusting old metadata.
    """
    lines = command.strip().splitlines()
    if not lines or lines[0] != "*** Begin Patch" or lines[-1] != "*** End Patch":
        raise ValueError("expected Begin Patch / End Patch")
    files = []
    current = None
    for line in lines[1:-1]:
        match = re.fullmatch(r"\*\*\* (Add|Update|Delete) File: (.+)", line)
        if match:
            current = {"op": match[1], "path": target_path(match[2], cwd), "lines": []}
            files.append(current)
        elif line.startswith("*** Move to: "):
            if not current or current["op"] != "Update" or "move" in current:
                raise ValueError("invalid move")
            current["move"] = target_path(line[len("*** Move to: "):], cwd)
        elif current and (line.startswith(("+", "-", " ", "@@")) or
                          line == "*** End of File" or line == ""):
            current["lines"].append(line)
        else:
            raise ValueError("unrecognized patch section")
    if not files:
        raise ValueError("patch has no files")
    return files


def preview(item):
    if item["op"] == "Delete":
        return ""
    if item["op"] == "Add":
        if any(not line.startswith("+") for line in item["lines"]):
            raise ValueError("invalid Add File body")
        return "\n".join(line[1:] for line in item["lines"]) + "\n"
    old = Path(item["path"]).read_text().splitlines()
    groups, group = [], []
    for line in item["lines"]:
        if line.startswith("@@"):
            if group:
                groups.append(group)
            group = []
        elif line != "*** End of File":
            group.append(line or " ")
    if group:
        groups.append(group)
    cursor, result = 0, []
    for group in groups:
        before = [line[1:] for line in group if line[0] in " -"]
        after = [line[1:] for line in group if line[0] in " +"]
        positions = [i for i in range(cursor, len(old) - len(before) + 1)
                     if old[i:i + len(before)] == before]
        if len(positions) != 1:
            raise ValueError("memory patch context is ambiguous; use a complete replacement")
        start = positions[0]
        result.extend(old[cursor:start])
        result.extend(after)
        cursor = start + len(before)
    result.extend(old[cursor:])
    return "\n".join(result) + "\n"


def run_script(name, payload, project, cwd, env):
    local_env = dict(env, CLAUDE_PROJECT_DIR=str(project))
    if name in ("git-context-sessionstart.sh", "warn-uncommitted-on-clear.sh"):
        repo = cwd if git(cwd, "rev-parse", "--show-toplevel") else (
            project / cfg(project, "worktree.policedRepo", "."))
        local_env["CLAUDE_PROJECT_DIR"] = str(repo)
    return subprocess.run(["bash", str(SCRIPTS / name)], input=json.dumps(payload),
                          cwd=cwd, env=local_env, capture_output=True, text=True, timeout=25)


def main():
    name = sys.argv[1]
    allowed = {p.name for p in SCRIPTS.glob("*.sh") if not p.name.startswith("test-")}
    if name not in allowed:
        raise ValueError("unknown shared hook")
    payload = json.load(sys.stdin)
    event = payload["hook_event_name"]
    cwd = Path(payload.get("cwd") or os.getcwd()).resolve()
    project = project_root(cwd)
    # Untrusted IDs must never form a path, and Codex/Claude baselines must not collide.
    payload["session_id"] = "codex-" + hashlib.sha256(
        str(payload.get("session_id", "unknown")).encode()).hexdigest()[:24]
    env = dict(os.environ)
    env.setdefault("DOTCLAUDE_MEMORY_DIR", str(
        Path(env.get("CODEX_HOME", str(Path.home() / ".codex"))) / "memories"))
    calls = [payload]
    if payload.get("tool_name") == "apply_patch":
        calls = []
        for item in patch_files(payload["tool_input"]["command"], cwd):
            for path in dict.fromkeys([item["path"], item.get("move", item["path"])]):
                body = ""
                if name == "check-assistant-memory-write.sh":
                    memory = Path(env["DOTCLAUDE_MEMORY_DIR"]).resolve()
                    if item["op"] == "Delete":
                        continue  # Removing a misplaced note is allowed; worktree guard still runs.
                    if Path(path).is_relative_to(memory) or "/.claude/projects/" in path:
                        body = preview(item)
                calls.append(dict(payload, tool_name="Write", tool_input={
                    "file_path": path, "content": body}))
    elif payload.get("tool_name") in ("exec_command", "Bash"):
        inp = payload.get("tool_input", {})
        payload["tool_name"] = "Bash"
        payload["tool_input"] = dict(inp, command=inp.get("command", inp.get("cmd", "")))
    messages, code = [], 0
    if event == "SessionStart":
        # Seed before the first shell command, so its first write is observable.
        for baseline in ("check-main-checkout-bash-write.sh", "check-assistant-memory-bash-write.sh"):
            result = run_script(baseline, payload, project, cwd, env)
            if result.returncode not in (0, 2):
                raise RuntimeError("could not seed shell baseline")
            if result.stderr.strip():
                messages.append(result.stderr.strip())
    for call in calls:
        try:
            result = run_script(name, call, project, cwd, env)
        except subprocess.TimeoutExpired:
            if event != "Stop":
                raise
            # Stop exit 2 creates a new prompt. Only a policy finding should
            # continue the turn. Never include the command or the response.
            print(json.dumps({"systemMessage": "dotclaude: delivery check timed out. "
                                               "Delivery claims remain unverified."}))
            return 0
        if result.returncode not in (0, 2):
            raise RuntimeError("shared hook failed: " + name)
        code = max(code, result.returncode)
        if result.stderr.strip():
            messages.append(result.stderr.strip())
        if result.stdout.strip():
            out = json.loads(result.stdout)
            context = out.get("additionalContext") or out.get("hookSpecificOutput", {}).get("additionalContext")
            if context:
                messages.append(context)
    if code == 2 and event in ("PreToolUse", "Stop"):
        print("\n".join(messages), file=sys.stderr)
        return 2
    if messages:
        if event == "SessionEnd":
            print("\n".join(messages), file=sys.stderr)
        elif event == "Stop":
            print(json.dumps({"systemMessage": "\n".join(messages)}))
        else:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": event,
                                                    "additionalContext": "\n".join(messages)}}))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError, RuntimeError, subprocess.SubprocessError) as exc:
        # Never echo input or exception values that may contain command credentials.
        print("dotclaude Codex hook failed (" + type(exc).__name__ +
              "); inspect the adapter before continuing.", file=sys.stderr)
        sys.exit(2)
