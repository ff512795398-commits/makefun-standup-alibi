"""Standup Alibi Sprint — make.fun entry.

Writes exactly one text to entry.txt under the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import sys
from pathlib import Path

ENTRY = 'Sorry I missed standup — my alarm clock filed a restraining order, my cat sat on my laptop, and my Wi-Fi joined a monastery. All three are now in HR.'
MAX_CHARS = 180


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    path = output_path()
    path.write_text(text, encoding="utf-8")
    path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
