"""Write one short make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "There's a wasp in the kitchen. We're all on the same side now."


def output_directory() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        raw = os.environ["OUTPUT_DIR"]
    else:
        raw = "/output"
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    dest = output_directory()
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
