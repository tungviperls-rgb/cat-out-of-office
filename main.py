"""Cat's Out-of-Office v2: writes the cat's one-line auto-reply to /output/entry.txt."""

import os

LINE = (
    "Auto-reply from Dave's cat: he's on vacation until Monday. "
    "I've accepted your meeting for him and put you on litter-box duty "
    "Thursdays, starting tonight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
