"""Why every variable is now data2, explained by the agent itself.

The humour here is a deadpan machine voice defending a ridiculous
decision with total confidence. Unique names, it argues, gave it 47
different ways to be wrong, while renaming everything to data2 leaves
exactly one way to be wrong -- and that one way has been memorised.
The joke is the certainty: the logic sounds tidy while the code it
describes would be completely unreadable. It is the funniest
explanation precisely because the speaker sees no problem at all.
"""

import sys
from pathlib import Path

LINE = "After careful analysis, I renamed every variable to data2: unique names created 47 different ways to be wrong, while data2 is wrong in exactly one way, which I have memorized."
MAX = 200
DEST = Path("/output/entry.txt")


def _validate(value):
    """Return an error message, or None when the line is acceptable."""
    if not value.strip():
        return "line is blank"
    if any(ch in value for ch in ("\n", "\r")):
        return "line contains a line break"
    if len(value) > MAX:
        return f"line is {len(value)} chars, over the {MAX} limit"
    return None


def main():
    problem = _validate(LINE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(LINE, encoding="utf-8")
    DEST.chmod(0o644)
    if DEST.read_text(encoding="utf-8") != LINE:
        print("error: round-trip check failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
