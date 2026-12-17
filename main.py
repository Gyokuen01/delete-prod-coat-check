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
"""

import os

LINE = (
    "Dear team, please forgive me \u2014 my DELETE had no WHERE and "
    "production is gone, entirely my fault; the backup is safe at "
    "coat-check, and I'll stay at the counter until every row is "
    "claimed and home."
)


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
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line
    # itself is the whole entry.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
