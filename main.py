#!/usr/bin/env python3
"""Write the toaster's one-line excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "You haven't emptied my crumb tray since March, so I held your "
    "sourdough down an extra minute — sorry, but that charcoal is "
    "my resignation letter."
)


def main() -> None:
    # Guard the entry format before writing: exactly one line, within
    # the 160-character limit, with no surrounding quotation marks.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 0 < len(LINE) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
