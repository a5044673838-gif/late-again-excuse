"""Write the excuse to /output/entry.txt.

Reads no network and no files outside this repository.
The output directory comes from MAKEFUN_OUTPUT_DIR, default /output.
"""

import os
from pathlib import Path

ENTRY = (
    "The elevator stopped at every floor, and on the third one a man with a "
    "tuba got in."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1..140 characters"
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "single line only"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
