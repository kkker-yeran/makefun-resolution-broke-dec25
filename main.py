#!/usr/bin/env python3
"""Entry for make.fun bounty: The Resolution I Already Broke: One Funny Line."""

import argparse
import os

TEXT = (
    "My resolution was to save money; I broke it on Jan 2 buying a planner "
    "to track my savings, then a $40 pen just to write "
    "'stop buying stuff' in it."
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path to write the entry to (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    assert TEXT.isascii(), "Entry must be ASCII only"
    assert "\n" not in TEXT and "\r" not in TEXT, "Entry must be a single line"
    assert len(TEXT) <= 160, f"Entry must be at most 160 characters, got {len(TEXT)}"

    output_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(output_dir, exist_ok=True)
    with open(args.output, "w", encoding="ascii", newline="\n") as f:
        f.write(TEXT + "\n")

    print(TEXT)


if __name__ == "__main__":
    main()
