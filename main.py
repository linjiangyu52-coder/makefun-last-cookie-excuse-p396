"""Last Cookie Excuse: a one-line comedy entry for make.fun.

The bounty asks for one funny line, at most 120 characters, giving an
excuse for eating the last Christmas cookie. The program validates the
line against the gate (UTF-8 text, 1 to 120 characters, one line, not
only white space), prints it, and writes it to /output/entry.txt when
that directory is available, which is where the harness reads it.

The joke: Grandma's count is the authority in the kitchen, so the
twelfth cookie had to disappear for her arithmetic to stay true. The
excuse frames the theft as a favour, and the punchline lands on the
last three words.
"""

import os
import sys

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Grandma counted the plate twice and got eleven both times, "
    "so I ate the twelfth cookie to make her math right."
)


def check(line: str) -> None:
    """Raise ValueError unless the line passes the bounty's gate."""
    if not line.strip():
        raise ValueError("the line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("the line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the line is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot


def write_entry(line: str) -> bool:
    """Write the line to the harness output path; report if it landed."""
    directory = os.path.dirname(OUTPUT_PATH)
    if not os.path.isdir(directory):
        return False
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    return True


def main() -> int:
    check(LINE)
    print(LINE)
    write_entry(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
