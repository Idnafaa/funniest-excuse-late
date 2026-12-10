# SPDX-License-Identifier: MIT
"""Write the one-line late excuse to the output directory."""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my umbrella opened indoors, "
    "and the bad luck buffered at 99% for twenty minutes."
)


def pick_folder():
    """Prefer the harness-provided folder, then a generic one, then /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def checked_line():
    line = EXCUSE.strip()
    assert "\n" not in line, "the excuse must stay on one line"
    assert 1 <= len(line) <= 200, "the excuse must fit the 200-character gate"
    return line


def main():
    folder = pick_folder()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(checked_line() + "\n")


if __name__ == "__main__":
    main()
