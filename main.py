#!/usr/bin/env python3
"""Write one funny alarm-clock excuse to /output/entry.txt."""

import os

LINE = (
    "You set me for 7, snoozed me six times, then threw me across "
    "the room: I took that as your formal resignation from mornings."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
