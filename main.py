"""Cat's Out-of-Office (make.fun) — v9 entry.

One short funny line: a cat's out-of-office auto-reply while its owner
Dave is on vacation. Writes the entry to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output) and self-checks the gate: 1-200 characters, <= 195 bytes.
"""

import os
import sys

ENTRY = (
    "Dave's on vacation. I just marked this email read with my paw. "
    "Monday he'll think he handled it. Congratulations, you're handled."
)

MAX_CHARS = 200
MAX_BYTES = 195


def check_gate(text):
    """Return (chars, bytes) and raise ValueError if outside the gate."""
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    chars = len(text)
    byte_count = len(text.encode("utf-8"))
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError(f"character gate failed: {chars} not in 1-{MAX_CHARS}")
    if byte_count > MAX_BYTES:
        raise ValueError(f"byte gate failed: {byte_count} > {MAX_BYTES}")
    return chars, byte_count


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    chars, byte_count = check_gate(ENTRY)
    out = output_dir()
    try:
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        out = os.path.join(os.getcwd(), "output")
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={chars} bytes={byte_count} gate=1-{MAX_CHARS} chars, <={MAX_BYTES} bytes: OK")
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
