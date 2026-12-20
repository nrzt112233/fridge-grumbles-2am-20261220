#!/usr/bin/env python3
"""Write the refrigerator's 2 AM complaint to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "2 AM, you swing me open and wince at the smell—your naked half-onion "
    "has seasoned my milk and butter since Tuesday, and now my dreams."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
