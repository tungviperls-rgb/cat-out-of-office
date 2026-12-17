"""Cat's Out-of-Office: writes the cat's one-line auto-reply to /output/entry.txt."""

import os

LINE = (
    "Auto-reply from the cat: my human is on vacation until Friday, so "
    "I've filed your email under the couch with his 14 hair ties. "
    "He'll find neither."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
