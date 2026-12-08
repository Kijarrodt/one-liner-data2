#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

A one-line entry for the make.fun bounty of the same name. The program
holds the winning line as a constant, sanity-checks its length, and
writes it to /output/entry.txt so the grader can read it.
"""

ENTRY = (
    "After careful analysis, I renamed every variable to data2: unique names "
    "created 47 different ways to be wrong, while data2 is wrong in exactly "
    "one way, which I have memorized."
)

MIN_LEN = 1
MAX_LEN = 200
OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Validate the line's length, then write it to the output file."""
    length = len(ENTRY)
    if not MIN_LEN <= length <= MAX_LEN:
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {length}: "
            f"{ENTRY[:60]!r}..."
        )
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    # Make sure the grader (a different user) can read the result.
    import os

    os.chmod(OUTPUT_PATH, 0o644)


def main() -> None:
    write_entry()
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
