"""Write one entry line to /output/entry.txt.

This script exists for a make.fun one-liner bounty. It keeps a single
line of text, checks the line fits inside the bounty's length limit,
and writes it out as UTF-8 with no trailing newline. It needs nothing
beyond the Python standard library, so it runs wherever python3 is installed.
"""

import os

LINE = "My thumb slipped, my soul left my body, and autocorrect filed your three paragraphs under 'seen'. I meant every letter of that k. All one of them."

MAX_LEN = 280


def main():
    """Check the line length, then write it to /output/entry.txt."""
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"LINE must be between 1 and {MAX_LEN} characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
