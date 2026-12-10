#!/usr/bin/env python3
"""The Houseplant's Long Memory: one polite, cutting line."""
import os

ENTRY = (
    "Please, take your time — since March I've logged 19 dry Tuesdays, "
    "three dropped leaves, and one apology, addressed to the cat."
)


def main() -> None:
    assert len(ENTRY) <= 200, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
