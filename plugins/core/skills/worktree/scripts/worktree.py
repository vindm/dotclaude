#!/usr/bin/env python3
"""Shared worktree lifecycle. Run --help; stdout is one JSON result."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

from _project import (Failure, Project, changes, checked_ref, execution_environment,
                      git, hidden_index_entries, operations)


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Failure('invalid_arguments', message)


def run_phase(project, path, recipe, phase):
    env = dict(execution_environment(), DOTCLAUDE_WORKTREE=str(path), DOTCLAUDE_MAIN=str(project.repo),
               DOTCLAUDE_PROJECT=str(project.root))
    # Recipes are explicitly authorized executable project data, not hint strings.
    # No implicit shell interpolation, output capture, dependency installation or retry.
    for index, argv in enumerate(recipe[phase], 1):
        try:
            result = subprocess.run(argv, cwd=path, env=env, stdout=sys.stderr)
        except OSError as exc:
            raise Failure(phase + '_failed', str(exc), step=index) from exc
        if result.returncode:
            raise Failure(phase + '_failed', 'Recipe command failed', step=index,
                          exitCode=result.returncode)


def verify(project, path, recipe):
    expected_branch = project.identify(str(path))[1].get('branch')
    expected_head = git(path, 'rev-parse', 'HEAD').stdout.strip()
    for relative in recipe['requiredPaths']:
        target = (path / relative).resolve()
        if not target.is_relative_to(path) or not target.exists():
            raise Failure('required_path_missing', 'Required path is missing or outside the worktree',
                          requiredPath=relative)
    run_phase(project, path, recipe, 'verify')
    actual = project.identify(str(path))[1]
    if (actual.get('branch') != expected_branch
            or git(path, 'rev-parse', 'HEAD').stdout.strip() != expected_head):
        raise Failure('invalid_worktree', 'Verification changed the expected branch or commit')
    return 'passed' if recipe['verify'] else 'not_configured'


def describe(project, path, record):
    return {'path': str(path), 'branch': record.get('branch', '').removeprefix('refs/heads/'),
            'head': git(path, 'rev-parse', 'HEAD').stdout.strip(),
            'config': str(project.config), 'locked': 'locked' in record,
            'operations': operations(path), 'changes': changes(path),
            'hiddenIndexEntries': hidden_index_entries(path)}


def create(project, args, context):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*', args.slug):
        raise Failure('invalid_slug', 'Use a slug containing letters, digits, underscores or hyphens')
    recipe = project.recipe()  # Validate everything executable before Git mutates anything.
    base = checked_ref(project.repo, args.base)
    if operations(project.repo):
        raise Failure('operation_in_progress', 'Main checkout has an unfinished Git operation')
    path = project.repo.parent / (project.prefix + args.slug)
    branch = 'feat/' + args.slug
    if path.exists() or path.is_symlink():
        raise Failure('occupied_path', 'Worktree destination already exists', path=str(path))
    if git(project.repo, 'show-ref', '--verify', '--quiet', 'refs/heads/' + branch, check=False).returncode == 0:
        raise Failure('occupied_branch', 'Branch already exists; inspect it instead of recreating it')
    context.update(path=str(path), branch=branch)
    git(project.repo, 'worktree', 'add', '-b', branch, str(path), base)
    path, record = project.identify(str(path))
    if record.get('branch') != 'refs/heads/' + branch:
        raise Failure('invalid_worktree', 'Created worktree has an unexpected branch')
    run_phase(project, path, recipe, 'setup')
    # Recheck registration after project code ran, before claiming prepared state.
    path, record = project.identify(str(path))
    if record.get('branch') != 'refs/heads/' + branch:
        raise Failure('invalid_worktree', 'Setup changed the expected branch')
    verification = verify(project, path, recipe)
    return {**describe(project, path, record), 'created': True, 'verification': verification}


def remove(project, path, record, args):
    if 'locked' in record:
        raise Failure('locked_worktree', 'Unlock only after resolving why this worktree is locked')
    pending = operations(path)
    if pending:
        raise Failure('operation_in_progress', 'Worktree has an unfinished Git operation', operations=pending)
    hidden = hidden_index_entries(path)
    if hidden:
        raise Failure('hidden_index_entries', 'Index flags can hide unsaved work; inspect and resolve them first',
                      hiddenIndexEntries=hidden)
    dirty = changes(path)
    if dirty:
        raise Failure('dirty_worktree', 'Preserve or explicitly resolve all tracked, untracked and ignored files', changes=dirty)
    target = checked_ref(project.repo, args.merged_into)
    symbolic = git(project.repo, 'rev-parse', '--symbolic-full-name', '--verify', args.merged_into).stdout.strip()
    if not symbolic.startswith(('refs/heads/', 'refs/remotes/')) or symbolic == record.get('branch'):
        raise Failure('invalid_integration_ref', 'Select a distinct local or remote integration branch')
    head = git(path, 'rev-parse', 'HEAD').stdout.strip()
    probe = git(project.repo, 'merge-base', '--is-ancestor', head, target, check=False)
    if probe.returncode == 1:
        raise Failure('unmerged_commits', 'Integration branch does not contain the worktree commits')
    if probe.returncode:
        raise Failure('git_failed', probe.stderr.strip())
    git(project.repo, 'worktree', 'remove', str(path))  # No force; Git rechecks ordinary dirt.
    return {'path': str(path), 'branch': record.get('branch', '').removeprefix('refs/heads/'),
            'removed': True, 'branchRetained': True, 'integratedInto': symbolic,
            'integrationHead': target, 'head': head}


def main():
    context = {}
    try:
        parser = Parser(description=__doc__)
        parser.add_argument('--config', required=True, help='Explicit project dotclaude.yml path')
        commands = parser.add_subparsers(dest='command', required=True, parser_class=Parser)
        new = commands.add_parser('create', help='Create, prepare and verify a new feature worktree')
        new.add_argument('slug')
        new.add_argument('--base', default='HEAD', help='Base commit, resolved in configured main checkout')
        for name in ('status', 'verify', 'remove'):
            sub = commands.add_parser(name)
            sub.add_argument('path', help='Absolute registered worktree path')
            if name == 'remove':
                sub.add_argument('--merged-into', required=True)
        args = parser.parse_args()
        project = Project(args.config)
        if args.command == 'create':
            result = create(project, args, context)
        else:
            path, record = project.identify(args.path)
            context.update(path=str(path))
            if args.command == 'remove':
                result = remove(project, path, record, args)
            else:
                result = describe(project, path, record)
                if args.command == 'verify':
                    result['verification'] = verify(project, path, project.recipe())
                    result.update(describe(project, path, project.identify(str(path))[1]))
        print(json.dumps({'ok': True, **result}))
        return 0
    except Failure as exc:
        print(json.dumps({'ok': False, 'error': exc.code, 'message': str(exc), **context, **exc.details}))
        return 2
    except ValueError as exc:
        print(json.dumps({'ok': False, 'error': 'invalid_arguments', 'message': str(exc), **context}))
        return 2
    except (OSError, KeyboardInterrupt) as exc:
        print(json.dumps({'ok': False, 'error': 'interrupted' if isinstance(exc, KeyboardInterrupt) else 'io_error',
                          'message': str(exc), **context}))
        return 2


if __name__ == '__main__':
    sys.exit(main())
