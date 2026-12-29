"""Check a self-contained catalog or copy selected instructions into an existing directory."""

import argparse
import os
from pathlib import Path
import re
import stat
from contextlib import contextmanager

ROOT = Path(__file__).resolve().parents[1]
NAMES = tuple("oas-" + suffix for suffix in (
    "bootstrap", "claim", "develop", "review", "accept", "deploy", "release",
    "maintain", "migrate", "retire",
))
DIRECTORY = os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY


@contextmanager
def directory(path):
    if not path.is_absolute() or ".." in path.parts or path.anchor != "/":
        raise ValueError("Use a physical absolute path without '..'")
    fd = os.open("/", DIRECTORY)
    try:
        for part in path.parts[1:]:
            child = os.open(part, DIRECTORY, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd
    finally:
        os.close(fd)


def read_skill(fd):
    if os.listdir(fd) != ["SKILL.md"]:
        raise ValueError("Expected only SKILL.md")
    if not stat.S_ISREG(os.stat("SKILL.md", dir_fd=fd, follow_symlinks=False).st_mode):
        raise ValueError("Expected a regular file")
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open("SKILL.md", flags, dir_fd=fd), "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError("Expected a regular file with a single link")
        return stream.read()


def catalog():
    source = ROOT / "skills"
    with directory(source) as fd:
        if set(os.listdir(fd)) != set(NAMES):
            raise ValueError("Unexpected catalog contents")
    result = {}
    for name in NAMES:
        with directory(source / name) as fd:
            data = read_skill(fd)
        header, separator, body = data.decode().partition("\n---\n")
        if not separator or not re.fullmatch(
            rf"---\nname: {name}\ndescription: [A-Z][a-zA-Z0-9 .,()-]{{15,999}}", header
        ):
            raise ValueError(f"Invalid metadata in {name}")
        for heading in ("Inputs", "Steps", "Boundaries", "Handoff", "Acceptance", "Recovery"):
            if f"\n## {heading}\n" not in body:
                raise ValueError(f"Missing {heading} in {name}")
        result[name] = data
    return result


def install(target, selected, apply):
    with directory(target) as dest:
        physical = target.resolve(strict=True)
        if (any(p.samefile(ROOT) for p in (physical, *physical.parents))
                or any(p.samefile(physical) for p in ROOT.parents)):
            raise ValueError("Choose a directory disjoint from this checkout")
        pending = []
        for name, data in selected.items():
            try:
                os.stat(name, dir_fd=dest, follow_symlinks=False)
            except FileNotFoundError:
                pending.append(name)
                print("plan", name)
                continue
            try:
                with directory(target / name) as fd:
                    if read_skill(fd) != data:
                        raise ValueError("Content differs")
            except (ValueError, OSError) as error:
                raise ValueError(f"Conflict at {name}: {error}") from error
            print("unchanged", name)
        if apply:
            for name in pending:
                os.mkdir(name, mode=0o700, dir_fd=dest)
                fd = os.open(name, DIRECTORY, dir_fd=dest)
                try:
                    flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW
                    with os.fdopen(os.open("SKILL.md", flags, 0o600, dir_fd=fd), "wb") as out:
                        out.write(selected[name])
                finally:
                    os.close(fd)
                print("installed", name)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--target", type=Path)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--skill", choices=NAMES, action="append")
    args = parser.parse_args()
    if not args.target and (args.apply or args.skill):
        parser.error("--target required")
    try:
        skills = catalog()
        print("validated", len(skills))
        if args.target:
            install(args.target, {n: skills[n] for n in args.skill or NAMES}, args.apply)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
