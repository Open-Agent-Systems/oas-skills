"""Exercise the handoffs using only a fresh local repository and disposable files."""

import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

SOURCE = Path(__file__).resolve().with_name("bookmarks.py")
ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
ENV.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
           GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.org",
           GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.org",
           PYTHONIOENCODING="utf-8")


def run(folder, *args):
    return subprocess.check_output(args, cwd=folder, env=ENV, encoding="utf-8").removesuffix("\n")


def check(actual, expected):
    if actual != expected:
        raise RuntimeError(f"Expected {expected!r}, got {actual!r}")


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def search(file, query):
    return subprocess.check_output([sys.executable, "-I", file, query],
                                   cwd=file.parent, env=ENV, encoding="utf-8")


def demo(root):
    repo, tree = root / "project", root / "feature"
    run(root, "git", "init", "-q", "--template=", "-b", "main", repo)
    (repo / "bookmarks.py").write_text("print('all titles')\n")
    run(repo, "git", "add", "bookmarks.py")
    run(repo, "git", "commit", "-qm", "Baseline")
    base = run(repo, "git", "rev-parse", "HEAD")
    claim = root / "FEAT-0001"
    claim.touch(exist_ok=False)
    try:
        claim.touch(exist_ok=False)
    except FileExistsError:
        print("duplicate claim blocked")
    else:
        raise RuntimeError("duplicate claim")
    run(repo, "git", "worktree", "add", "-q", "-b", "search", tree, base)
    app = tree / "bookmarks.py"
    check(search(app, "unknown"), "all titles\n")
    shutil.copyfile(SOURCE, app)
    run(tree, "git", "add", "bookmarks.py")
    run(tree, "git", "commit", "-qm", "Search by title")
    head = run(tree, "git", "rev-parse", "HEAD")
    run(tree, "git", "diff", "--check", base, head)
    check(run(tree, "git", "diff", "--name-only", base, head), "bookmarks.py")
    print("self-check only", base, head)
    cases = {" PYTHON ": "Python Guide\nPython Notes\n", "地图": "城市地图\n",
             "example.org": "", "unknown": "", "  ": ""}
    for query, expected in cases.items():
        check(search(app, query), expected)
        print(repr(query), "PASS")
    sha = digest(app)
    check(run(tree, "git", "status", "--porcelain"), "")
    check(run(tree, "git", "rev-parse", "HEAD"), head)

    # Model a version pointer as a local variable. No real deployment or tag.
    release = root / "release"
    release.mkdir()
    staged = release / "bookmarks.py"
    previous = repo / "bookmarks.py"
    if digest(previous) == sha:
        raise RuntimeError("negative control failed")
    print("wrong digest blocked")
    shutil.copyfile(app, staged)
    check(digest(staged), sha)
    active = staged
    if search(active, "地图") != "simulated bad probe\n":
        active = previous
    check(search(active, "地图"), "all titles\n")
    print("rollback verified")
    active = staged
    check(search(active, "地图"), "城市地图\n")
    print("local candidate", head, sha)

    run(repo, "git", "merge", "--ff-only", "-q", head)
    backup = root / "backup.bundle"
    run(repo, "git", "bundle", "create", backup, "--all")
    restored = root / "restored"
    run(root, "git", "clone", "-q", "--template=", backup, restored)
    check(run(restored, "git", "rev-parse", "HEAD"), head)
    check(digest(restored / "bookmarks.py"), sha)

    def eligible(path, protected=release):
        candidate = path.resolve(strict=True)
        protected = protected.resolve(strict=True)
        if (candidate == protected or candidate in protected.parents
                or protected in candidate.parents):
            return False
        return (path == tree and not path.is_symlink()
                and run(path, "git", "rev-parse", "HEAD") == head
                and run(repo, "git", "rev-parse", "main") == head
                and run(path, "git", "status", "--porcelain", "--ignored") == "")

    check(eligible(release), False)
    check(eligible(tree, tree), False)
    check(eligible(tree, root), False)
    nested = tree / "protected"
    nested.mkdir()
    check(eligible(tree, nested), False)
    nested.rmdir()
    marker = tree / "unknown"
    marker.touch(exist_ok=False)
    check(eligible(tree), False)
    marker.unlink()
    check(eligible(tree), True)
    run(repo, "git", "worktree", "remove", tree)
    check(tree.exists(), False)
    check(digest(staged), sha)
    check(run(repo, "git", "rev-parse", "search"), head)
    print("restore, protected path, dirty refusal and removal PASS")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=SOURCE.parent) as folder:
        demo(Path(folder))
