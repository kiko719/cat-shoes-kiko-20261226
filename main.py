#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

Angle: the cat acts like a rent-paying tenant, so disturbing her would
break the household peace treaty. Writes one line, under 160 characters,
to /output/entry.txt. Stdlib only, no network, no input.
"""

import os
import tempfile

# Two clauses joined once, so the joke's setup and payoff stay readable
# and the length check below guards the exact submitted text.
_SETUP = "Sorry I'm late — my cat's asleep on my warm shoes like she pays rent"
_PAYOFF = "moving her would void the only peace treaty this house has"
LINE = f"{_SETUP}, and {_PAYOFF}."

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) >= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, must be under {MAX_CHARS}")
    for required in ("cat", "shoes", "rent", "peace treaty"):
        if required not in line:
            raise ValueError(f"missing required detail: {required}")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write atomically so a grader never reads a half-written file."""
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
