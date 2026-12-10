# SPDX-License-Identifier: MIT
"""Emit the late excuse as a single line in entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 my umbrella opened indoors, "
    "and the bad luck buffered at 99% for twenty minutes."
)


def destination():
    """Harness folder first, generic folder second, /output last."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.getenv(variable)
        if chosen:
            return Path(chosen)
    return Path("/output")


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
