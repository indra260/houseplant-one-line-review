"""Your Houseplant's One-Line Review of You — deterministic entry writer.

Writes exactly one line (no trailing newline) to /output/entry.txt when
/output exists, otherwise to output/entry.txt relative to the working
directory. Standard library only; no randomness, clock, or network.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 199

ENTRY = (
    "I don't have a caretaker, I have weather: eleven days of drought, "
    "one panicked flood, blinds shut at noon\u2014then he calls my brown "
    "leaf dramatic."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    # Self-check against the sealed gate: UTF-8 text, 1-199 characters,
    # not only whitespace, single line.
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
