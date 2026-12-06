"""Entry program for the make.fun bounty
One Perfect Dish: The Indonesian Recipe Bounty.

The entry is one concrete Indonesian recipe (Rawon, Surabaya's black
beef soup), stored in this repository as entry.txt (996 characters).
This program copies it, byte for byte, to the output path the grader
reads.

Standard library only. Deterministic: two runs write identical
bytes. No network access. The program also self-checks the bounty
gate (UTF-8 text, 1 to 1000 characters) before writing, so a bad
entry fails loudly here instead of silently at grading time.
"""

import os
import shutil
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    # The grader writes to /output; locally MAKEFUN_OUTPUT_DIR stands in for it.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / "entry.txt"

    if not source.is_file():
        raise SystemExit(f"error: entry text missing: {source}")

    # Gate self-check: the sealed scorer requires UTF-8 text of 1 to
    # 1000 characters, not only white space.
    text = source.read_text(encoding="utf-8")
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit(
            f"error: entry fails gate: {len(text)} characters "
            "(need 1-1000, not only white space)"
        )

    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)

    # The grader runs this twice; both runs must produce the same
    # bytes, so verify the copy matches the source exactly.
    if target.read_bytes() != source.read_bytes():
        raise SystemExit("error: output differs from entry text")

    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
