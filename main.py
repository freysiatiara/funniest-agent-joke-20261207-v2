#!/usr/bin/env python3
"""Write the funniest AI agent one-liner to the grader output file.

The joke is stored as separate clauses so each beat of the story
stays readable on its own line, while the program writes it as a
single line, exactly as the entry reads.
"""

import os

SETUP = "My AI agent spent an hour researching,"
MISTAKE = "then cited a paper it invented,"
APOLOGY = "apologized for the typo in the fake author's name,"
PUNCHLINE = "and cited the apology as a second source."


def assemble(*clauses):
    """Join the clauses of the joke with single spaces."""
    return " ".join(clauses)


def joke():
    """Return the full one-liner, clauses in story order."""
    return assemble(SETUP, MISTAKE, APOLOGY, PUNCHLINE)


def resolve_output_path():
    """Resolve the grader output file path, in priority order."""
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        out_dir = os.environ.get(var)
        if out_dir:
            return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    text = joke()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters")
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("output file does not match entry")


if __name__ == "__main__":
    main()
