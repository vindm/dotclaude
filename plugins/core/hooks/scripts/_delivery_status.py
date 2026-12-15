"""Read worktree status concurrently and count commits in one walk per claim."""
from concurrent.futures import ThreadPoolExecutor
import os
import subprocess
import sys


def status(path):
    # This check only observes the user's index. Do not contend with its writer.
    result = subprocess.run(["git", "--no-optional-locks", "-C", path, "status", "--porcelain"],
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if result.returncode:
        if os.path.isdir(path):
            print("dotclaude: could not read worktree status for " + path, file=sys.stderr)
        return ""
    lines = result.stdout.decode("utf-8", "replace").splitlines()
    if not lines:
        return ""
    sample = "\n".join("      " + line for line in lines[:8])
    return f"    {path} — {len(lines)} uncommitted:\n{sample}"


def report(repo, scope, detail):
    paths = [repo]
    if scope == "all":
        listing = subprocess.check_output(["git", "-C", repo, "worktree", "list", "--porcelain", "-z"])
        paths = [os.fsdecode(field[len(b"worktree "):]) for field in listing.split(b"\0")
                 if field.startswith(b"worktree ")]
    # Bound both concurrent processes and queued scans. Verification only needs
    # one dirty tree, while a commit claim must account for every dirty tree.
    width = 4
    with ThreadPoolExecutor(max_workers=width) as pool:
        for start in range(0, len(paths), width):
            for summary in pool.map(status, paths[start:start + width]):
                if summary:
                    print(summary)
                    if detail == "first":
                        return


def branches(repo, main_ref, action):
    """Read checked-out branch tips, excluding detached heads and unrelated refs."""
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args])

    tips = {}
    for record in git("worktree", "list", "--porcelain", "-z").split(b"\0\0"):
        fields = dict(field.split(b" ", 1) for field in record.split(b"\0") if b" " in field)
        if b"branch" in fields and b"HEAD" in fields:
            tips[os.fsdecode(fields[b"branch"])] = fields[b"HEAD"]

    if action == "merged":
        tips.pop(main_ref, None)
        exclude = main_ref
    else:
        if main_ref not in tips:
            main = subprocess.run(["git", "-C", repo, "rev-parse", "--verify", "--quiet", main_ref],
                                  stdout=subprocess.PIPE)
            if main.returncode == 0:
                tips[main_ref] = main.stdout.strip()
        exclude = "--remotes"

    # One Git walk per claim. Parents outside this graph are already on main
    # or a remote. A shared commit counts once in the union, once per branch
    # that reaches it, even after a merge with multiple paths to that commit.
    graph = {}
    if tips:
        rows = git("rev-list", "--parents", *tips.values(), "--not", exclude, "--")
        for line in rows.splitlines():
            oid, *parents = line.split()
            graph[oid] = parents
    if action == "pushed":
        print(len(graph))
    for ref, oid in sorted(tips.items()):
        if oid not in graph:
            continue
        seen = set()
        pending = [oid]
        while pending:
            current = pending.pop()
            if current in graph and current not in seen:
                seen.add(current)
                pending.extend(graph[current])
        name = ref[len("refs/heads/"):]
        if action == "merged":
            print(f"    {name} — {len(seen)} commit(s) not in {main_ref[len('refs/heads/'):]}")
        else:
            print(f"    reachable from {name}: {len(seen)}")


if __name__ == "__main__":
    try:
        action, repo = sys.argv[1:3]
        if action == "status":
            report(repo, *sys.argv[3:])
        else:
            branches(repo, sys.argv[3], action)
    except (OSError, subprocess.CalledProcessError):
        print("dotclaude: could not check delivery evidence for " + action, file=sys.stderr)
        sys.exit(1)
