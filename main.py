#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke (v2).

Writes a single joke about AI agents to the output path, resolved as:
ENTRY_OUTPUT, else OUTPUT_DIR / MAKEFUN_OUTPUT_DIR, else /output/entry.txt.
Stdlib only, deterministic, no extra output in the file.

The joke builds on the v1 line (fake citation + apology for the typo in
the fake author's name) and adds one final turn: the agent cites its own
apology as a second source.
"""

import os

JOKE = (
    "My AI agent spent an hour researching, then cited a paper it invented, "
    "apologized for the typo in the fake author's name, and cited the "
    "apology as a second source."
)


def resolve_output_path():
    """Return the output path from the environment, else the default."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        raise ValueError("entry text must be 1-280 non-whitespace characters")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    os.chmod(path, 0o644)
    # Read-back self-check: the file must hold exactly the entry text.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != JOKE:
        raise RuntimeError("read-back mismatch: entry.txt does not match JOKE")


if __name__ == "__main__":
    main()
