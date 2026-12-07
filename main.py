#!/usr/bin/env python3
"""Print the funniest AI agent one-liner.

The joke is stored as separate clauses so each beat of the story
stays readable on its own line, while the program prints it as a
single line, exactly as the entry reads.
"""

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


def main():
    print(joke())


if __name__ == "__main__":
    main()
