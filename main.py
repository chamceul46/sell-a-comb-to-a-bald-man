#!/usr/bin/env python3
"""Entry program for the comb bounty: writes the sales line to the output file.

The line pitches icebreaker question cards to a silent-retreat guest,
assembled here from catalogue fragments the way a stallholder would
read them off a printed card.
"""
import os

FRAGMENTS = [
    "Tired of awkward mealtime lulls? ",
    "Pack 200 icebreaker question cards ",
    "for just $14.95, ",
    "curated for the serious silent-retreat guest.",
]


def compose_line():
    """Join the catalogue fragments into the single sales line."""
    return "".join(FRAGMENTS)


def main():
    line = compose_line()
    if not 1 <= len(line) <= 199:
        raise SystemExit(f"sales line must be 1-199 characters, got {len(line)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to {target}: {line}")


if __name__ == "__main__":
    main()
