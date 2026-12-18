"""Cat's Out-of-Office — make.fun entry.

Writes the winning one-line cat out-of-office auto-reply to
/output/entry.txt and prints it. The line is addressed to the email
sender; the cat's owner (Dave) stays in the third person, and the
sender is pulled into the consequence: one more email and the cat
knocks Dave's 'World's Best Boss' mug off the desk, then frames
the sender for it.
"""

from pathlib import Path

ENTRY = (
    "Dave is on vacation until Monday, and I am guarding his inbox. "
    "Send another email and I will knock his 'World's Best Boss' mug "
    "off the desk, then tell him you did it."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Self-check against the competition gate (1-200 characters) before
    # writing, counting bytes as well as characters so a future edit
    # with multi-byte punctuation cannot slip past the limit unnoticed.
    char_count = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    if not 1 <= char_count <= 200:
        raise ValueError(
            f"Entry is {char_count} characters; gate is 1-200."
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({byte_count} bytes, {char_count} characters)")


if __name__ == "__main__":
    main()
