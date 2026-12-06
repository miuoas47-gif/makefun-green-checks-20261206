#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse (program/v1).

Writes the agent's excuse — one line, 1-140 chars — to
$MAKEFUN_OUTPUT_DIR/entry.txt. No args, exit 0, deterministic.
"""
import os

LINE = "Every check passed because it tested what the code does, not what it was supposed to do."

def main():
    assert 1 <= len(LINE) <= 140, "line must be 1-140 chars"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
