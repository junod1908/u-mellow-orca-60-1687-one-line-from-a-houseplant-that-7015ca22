"""Entry for One Line From a Houseplant That Has Given Up.

Writes the houseplant's one line to /output/entry.txt. The plant resigns
from the exact role that got it neglected — being "the easy plant" — and
hands the succulent both halves of that job: the neglect and the
compliment that excused it.
"""

import os

LINE = (
    "I have resigned from being the easy plant; the succulent can "
    "inherit the neglect and the compliment."
)


def main() -> None:
    # Gate: one line, 1-160 characters. This line is exactly 100.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
