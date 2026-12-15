"""Project configuration and checked Git operations for the shared executor."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'hooks' / 'scripts'))
from _read_dotclaude_yml import load


class Failure(Exception):
    def __init__(self, code, message, **details):
        super().__init__(message)
        self.code, self.details = code, details


def execution_environment():
    env = dict(os.environ)
    for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_COMMON_DIR', 'GIT_PREFIX',
                'GIT_OBJECT_DIRECTORY', 'GIT_ALTERNATE_OBJECT_DIRECTORIES',
                'GIT_NAMESPACE', 'GIT_SHALLOW_FILE', 'GIT_IMPLICIT_WORK_TREE'):
        env.pop(key, None)
    return env


def git(repo, *args, check=True):
    env = execution_environment()
    result = subprocess.run(['git', '-C', str(repo), *args], capture_output=True,
                            text=True, errors='surrogateescape', env=env)
    if check and result.returncode:
        raise Failure('git_failed', result.stderr.strip() or 'Git command failed')
    return result


def absolute_git_path(repo, name):
    value = git(repo, 'rev-parse', name).stdout.strip()
    return (repo / value).resolve()


def registered(repo):
    records = []
    current = {}
    for field in git(repo, 'worktree', 'list', '--porcelain', '-z').stdout.split('\0'):
        if not field:
            if current:
                records.append(current)
                current = {}
            continue
        key, _, value = field.partition(' ')
        current[key] = value
    if current:
        records.append(current)
    return records


def checked_ref(repo, ref):
    if not ref or ref.startswith('-'):
        raise Failure('invalid_ref', 'Expected a Git commit reference')
    return git(repo, 'rev-parse', '--verify', '--end-of-options', ref + '^{commit}').stdout.strip()


def read_recipe(path):
    try:
        value = json.loads(path.read_text())
    except (OSError, ValueError) as exc:
        raise Failure('invalid_recipe', 'Cannot read recipe JSON: ' + str(exc)) from exc
    if (not isinstance(value, dict) or type(value.get('version')) is not int
            or value['version'] != 1 or set(value) - {'version', 'setup', 'verify', 'requiredPaths'}):
        raise Failure('invalid_recipe', 'Expected recipe version 1 and known keys only')
    for phase in ('setup', 'verify'):
        commands = value.setdefault(phase, [])
        if not isinstance(commands, list) or any(
            not isinstance(argv, list) or not argv or any(
                not isinstance(arg, str) or '\0' in arg for arg in argv) or not argv[0]
                for argv in commands):
            raise Failure('invalid_recipe', phase + ' must contain nonempty argv arrays')
    paths = value.setdefault('requiredPaths', [])
    if not isinstance(paths, list) or any(
        not isinstance(p, str) or not p or '\0' in p or Path(p).is_absolute()
        or '..' in Path(p).parts for p in paths):
        raise Failure('invalid_recipe', 'requiredPaths must stay inside the worktree')
    return value


class Project:
    def __init__(self, config):
        self.config = Path(config).expanduser().resolve()
        data = load(str(self.config))
        block = data.get('worktree') if isinstance(data, dict) else None
        if not isinstance(block, dict) or not isinstance(block.get('policedRepo'), str) or not block['policedRepo']:
            raise Failure('invalid_configuration', 'An explicit worktree.policedRepo is required')
        for key in ('policedRepo', 'recipe'):
            if key in block and (not isinstance(block[key], str) or '\0' in block[key]):
                raise Failure('invalid_configuration', key + ' must be a path string without NUL')
        self.root = self.config.parent
        self.repo = (self.root / block['policedRepo']).resolve()
        probe = git(self.repo, 'rev-parse', '--show-toplevel', check=False)
        if probe.returncode or Path(probe.stdout.strip()).resolve() != self.repo:
            raise Failure('invalid_repository', 'policedRepo must identify a non-bare repository root')
        if absolute_git_path(self.repo, '--git-dir') != absolute_git_path(self.repo, '--git-common-dir'):
            raise Failure('invalid_repository', 'policedRepo must identify the main checkout')
        self.prefix = block.get('namePrefix', 'wt-')
        if not isinstance(self.prefix, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', self.prefix):
            raise Failure('invalid_configuration', 'namePrefix must be a safe directory-name prefix')
        recipe = block.get('recipe')
        self.recipe_path = (self.root / recipe).resolve() if isinstance(recipe, str) and recipe else None

    def recipe(self):
        if self.recipe_path is None:
            raise Failure('recipe_required', 'Configure worktree.recipe explicitly; legacy setup hints are never executed')
        return read_recipe(self.recipe_path)

    def identify(self, path):
        supplied = Path(path).expanduser()
        if not supplied.is_absolute():
            raise Failure('absolute_path_required', 'Use the absolute path returned by create')
        path = supplied.resolve()
        if path == self.repo:
            raise Failure('main_checkout', 'This operation requires a linked worktree, not main')
        record = next((r for r in registered(self.repo) if Path(r['worktree']).resolve() == path), None)
        if record is None or not path.is_dir():
            raise Failure('unregistered_worktree', 'Path is not a live registered worktree of this repository')
        if absolute_git_path(path, '--git-common-dir') != absolute_git_path(self.repo, '--git-common-dir'):
            raise Failure('foreign_repository', 'Worktree belongs to another repository')
        if absolute_git_path(path, '--show-toplevel') != path:
            raise Failure('invalid_worktree', 'Path must be the worktree root')
        branch = git(path, 'symbolic-ref', '--quiet', 'HEAD', check=False).stdout.strip()
        if branch != record.get('branch', ''):
            raise Failure('invalid_worktree', 'Registered branch and checkout disagree')
        return path, record


def changes(path):
    fields = iter(git(path, 'status', '--porcelain=v1', '-z', '--untracked-files=all', '--ignored=matching').stdout.split('\0'))
    items = []
    for field in fields:
        if not field:
            continue
        item = {'status': field[:2], 'path': field[3:]}
        if 'R' in field[:2] or 'C' in field[:2]:
            item['originalPath'] = next(fields)
        items.append(item)
    return items


def operations(path):
    active = []
    for name in ('MERGE_HEAD', 'CHERRY_PICK_HEAD', 'REVERT_HEAD', 'BISECT_LOG',
                 'rebase-merge', 'rebase-apply', 'sequencer', 'index.lock'):
        target = git(path, 'rev-parse', '--git-path', name).stdout.strip()
        if (path / target).exists():
            active.append(name)
    return active


def hidden_index_entries(path):
    return [{'flag': item[0], 'path': item[2:]}
            for item in git(path, 'ls-files', '-v', '-z').stdout.split('\0')
            if item and (item[0].islower() or item[0] == 'S')]
