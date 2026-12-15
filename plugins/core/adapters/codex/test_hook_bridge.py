"""Behavior tests on real repositories; no user repo, memory or credentials used."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PLUGIN = Path(os.environ.get("DOTCLAUDE_TEST_PLUGIN", str(Path(__file__).resolve().parents[2])))
BRIDGE = PLUGIN / "adapters/codex/hook_bridge.py"


class BridgeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="dotclaude-adapter-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.repo = self.root / "app"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "Fixture")
        (self.repo / "code.py").write_text("x = 1\n")
        self.git("add", "code.py")
        self.git("commit", "-qm", "fixture")
        self.wt = self.root / "wt-feature"
        self.git("worktree", "add", "-qb", "feature", str(self.wt))
        (self.root / "dotclaude.yml").write_text(
            'worktree:\n  policedRepo: app\n  namePrefix: wt-\n  exempt:\n    - docs/*\n'
            'fileSize:\n  ceiling: 5\n  warn: 3\n'
            'memory:\n  allowTypes:\n    - user\n  allowScopes:\n    - universal\n'
            '  homes:\n    - "project knowledge -> docs/"\n'
            'delivery:\n  repo: app\n  mainBranch: main\n')
        self.memory = self.root / "native-memory"
        self.memory.mkdir()
        self.env = dict(os.environ, DOTCLAUDE_MEMORY_DIR=str(self.memory), PYTHONDONTWRITEBYTECODE="1")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True, capture_output=True, text=True)

    def hook(self, name, event="PreToolUse", patch=None, cwd=None, **extra):
        data = dict(hook_event_name=event, cwd=str(cwd or self.root), session_id="fixture",
                    tool_name="apply_patch", tool_input={"command": patch or self.patch("app/code.py")})
        data.update(extra)
        return subprocess.run([sys.executable, str(BRIDGE), name + ".sh"],
                              input=json.dumps(data), capture_output=True, text=True,
                              cwd=cwd or self.root, env=self.env)

    def patch(self, path, operation="Update", body="@@\n-x = 1\n+x = 2"):
        return "*** Begin Patch\n*** " + operation + " File: " + str(path) + "\n" + body + "\n*** End Patch\n"

    def test_main_block_and_worktree_allow(self):
        result = self.hook("check-main-checkout-edit")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("MAIN checkout", result.stderr)
        self.assertEqual((self.repo / "code.py").read_text(), "x = 1\n")
        self.assertEqual(self.hook("check-main-checkout-edit", patch=self.patch("wt-feature/code.py")).returncode, 0)

    def test_nested_cwd_and_exempt(self):
        self.assertEqual(self.hook("check-main-checkout-edit", cwd=self.repo, patch=self.patch("code.py")).returncode, 2)
        self.assertEqual(self.hook("check-main-checkout-edit", patch=self.patch("app/docs/new.md", "Add", "+text")).returncode, 0)

    def test_second_file_and_move_destination(self):
        patch = self.patch("wt-feature/code.py").replace("*** End Patch", "*** Add File: app/new.py\n+x\n*** End Patch")
        self.assertEqual(self.hook("check-main-checkout-edit", patch=patch).returncode, 2)
        patch = self.patch("wt-feature/code.py", body="*** Move to: app/new.py\n@@\n-x = 1\n+x = 2")
        self.assertEqual(self.hook("check-main-checkout-edit", patch=patch).returncode, 2)

    def test_delete_and_move_source(self):
        self.assertEqual(self.hook("check-main-checkout-edit", patch=self.patch("app/code.py", "Delete", "")).returncode, 2)
        patch = self.patch("app/code.py", body="*** Move to: wt-feature/new.py\n@@\n-x = 1\n+x = 2")
        self.assertEqual(self.hook("check-main-checkout-edit", patch=patch).returncode, 2)

    def test_symlink_resolves_to_main(self):
        (self.root / "alias").symlink_to(self.repo, target_is_directory=True)
        self.assertEqual(self.hook("check-main-checkout-edit", patch=self.patch("alias/code.py")).returncode, 2)

    def test_linked_worktree_outside_config_ancestry(self):
        with tempfile.TemporaryDirectory(prefix="dc-external-") as elsewhere:
            external = Path(elsewhere) / "wt-other"
            self.git("worktree", "add", "-qb", "other", str(external))
            self.assertEqual(self.hook("check-main-checkout-edit", cwd=external, patch=self.patch(self.repo / "code.py")).returncode, 2)

    def test_malformed_payload_is_not_a_pass(self):
        self.assertEqual(self.hook("check-main-checkout-edit", patch="not a patch").returncode, 2)

    def test_memory_new_note_requires_declaration(self):
        path = self.memory / "lesson.md"
        result = self.hook("check-assistant-memory-write", patch=self.patch(path, "Add", "+project lesson"))
        self.assertEqual(result.returncode, 2)
        self.assertIn("ASSISTANT MEMORY", result.stderr)
        self.assertEqual(self.hook("check-assistant-memory-write", patch=self.patch(path, "Add", "+---\n+type: user\n+---\n+prefers short answers")).returncode, 0)
        self.assertFalse(path.exists())

    def test_memory_update_cannot_reuse_removed_type(self):
        path = self.memory / "lesson.md"
        path.write_text("---\ntype: user\n---\npreference\n")
        patch = self.patch(path, body="@@\n ---\n-type: user\n+type: project\n ---\n preference")
        self.assertEqual(self.hook("check-assistant-memory-write", patch=patch).returncode, 2)

    def test_memory_ambiguous_update_fails_closed(self):
        path = self.memory / "lesson.md"
        path.write_text("type: user\nx\nx\n")
        self.assertEqual(self.hook("check-assistant-memory-write", patch=self.patch(path, body="@@\n-x\n+y")).returncode, 2)

    def test_post_checks_disk_and_redacts_secret(self):
        path = self.wt / "credential.py"
        synthetic = "ghp_" + "A" * 32
        path.write_text(synthetic + "\n")
        result = self.hook("check-secret-leak", "PostToolUse", patch=self.patch(path, "Add", "+different"))
        self.assertEqual(result.returncode, 0, result.stderr)
        context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("credential redacted", context)
        self.assertNotIn(synthetic, result.stdout + result.stderr)

    def test_file_ceiling_post_feedback(self):
        path = self.wt / "large.py"
        path.write_text("x\n" * 8)
        result = self.hook("check-file-size", "PostToolUse", patch=self.patch(path, "Add", "+x"))
        self.assertIn("ceiling: 5", json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"])

    def test_session_context_and_first_shell_write(self):
        result = self.hook("git-context-sessionstart", "SessionStart")
        self.assertIn("branch: main", json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"])
        (self.repo / "new.py").write_text("shell write\n")
        result = self.hook("check-main-checkout-bash-write", "PostToolUse", tool_name="Bash", tool_input={"command":"true"})
        self.assertIn("MAIN CHECKOUT WRITTEN", result.stdout)

    def test_native_memory_shell_write(self):
        self.hook("git-context-sessionstart", "SessionStart")
        (self.memory / "lesson.md").write_text("project lesson\n")
        result = self.hook("check-assistant-memory-bash-write", "PostToolUse", tool_name="Bash", tool_input={"command":"true"})
        self.assertIn("ASSISTANT MEMORY WRITTEN", result.stdout)

    def test_bash_git_safety(self):
        result = self.hook("check-git-safety", tool_name="Bash", tool_input={"command":"git reset --hard"})
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(self.hook("check-git-safety", tool_name="Bash", tool_input={"command":"git status --short"}).returncode, 0)

    def test_stop_claim_and_no_claim(self):
        (self.wt / "new.py").write_text("uncommitted\n")
        result = self.hook("check-delivery-claim", "Stop", cwd=self.wt, last_assistant_message="I committed the changes.")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("CLAIMED", result.stderr)
        self.assertEqual(self.hook("check-delivery-claim", "Stop", cwd=self.wt, last_assistant_message="Still investigating.").returncode, 0)

    def timeout_hook(self, name, event):
        # Run the real bridge and child with an immediate deadline. No sleep,
        # configuration override or test switch in the shipped hook.
        runner = """
