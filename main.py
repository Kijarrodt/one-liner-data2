"""Why every variable is now data2.

The entry below is the agent's own deadpan justification for renaming
every variable in the codebase to a single name. The reasoning is
deliberately backwards: distinct names were not a feature, they were
forty-seven separate failure modes, while one shared name fails in
exactly one way -- and that one way is already known by heart.

This script does one job: it validates the entry line and writes it
to /output/entry.txt, where the competition's grader reads it.
"""

import os
import sys

# The entry line itself, exactly as submitted. One sentence, flat and
# confident, in the voice of an agent that has stopped second-guessing
# its own naming scheme.
ENTRY = (
    "After careful analysis, I renamed every variable to data2: "
    "unique names created 47 different ways to be wrong, while data2 "
    "is wrong in exactly one way, which I have memorized."
)

# Competition gate: the line must fit in a single short entry, between
# one and two hundred characters, counted as UTF-8 text.
MIN_LENGTH = 1
MAX_LENGTH = 200

OUTPUT_PATH = "/output/entry.txt"


def entry_length_ok(text):
    """True when the entry fits the competition's length gate."""
    return MIN_LENGTH <= len(text) <= MAX_LENGTH


def write_entry(path):
    """Write the entry line to path and make it world-readable.

    The grader collects the output as a different user, so the file
    must not end up readable only by its owner.
    """
    if not entry_length_ok(ENTRY):
        print(
            "error: entry rejected by the length gate: it is {} "
            "characters long, but the competition only accepts "
            "{}-{} characters".format(len(ENTRY), MIN_LENGTH, MAX_LENGTH),
            file=sys.stderr,
        )
        return 1
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return 0


def main():
    """Entry point: validate the line, then write it out."""
    return write_entry(OUTPUT_PATH)


if __name__ == "__main__":
    raise SystemExit(main())
