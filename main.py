"""One punchy excuse for being late to work, one line (<=140 chars)."""

import os

LINE = (
    "Sorry I'm late — my cat sat on my keyboard and formally approved my "
    "request to work from home, and I respect the chain of command."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
