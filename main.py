"""One Line Only: Your Cat's Honest Review of You.

Writes a single honest review, as the cat would give its human, to
/output/entry.txt. One line, at most 120 characters.
"""

import os

ENTRY = (
    "Five stars for the warm laptop, minus one because he closes "
    "the bedroom door at 3am right when my zoomies peak."
)


def main() -> None:
    # The gate requires 1 to 120 characters of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # One honest line, in the cat's own voice: praise the warm laptop,
    # dock a star for the closed door at peak zoomies hour.
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
