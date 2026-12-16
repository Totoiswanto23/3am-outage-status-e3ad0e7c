"""3 A.M. outage status page: one calm line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "We're down, we're on it, and your data is behaving. Go back to sleep — "
    "the next update will be boring in the best possible way."
)


def emit() -> None:
    # Calm at 3 a.m.; the gate is 140 characters, one line.
    assert "\n" not in LINE and len(LINE) <= 140
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
