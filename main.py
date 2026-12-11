"""Entry for make.fun's "It Works on My Machine: One Line Excuse".

Writes one "it works on my machine" excuse (at most 200 characters) to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "It works on my machine; turns out my cache from last Tuesday was load-bearing, "
    "which the CTO discovered live at 9:02 a.m."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
