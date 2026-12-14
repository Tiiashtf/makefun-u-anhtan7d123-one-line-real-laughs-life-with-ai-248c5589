#!/usr/bin/env python3
"""Write one funny line about daily life with an AI assistant.

The joke: autocomplete has quietly become a housemate. The assistant
no longer waits for a request to end before it starts answering, so
the narrator is left defending custody of their own half-spoken
sentence. Short, true, and over before the assistant can add a
follow-up question.
"""

import os
import shutil
import sys
from pathlib import Path

LINE = "My AI finishes my sentences now. Rude — I was still using those."
MAX_CHARS = 140


def output_folder() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def empty_the_folder(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for child in folder.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> int:
    if "\n" in LINE or not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        print("line fails the 1-140 character gate", file=sys.stderr)
        return 1
    folder = output_folder()
    empty_the_folder(folder)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    if target.read_text(encoding="utf-8") != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
