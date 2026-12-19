#!/usr/bin/env python3
"""Cat's Out-of-Office (v8): print the winning one-line auto-reply.

The entry is the cat's out-of-office reply to whoever emailed Dave
while Dave is on vacation. It is written to entry.txt inside the
output directory (MAKEFUN_OUTPUT_DIR if set, else /output) and
printed to stdout, after a self-check against the competition gate
(1-200 characters; this entry also targets <=195 bytes).
"""

import os
import sys

ENTRY = (
    "Dave's on vacation. I slept in his suitcase, so he's at the "
    "beach in my bell collar. Shake a treat bag at 6; he'll come "
    "running."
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
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing space")
    return chars, nbytes


def main() -> int:
    chars, nbytes = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)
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
