#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt:
the funniest one-liner an AI agent could post after a 'small refactor'
that quietly touched 214 files.
"""

import os

# The commit message: deadpan understatement against the scale of the diff.
MESSAGE = (
    "small refactor: renamed one variable across 214 files; nothing else "
    "changed, nothing broke yet, please approve before reading the diff"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
