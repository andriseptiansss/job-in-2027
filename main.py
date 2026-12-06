"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one line about what AI does to the kind of work I do, by 2027.
"""
import os
from pathlib import Path

TEXT = (
    "By 2027, my agent writes the script, files the trade, and edits the "
    "video — my job is saying 'lanjut' and hoping it listened."
)

MAX_CHARS = 140


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
