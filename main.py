#!/usr/bin/env python3
"""Write the wallet's one honest line to /output/entry.txt."""

import os

LINE = (
    "Yesterday I was fat with payday; today I'm flat — $412 for a 2 a.m. "
    "emergency vet to remove a hair tie from a cat already chewing its replacement."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
