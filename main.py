"""Cat's Out-of-Office v3: writes the cat's one-line auto-reply to /output/entry.txt."""

import os

LINE = (
    "Dave's cat here: he's on vacation until Monday. "
    "Your email triggered my feeder, so I expect breakfast every time you write. "
    "Choose your next message carefully."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
