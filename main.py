from pathlib import Path

LINE = (
    "Day three update: the five-minute task is now load-bearing, "
    "I have named the bug, and we are expecting a small refactor in the spring."
)


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be one line of 1-280 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
