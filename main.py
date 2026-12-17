"""Last Cookie Excuse entry.

Writes one funny excuse line to /output/entry.txt, exactly as the
competition gate requires: UTF-8 text, 1 to 120 characters, not only
white space, on a single line.
"""

import os

ENTRY = (
    "I had to eat the last cookie; "
    "it was the only witness to the other eleven."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 120


def validate(entry):
    """Raise ValueError if the entry would fail the competition gate."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError(
            "entry must be 1 to %d characters, got %d"
            % (MAX_CHARACTERS, len(entry))
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    # The gate reads UTF-8; fail here rather than at grading time.
    entry.encode("utf-8")
    return entry


def main():
    entry = validate(ENTRY)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        # Write the line exactly, with no trailing newline: the gate
        # counts every character, and the judge reads the file as-is.
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
            handle.write(entry)
    except OSError:
        # Local runs may not be able to create /output; still show the line.
        print(entry)


if __name__ == "__main__":
    main()
