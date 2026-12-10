#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry (program/v1).

Writes one line — the sentence the entrant's mom has repeated ten
thousand times, in her own words — to /output/entry.txt.

Stdlib only: no third-party imports, no network, no files read from
outside this repository.
"""

import os

LINE = "Jangan duduk di lantai dingin, nanti masuk angin \u2014 lantainya baru dipel!"

# The line, in English: "Don't sit on the cold floor, you'll catch
# masuk angin (the wind) — the floor was just mopped!" "Masuk angin"
# is the folk ailment every Indonesian mom blames on cold floors, cold
# wind and wet hair; "baru dipel" (just mopped) is the exact recurring
# moment — she has just mopped, the tiles are cold and damp, and there
# you are, sitting on them. Again.


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
