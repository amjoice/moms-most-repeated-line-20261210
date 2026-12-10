#!/usr/bin/env python3
"""Make.fun entry: "Your Mom's Most Repeated Line".

This program writes a single sentence to /output/entry.txt — the
sentence the entrant's mom repeats most often, word for word the way
she says it at home.

The sentence, in Indonesian:
    Jangan duduk di lantai dingin, nanti masuk angin — lantainya baru dipel!

In English: "Don't sit on the cold floor, you'll catch masuk angin —
the floor was just mopped!" Masuk angin is the folk ailment every
Indonesian mother blames on cold floors, draughts and wet hair, and
"baru dipel" is the exact recurring scene: she has just mopped, the
tiles are cold and still damp, and there you are sitting on them.
Again.

Stdlib only. No network access, no files read from outside this repo.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "Jangan duduk di lantai dingin, "
    "nanti masuk angin — lantainya baru dipel!"
)


def write_entry() -> None:
    """Write the line to /output/entry.txt with mode 0644."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
