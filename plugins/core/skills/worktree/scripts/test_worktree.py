#!/usr/bin/env python3
"""Behavioral CLI tests with real Git worktrees; no mock Git or prose assertions."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).with_name('worktree.py')


class WorktreeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='worktree contract ')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.repo = self.root / 'nested project' / 'engine'
        self.repo.mkdir(parents=True)
        self.env = dict(os.environ, GIT_CONFIG_NOSYSTEM='1',
                        GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_AUTHOR_NAME='Fixture', GIT_AUTHOR_EMAIL='fixture@example.invalid',
                        GIT_COMMITTER_NAME='Fixture', GIT_COMMITTER_EMAIL='fixture@example.invalid')
        self.git('init', '-b', 'main')
        (self.repo / 'README.md').write_text('fixture\n')
        (self.repo / '.gitignore').write_text('local.env\n')
        self.git('add', 'README.md', '.gitignore')
        self.git('commit', '-m', 'fixture')
        self.config = self.repo.parent / 'dotclaude.yml'
        self.config.write_text('worktree:\n  policedRepo: engine\n  namePrefix: engine-wt-\n  recipe: worktree.json\n')
        self.recipe = self.repo.parent / 'worktree.json'
        self.write_recipe(verify=[[sys.executable, '-c', 'from pathlib import Path; assert Path("README.md").is_file()']])
        self.wt = self.repo.parent / 'engine-wt-one'

    def git(self, *args, cwd=None, check=True):
        return subprocess.run(['git', '-C', str(cwd or self.repo), *args],
                              capture_output=True, text=True, env=self.env, check=check)

    def write_recipe(self, **overrides):
        value = {'version': 1, 'setup': [], 'verify': [], 'requiredPaths': ['README.md']}
        value.update(overrides)
        self.recipe.write_text(json.dumps(value))

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(CLI), '--config', str(self.config), *map(str, args)],
                                cwd=self.root, env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if ok else 2, result.stdout + result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data['ok'], ok)
        return data

    def create(self):
        return self.cli('create', 'one')

    def test_create_returns_registered_absolute_path_and_checks_from_unrelated_cwd(self):
        result = self.create()
        self.assertEqual(result['path'], str(self.wt))
        self.assertEqual(result['branch'], 'feat/one')
        self.assertEqual(result['verification'], 'passed')
        self.assertEqual(self.git('branch', '--show-current', cwd=self.wt).stdout.strip(), 'feat/one')
        self.assertIn(str(self.wt), self.git('worktree', 'list', '--porcelain').stdout)

    def test_setup_argv_receives_paths_with_spaces_and_stdout_remains_json(self):
        self.write_recipe(setup=[[sys.executable, '-c',
            'import os; from pathlib import Path; Path("local.env").write_text(os.environ["DOTCLAUDE_WORKTREE"]); print("child output")']],
            verify=[[sys.executable, '-c', 'from pathlib import Path; assert Path("local.env").read_text()==str(Path.cwd())']])
        self.assertEqual(self.create()['verification'], 'passed')
        self.assertEqual((self.wt / 'local.env').read_text(), str(self.wt))

    def test_setup_failure_preserves_partial_work_and_reports_path(self):
        self.write_recipe(setup=[[sys.executable, '-c', 'from pathlib import Path; Path("evidence").write_text("keep"); raise SystemExit(9)']])
        data = self.cli('create', 'one', ok=False)
        self.assertEqual(data['error'], 'setup_failed')
        self.assertEqual(data['path'], str(self.wt))
        self.assertEqual((self.wt / 'evidence').read_text(), 'keep')

    def test_verify_failure_cannot_be_reported_as_success(self):
        self.write_recipe(verify=[[sys.executable, '-c', 'raise SystemExit(7)']])
        self.assertEqual(self.cli('create', 'one', ok=False)['error'], 'verify_failed')
        self.assertTrue(self.wt.is_dir())

    def test_verification_cannot_switch_branch_and_still_claim_success(self):
        self.write_recipe(verify=[['git', 'checkout', '-b', 'unexpected']])
        data = self.cli('create', 'one', ok=False)
        self.assertEqual(data['error'], 'invalid_worktree')
        self.assertTrue(self.wt.is_dir())

    def test_separate_verify_rejects_branch_changed_by_recipe(self):
        self.create()
        self.write_recipe(verify=[['git', 'checkout', '-b', 'unexpected']])
        self.assertEqual(self.cli('verify', self.wt, ok=False)['error'], 'invalid_worktree')

    def test_missing_executable_preserves_created_tree(self):
        self.write_recipe(setup=[['/nonexistent-dotclaude-fixture-command']])
        data = self.cli('create', 'one', ok=False)
        self.assertEqual(data['error'], 'setup_failed')
        self.assertEqual(data['path'], str(self.wt))
        self.assertTrue(self.wt.is_dir())

    def test_missing_required_path_fails_after_setup(self):
        self.write_recipe(requiredPaths=['missing-marker'])
        self.assertEqual(self.cli('create', 'one', ok=False)['error'], 'required_path_missing')

    def test_verify_does_not_repeat_setup(self):
        self.write_recipe(setup=[[sys.executable, '-c', 'from pathlib import Path; p=Path("evidence"); p.write_text(p.read_text()+"x" if p.exists() else "x")']])
        self.create()
        result = self.cli('verify', self.wt)
        self.assertEqual(result['verification'], 'not_configured')
        self.assertEqual((self.wt / 'evidence').read_text(), 'x')

    def test_duplicate_creation_preserves_existing_content(self):
        self.create()
        (self.wt / 'evidence').write_text('keep')
        self.cli('create', 'one', ok=False)
        self.assertEqual((self.wt / 'evidence').read_text(), 'keep')

    def test_legacy_hint_is_not_executed_and_requires_recipe(self):
        marker = self.root / 'never'
        self.config.write_text(f'worktree:\n  policedRepo: engine\n  setup:\n    - touch "{marker}"\n')
        self.assertEqual(self.cli('create', 'one', ok=False)['error'], 'recipe_required')
        self.assertFalse(marker.exists())
        self.assertFalse(self.wt.exists())

    def test_invalid_recipe_is_rejected_before_creating_branch(self):
        for value in ({'version': 1, 'setup': ['touch marker']},
                      {'version': 2}, {'version': 1, 'requiredPaths': ['../outside']},
                      {'version': 1, 'verify': [[42]]}, {'version': 1, 'typo': []}):
            with self.subTest(value=value):
                self.recipe.write_text(json.dumps(value))
                self.assertEqual(self.cli('create', 'one', ok=False)['error'], 'invalid_recipe')
                self.assertFalse(self.wt.exists())
                self.assertNotEqual(self.git('rev-parse', '--verify', 'refs/heads/feat/one', check=False).returncode, 0)

    def test_invalid_slug_cannot_escape_or_become_a_git_option(self):
        for slug in ('../escape', 'two/parts', '-force'):
            with self.subTest(slug=slug):
                self.cli('create', '--', slug, ok=False)
        self.assertFalse((self.root / 'escape').exists())

    def test_config_must_point_to_repo_root_not_subdirectory(self):
        (self.repo / 'sub').mkdir()
        self.config.write_text('worktree:\n  policedRepo: engine/sub\n  recipe: worktree.json\n')
        self.assertEqual(self.cli('create', 'one', ok=False)['error'], 'invalid_repository')

    def test_status_reports_ignored_and_untracked_without_changing_them(self):
        self.create()
        (self.wt / 'local.env').write_text('private')
        (self.wt / 'evidence').write_text('keep')
        data = self.cli('status', self.wt)
        self.assertTrue(any(x['status']=='!!' for x in data['changes']))
        self.assertTrue(any(x['status']=='??' for x in data['changes']))
        self.assertEqual((self.wt / 'local.env').read_text(), 'private')

    def test_remove_preserves_tracked_untracked_and_ignored_changes(self):
        self.create()
        for name in ('README.md', 'evidence', 'local.env'):
            with self.subTest(name=name):
                p = self.wt / name
                original = p.read_bytes() if p.exists() else None
                p.write_text('keep')
                self.assertEqual(self.cli('remove', self.wt, '--merged-into', 'main', ok=False)['error'], 'dirty_worktree')
                self.assertEqual(p.read_text(), 'keep')
                if original is None:
                    p.unlink()
                else:
                    p.write_bytes(original)

    def test_remove_requires_integrated_commits(self):
        self.create()
        (self.wt / 'README.md').write_text('feature\n')
        self.git('add', 'README.md', cwd=self.wt)
        self.git('commit', '-m', 'feature', cwd=self.wt)
        self.assertEqual(self.cli('remove', self.wt, '--merged-into', 'main', ok=False)['error'], 'unmerged_commits')
        self.assertTrue(self.wt.exists())
        self.git('merge', '--ff-only', 'feat/one')
        data = self.cli('remove', self.wt, '--merged-into', 'main')
        self.assertTrue(data['removed'])
        self.assertFalse(self.wt.exists())
        self.assertNotIn(str(self.wt), self.git('worktree', 'list', '--porcelain').stdout)
        self.git('rev-parse', '--verify', 'refs/heads/feat/one')  # branch retained

    def test_remove_refuses_self_as_integration_target(self):
        self.create()
        self.assertEqual(self.cli('remove', self.wt, '--merged-into', 'feat/one', ok=False)['error'], 'invalid_integration_ref')

    def test_remove_refuses_main_and_foreign_or_unregistered_directories(self):
        for path in (self.repo, self.root):
            with self.subTest(path=path):
                self.cli('remove', path, '--merged-into', 'main', ok=False)
                self.assertTrue(path.exists())

    def test_remove_preserves_changes_hidden_by_assume_unchanged(self):
        self.create()
        self.git('update-index', '--assume-unchanged', 'README.md', cwd=self.wt)
        (self.wt / 'README.md').write_text('hidden work')
        self.assertEqual(self.cli('remove', self.wt, '--merged-into', 'main', ok=False)['error'], 'hidden_index_entries')
        self.assertEqual((self.wt / 'README.md').read_text(), 'hidden work')

    def test_remove_preserves_changes_hidden_by_skip_worktree(self):
        self.create()
        self.git('update-index', '--skip-worktree', 'README.md', cwd=self.wt)
        (self.wt / 'README.md').write_text('hidden work')
        self.assertEqual(self.cli('remove', self.wt, '--merged-into', 'main', ok=False)['error'], 'hidden_index_entries')
        self.assertEqual((self.wt / 'README.md').read_text(), 'hidden work')

    def test_recipe_git_commands_cannot_be_redirected_by_inherited_git_environment(self):
        self.env.update(GIT_DIR=str(self.repo / '.git'), GIT_WORK_TREE=str(self.repo),
                        GIT_INDEX_FILE=str(self.repo / '.git' / 'index'))
        self.write_recipe(setup=[[sys.executable, '-c',
            'from pathlib import Path; Path("README.md").write_text("feature")'],
            ['git', 'add', 'README.md']])
        self.create()
        for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE'):
            self.env.pop(key)
        self.assertEqual(self.git('diff', '--cached', '--name-only', cwd=self.wt).stdout.strip(), 'README.md')
        self.assertEqual(self.git('status', '--porcelain').stdout.strip(), '')
        self.assertEqual((self.repo / 'README.md').read_text(), 'fixture\n')

    def test_nul_in_repository_path_returns_json_error(self):
        self.config.write_text('worktree:\n  policedRepo: "engine' + chr(0) + 'bad"\n  recipe: worktree.json\n')
        self.assertEqual(self.cli('create', 'one', ok=False)['error'], 'invalid_configuration')

    def test_locked_worktree_is_preserved(self):
        self.create()
        self.git('worktree', 'lock', str(self.wt))
        self.assertEqual(self.cli('remove', self.wt, '--merged-into', 'main', ok=False)['error'], 'locked_worktree')
        self.git('worktree', 'unlock', str(self.wt))

    def test_pending_operation_blocks_removal(self):
        self.create()
        location = self.git('rev-parse', '--git-path', 'MERGE_HEAD', cwd=self.wt).stdout.strip()
        Path(location).write_text(self.git('rev-parse', 'HEAD').stdout)
        self.assertEqual(self.cli('remove', self.wt, '--merged-into', 'main', ok=False)['error'], 'operation_in_progress')


if __name__ == '__main__':
    unittest.main()
