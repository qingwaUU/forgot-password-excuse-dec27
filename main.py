"""Entry for the make.fun one-line excuse bounty.

Writes exactly one funny line (<=140 chars): the excuse given after
forgetting a password again, carrying one believable personal detail.
"""

import os

LINE = (
    "Forgot it again: Grandma said never write it down, then hid my "
    "hint somewhere safe. She's forgotten where too."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
