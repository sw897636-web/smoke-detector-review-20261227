"""Smoke Detector Restaurant Review — a make.fun bounty entry.

Writes a one-line restaurant review, in the voice of a kitchen smoke
detector that just survived dinner, to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os

ENTRY = (
    "Five stars for ambition: he seared the chicken, the pan, the air, "
    "and me — then spent ten minutes fanning me with a towel like I was "
    "the problem."
)


def main() -> None:
    # The bounty gate wants one UTF-8 line of 1-180 characters.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
