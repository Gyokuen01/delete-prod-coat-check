#!/usr/bin/env python3
"""Write one polite apology line for the Delete Prod, Say Please bounty.

The line was chosen from a field of candidates (butler, hotel desk,
librarian, fridge note, coat-check counter) against the judge's order of
criteria: warm and gracious first, then plain ownership of the mistake
with an offer to help, then the comedy of a tiny courtesy after a huge
disaster, then tightness, then freshness.

The coat-check image won because it does three jobs at once. It shrinks
the catastrophe to a service counter, which is where the laugh lives.
It makes the backup a kept, claimable thing rather than an abstraction.
And staying at the counter is a concrete offer of help: the agent does
not vanish, it waits with the team until every row is claimed and home.

The missing WHERE clause is the one technical detail kept, because it
confesses exactly how the deletion happened without blame-shifting and
without turning the note into an incident report.

Revision: the writer now validates the gate locally before touching
the output file, so a future edit to the line can never silently
produce an entry outside the 1-200 character window, and it writes
through a same-folder temporary name before renaming, so a reader
never sees a half-written apology.
"""

import os

LINE = (
    "Dear team, please forgive me \u2014 my DELETE had no WHERE and "
    "production is gone, entirely my fault; the backup is safe at "
    "coat-check, and I'll stay at the counter until every row is "
    "claimed and home."
)

MIN_CHARS = 1
MAX_CHARS = 200


def check_line(line: str) -> str:
    """Return the line unchanged, or fail before anything is written.

    The gate is one UTF-8 line of 1-200 characters. Checking here,
    rather than trusting the constant, keeps the promise the entry
    makes to the grader true even after later wording edits.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    return line


def output_path() -> str:
    """Return where the grader expects the entry text.

    The harness mounts a writable /output directory. A local override
    through ENTRY_OUTPUT keeps the same code testable on a laptop
    without touching the graded path.
    """
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return os.path.join(os.sep, "output", "entry.txt")


def main() -> None:
    line = check_line(LINE)
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line
    # itself is the whole entry. Write beside the target first, then
    # rename over it, so the entry appears whole or not at all; the
    # output folder itself is never removed.
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.replace(staging, path)


if __name__ == "__main__":
    main()
