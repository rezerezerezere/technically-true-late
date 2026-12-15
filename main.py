"""Technically true, still late.

Earth really does carry us around the Sun at about
107,000 km/h. That is impressive, constant, and completely
useless for getting to the office on time.
"""

import os
from pathlib import Path

MAX_CHARS = 180
LINE = (
    "Sorry I'm late — I was travelling at 107,000 km/h around "
    "the Sun the whole time, just not toward the office."
)


def load_line() -> str:
    """Prefer line.txt next to this file; fall back to LINE."""
    source = Path(__file__).resolve().parent / "line.txt"
    if source.exists():
        text = source.read_text(encoding="utf-8").strip()
        if text:
            return text
    return LINE


def main() -> None:
    line = load_line()
    if "\n" in line or "\r" in line:
        raise ValueError("exactly one line")
    if not 0 < len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters")
    # Orbital speed noted; punctuality still pending.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "line.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
