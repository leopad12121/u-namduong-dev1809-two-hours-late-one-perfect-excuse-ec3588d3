"""Emit the chosen late-excuse line as entry.txt.

The program is intentionally tiny and deterministic: the same
bytes come out on every run, with no network or clock access.
"""

import os

# The line is assembled from two halves so the joke's turn
# (alarm -> divorce -> consequences) stays easy to spot.
OPENING = "Sorry - my alarm filed for divorce at 6, my phone joined it, "
ENDING = "and I woke up two hours into the consequences. Online now."
ENTRY = OPENING + ENDING


def destination():
    """Return the output directory the runner asked for."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Read the file back so a truncated write fails loudly
    # here instead of silently shipping a broken entry.
    with open(target, encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    print(f"entry.txt: {len(written)} characters")


if __name__ == "__main__":
    main()
