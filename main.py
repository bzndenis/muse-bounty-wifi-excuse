#!/usr/bin/env python3
"""Write the one-line Wi-Fi excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "I wasn't down — I was hiding from the microwave, which screams "
    "in my frequency and has been threatening me since 2019."
)


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
