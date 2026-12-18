#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "Reply-All bug: my 'our boss is useless' rant went to all 214 coworkers "
    "— including our boss, who replied first"
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 140, f"entry is {len(LINE)} chars, limit is 140"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)

    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

    print(LINE)


if __name__ == "__main__":
    main()
