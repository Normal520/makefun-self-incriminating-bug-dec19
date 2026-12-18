#!/usr/bin/env python3
"""Confess in one subject line, then file it where the harness looks."""
from pathlib import Path
CONFESSION = ("Reply-All bug: my 'our boss is useless' rant went to all 214 "
              "coworkers — including our boss, who replied first")
def drop_note() -> Path:
    for spot in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            spot.parent.mkdir(parents=True, exist_ok=True)
            spot.write_text(CONFESSION.strip() + "\n", encoding="utf-8")
            spot.chmod(0o644); return spot
        except OSError: continue
    raise RuntimeError("nowhere writable for the confession")
if __name__ == "__main__":
    assert "\n" not in CONFESSION; drop_note()
    print(CONFESSION)
