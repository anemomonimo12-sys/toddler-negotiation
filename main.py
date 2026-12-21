"""Toddler's One-Line Negotiation entry.

Writes one funny line (120 characters max) that a toddler says while
negotiating one more story with a parent, to /output/entry.txt.
"""

import os

LINE = (
    "Mama, one more story, please please — my eyes are sleepy, "
    "not my ears, and ears do the listening!"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space,
    # and truly one line (no newline characters).
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
