"""What the elevator would say — one line, max 120 chars.

The entry is the elevator speaking in its own voice. It opens with its
stock announcement, then turns petty: pressing the button twice does not
make it faster — it only tells the elevator who to drop off last.
"""

import os

# The elevator's line, in speaking order:
#   1. the announcement,  2. the observation,  3. the verdict.
# The verdict uses the elevator's own power — it controls the floor
# order — so the joke could come from no other machine.
SEGMENTS = [
    "Doors closing.",
    "Pressing the button twice won't make me faster",
    "— it just tells me who to drop off last.",
]

MAX_CHARS = 120


def build_entry():
    """Join the elevator's segments into the single entry line."""
    line = " ".join(SEGMENTS)
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return line


ENTRY = build_entry()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
