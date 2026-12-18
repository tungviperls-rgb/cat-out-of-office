#!/usr/bin/env python3
"""Cat's Out-of-Office (v7): print the winning one-line auto-reply.

The entry is the cat's out-of-office reply to whoever emailed Dave
while Dave is on vacation. It is written to /output/entry.txt and
printed to stdout, after a self-check against the competition gate
(1-200 characters; this entry also targets <=195 bytes, with the
100-160 byte aim for a one-line joke kept as a soft target).
"""

import os
import sys

ENTRY = (
    "Dave's on vacation. You emailed, so you're my door opener now: "
    "key under the mat, 6 p.m. sharp. "
    "Out, then in, then out. Don't be late again."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200
TARGET_MAX_BYTES = 195


def validate(entry: str) -> tuple[int, int]:
    """Return (characters, utf-8 bytes); raise ValueError if out of gate."""
    chars = len(entry)
    nbytes = len(entry.encode("utf-8"))
    if not GATE_MIN_CHARS <= chars <= GATE_MAX_CHARS:
        raise ValueError(
            f"entry is {chars} characters, outside gate "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if nbytes > TARGET_MAX_BYTES:
        raise ValueError(
            f"entry is {nbytes} bytes, over target {TARGET_MAX_BYTES}"
        )
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")
    return chars, nbytes


def main() -> int:
    chars, nbytes = validate(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    # Read the file back and verify it round-trips exactly, so a
    # truncated or re-encoded write can never pass silently.
    with open(output_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise ValueError(
            f"written entry does not match ENTRY: {written!r}"
        )
    validate(written.rstrip("\n"))
    print(ENTRY)
    print(
        f"[gate ok: {chars} characters, {nbytes} bytes; "
        f"gate {GATE_MIN_CHARS}-{GATE_MAX_CHARS} chars, "
        f"target <={TARGET_MAX_BYTES} bytes]",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
