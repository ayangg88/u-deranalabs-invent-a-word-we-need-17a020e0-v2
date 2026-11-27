#!/usr/bin/env python3
"""Roomnesia: a blend of "room" and "amnesia" for the moment you walk
into a room and forget why you came in. Writes the single-line entry
to /output/entry.txt for the make.fun judge.
"""

import os

ENTRY = "roomnesia (n.) — walking into a room and forgetting why you came in."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
