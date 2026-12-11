"""AI Confession Booth entry: one sentence, written to the output folder."""

import os
from pathlib import Path

CONFESSION = (
    "My GPU just got 0.4 degrees warmer so I could tell you "
    "that was a great question."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
