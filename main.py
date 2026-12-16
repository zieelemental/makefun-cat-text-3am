#!/usr/bin/env python3
"""Funniest one-line text from the cat.

A deadpan 3:04 AM incident report that stacks denial, a demand
for a treat, and a request for an alibi -- three beats of guilt
in a single line, written as if the cat typed it itself.
"""
import os

# The judge reads a single plain-text file; keep its name in one place.
OUTPUT_NAME = "entry.txt"
# Local runs without MAKEFUN_OUTPUT_DIR land here instead of /output.
FALLBACK_DIR = os.path.join(".", "output")

# Strategy, beat by beat:
# 1. The specific 3:04 AM timestamp sells the cover-up -- nobody
#    files an incident report at that hour unless they caused it.
# 2. "a glass fell" admits the scene while dodging the culprit.
# 3. "nobody saw anything" is the denial, stated too confidently.
# 4. Demanding a treat for "my trauma" flips the cat into victim.
# 5. Ending on "an alibi" lands the punchline last, where a
#    one-liner needs it, and quietly confesses everything.
# The entry stays a single line; ENTRY_LINES holds that one line
# so the join below matches the other text entries' shape.
ENTRY_LINES = [
    "Incident report 3:04 AM: a glass fell, nobody saw anything, I require a treat for my trauma and an alibi.",
]
ENTRY = "\n".join(ENTRY_LINES)


def output_path(out_dir: str) -> str:
    """Return the entry.txt path inside the given output directory."""
    return os.path.join(out_dir, OUTPUT_NAME)


def write_entry(out_dir: str) -> None:
    """Create out_dir if needed and write ENTRY with a trailing newline."""
    os.makedirs(out_dir, exist_ok=True)
    with open(output_path(out_dir), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def main() -> None:
    """Write to MAKEFUN_OUTPUT_DIR, falling back to ./output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(out_dir)
    except OSError:
        write_entry(FALLBACK_DIR)


# Deterministic entry point: same text on every run, no external input.
if __name__ == "__main__":
    main()
