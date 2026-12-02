#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire -- make.fun entry.

Writes one plain-text line that sells sunscreen to a vampire to
/output/entry.txt (the path the program/v1 harness gates on:
UTF-8 text of 1 to 199 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided mount.
"""

import os
from pathlib import Path

# Revised after the first draft above: the brief weighs convincing
# right after funny, so the pitch has to give the vampire something
# to want, not just something to fear. The beach version sells the
# one thing a vampire has never had -- a sunrise that is a view
# instead of an execution -- and the turn from "execution" to
# "view" carries the laugh without a coffin, mirror or garlic joke.
LINE = (
    "Vampires: one coat of SPF 100 and the beach stops being an "
    "execution and starts being a view."
)

MAX_CHARS = 199


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
