"""Write the dying laptop's one-line last words to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Fan screaming, screen flickering, 1% left, but I still have "
    "power to judge your 47 open tabs."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    # The input directory is accepted for harness compatibility; the
    # one-liner is fixed, so nothing needs to be read from it.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError("entry line must be 1-120 non-blank characters")
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
