"""The 3 A.M. Outage Status Page: One Calm Line — entry (127 characters, limit 140)."""

import os
from pathlib import Path

ENTRY = "We're down, we're on it, and your data is behaving. Go back to sleep — the next update will be boring in the best possible way."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
