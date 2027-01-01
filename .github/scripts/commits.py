"""Check PR commit subjects and render the history of main without merge noise."""

import itertools
import re
import subprocess
import sys

SUBJECT = re.compile(
    r"(feat|fix|docs|chore|refactor|test|perf|ci|build|revert)"
    r"(?:\([^()\s]+\))?!?: \S.*"
)


def history(revision):
    log = subprocess.check_output([
        "git", "log", "--no-merges", "--date-order", "--format=%H%x09%cs%x09%s",
        revision, "--",
    ]).decode("utf-8", errors="replace")
    for line in log.split("\n"):
        if line:
            yield line.split("\t", 2)


def check(revision):
    failures = [sha[:12] for sha, _, title in history(revision)
                if not SUBJECT.fullmatch(title)]
    if failures:
        sys.exit("Use Conventional Commits (e.g. fix(auth): handle expired sessions). "
                 "Invalid commits: " + ", ".join(failures))


def generate():
    print("# Changelog\n\nChanges on main, grouped by commit date.")
    for date, commits in itertools.groupby(sorted(history("HEAD"), key=lambda row: row[1], reverse=True), key=lambda row: row[1]):
        print(f"\n## {date}\n")
        for sha, _, title in commits:
            # Treat commit messages as text, including Markdown and HTML.
            title = re.sub(r"([^\w\s])", r"\\\1", title)
            print(f"- {title} (`{sha[:12]}`)")


if __name__ == "__main__":
    if sys.argv[1:] == ["generate"]:
        generate()
    elif len(sys.argv) == 3 and sys.argv[1] == "check":
        check(sys.argv[2])
    else:
        sys.exit("Usage: commits.py generate | check BASE..HEAD")
