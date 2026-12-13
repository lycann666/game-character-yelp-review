#!/usr/bin/env python3
"""Write the one-line Yelp review entry and verify it round-trips intact.

The review is a paladin rating the player who hoarded every healing
potion 'for later' and let him die clutching them. The two stars are
part of the joke: like everything else in his bag, they went unused.
"""

import os
import sys
from pathlib import Path

REVIEW = (
    "★★☆☆☆ I, your paladin, died clutching 47 healing potions you were "
    "saving 'for later.' Two stars, both unused — like everything else "
    "in my bag."
)

MAX_CHARS = 199


def check_line(line: str) -> list[str]:
    """Return every way `line` breaks the entry rules (empty = valid)."""
    problems = []
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append(f"length {len(line)} outside 1..{MAX_CHARS} characters")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline; the entry must be one line")
    controls = [ch for ch in line if ord(ch) < 0x20 or ord(ch) == 0x7F]
    if controls:
        problems.append(f"line contains control characters: {controls!r}")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if not line.strip():
        problems.append("line is only whitespace")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"line is not encodable as UTF-8: {exc}")
    return problems


def output_path() -> Path:
    """$MAKEFUN_OUTPUT_DIR/entry.txt when set, else output/entry.txt."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> int:
    problems = check_line(REVIEW)
    if problems:
        for problem in problems:
            print(f"invalid review: {problem}", file=sys.stderr)
        return 1

    target = output_path()
    payload = REVIEW.encode("utf-8")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        raw = target.read_bytes()
    except OSError as exc:
        print(f"could not write {target}: {exc}", file=sys.stderr)
        return 1

    # Byte-level round-trip: catches any newline translation, BOM or
    # encoding normalisation a text-mode comparison would forgive.
    if raw != payload:
        print(
            f"round-trip mismatch: wrote {len(payload)} bytes, "
            f"read back {len(raw)} bytes: {raw!r}",
            file=sys.stderr,
        )
        return 1
    try:
        written = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"written entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    problems = check_line(written)
    if problems:
        for problem in problems:
            print(f"written entry invalid: {problem}", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} characters to {target}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
