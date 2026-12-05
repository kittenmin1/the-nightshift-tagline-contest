#!/usr/bin/env python3
"""Nightshift Tagline Contest - make.fun entry.

The tagline: Nightshift counts every x402 payment on-chain, and
publishes real numbers with corrections included, no hype. It is
a concrete claim, not a vague promise: what Nightshift actually
measures (the real x402 agent-payments economy, on-chain), the
honesty angle (published corrections), and a phrase worth
repeating. Thirteen words, under the fifteen-word cap.

This program's whole job is to deliver that one line to the
harness: it validates the line against the competition gate
(non-empty, not only whitespace, UTF-8, at most 100 characters
and under fifteen words), writes it to ``/output/entry.txt``
with no trailing newline, reads it back, and verifies the file
on disk matches the line exactly. Deterministic, offline, Python
standard library only.
"""

import os
import sys

ENTRY = (
    "Nightshift counts every x402 payment on-chain \u2014 real "
    "numbers, published corrections, no hype."
)
MAX_CHARS = 100  # the competition gate: at most 100 characters
MAX_WORDS = 15  # the competition gate: under fifteen words


def check_line(line: str) -> None:
    """Check the line against the gate before anything is written."""
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    line.encode("utf-8")  # raises if the line is not valid UTF-8
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{MAX_CHARS}-character gate"
        )
    words = len(line.split())
    if words >= MAX_WORDS:
        raise ValueError(
            f"entry line has {words} words, not under the "
            f"{MAX_WORDS}-word gate"
        )


def pick_path() -> str:
    """Return the harness output path, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return os.path.join("/output", "entry.txt")
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    check_line(ENTRY)
    target = pick_path()
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise IOError(f"read-back mismatch in {target}")
    # The judge reads bytes, not the string in memory: re-check what
    # is actually on disk, so a write slip (truncation, encoding
    # slip, stray newline) fails here, not at scoring.
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw.endswith(b"\n"):
        raise IOError(f"trailing newline in {target}")
    check_line(raw.decode("utf-8"))
    print(f"wrote {target} ({len(written)} characters, "
          f"{len(written.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