import runpy, subprocess, sys
run = subprocess.run
def deadline(*args, **kwargs):
    kwargs['timeout'] = 0
    return run(*args, **kwargs)
subprocess.run = deadline
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
"""
        data = dict(hook_event_name=event, cwd=str(self.root), session_id="fixture",
                    last_assistant_message="Committed. Private fixture text.")
        return subprocess.run([sys.executable, "-c", runner, str(BRIDGE), name + ".sh"],
                              input=json.dumps(data), capture_output=True, text=True,
                              cwd=self.root, env=self.env)

    def test_stop_timeout_warns_without_a_continuation(self):
        result = self.timeout_hook("check-delivery-claim", "Stop")
        self.assertEqual(result.returncode, 0, result.stderr)
        warning = json.loads(result.stdout)
        self.assertTrue(warning["systemMessage"])
        self.assertNotIn("decision", warning)
        self.assertNotIn("Private fixture", result.stdout + result.stderr)
        self.assertEqual(result.stderr, "")

    def test_pre_tool_timeout_still_denies(self):
        result = self.timeout_hook("check-git-safety", "PreToolUse")
        self.assertEqual(result.returncode, 2)
        self.assertIn("TimeoutExpired", result.stderr)

    def test_repeated_stop_advisory_does_not_continue(self):
        (self.wt / "extra").touch()
        for code in (2, 2, 0):
            result = self.hook("check-delivery-claim", "Stop", cwd=self.wt,
                               last_assistant_message="Committed.")
            self.assertEqual(result.returncode, code, result.stderr)
        self.assertIn("STANDING DOWN", json.loads(result.stdout)["systemMessage"])

    def test_session_end_advisory(self):
        (self.repo / "new.py").write_text("WIP\n")
        result = self.hook("warn-uncommitted-on-clear", "SessionEnd")
        self.assertEqual(result.returncode, 0)
        self.assertIn("uncommitted", result.stderr)


if __name__ == "__main__":
    unittest.main()
