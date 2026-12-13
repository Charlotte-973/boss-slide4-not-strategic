#!/usr/bin/env python3
"""Write one line to the boss you'd never send (max 200 chars)."""
import os

LINE = (
    "Sir, my idea sounded great at the all-hands with your name on slide 4 — "
    "funny how Tuesday, when it was mine, it was 'not strategic enough.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
