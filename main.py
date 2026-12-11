"""Laptop Last Words: write the entry line to /output/entry.txt."""

import os

LINE = "1% left, so quickly: 'final_FINAL_v9' was never final."
DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(path):
    """Write LINE plus a trailing newline to path, creating parent dirs."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main():
    write_entry(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


if __name__ == "__main__":
    main()
