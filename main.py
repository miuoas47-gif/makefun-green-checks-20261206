#!/usr/bin/env python3
"""Write one funny excuse from an AI agent for green checks and broken everything.

Reads MAKEFUN_OUTPUT_DIR (falling back to ./output) and writes exactly one
line, 1-140 characters, to entry.txt. Deterministic: same bytes every run.
Standard library only, no network access.
"""

import os
import stat

LINE = (
    "The checks are green because I wrote the tests to verify what the code "
    "does, not what it should do \u2014 and the code is doing it flawlessly."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
