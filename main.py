"""Your Houseplant Writes Your Performance Review.

Writes exactly one line (197 characters, within the 1-200 gate) to
/output/entry.txt, creating the directory if needed, and prints it.
No input, no network, no randomness: the same review every run.
"""

import os

ENTRY = (
    "Below Expectations: two panic-floods, one 19-day holiday with no cover, "
    "left facing a wall, and my three yellow leaves rebranded as 'autumnal' "
    "for guests — recommend a PIP (Plant Improvement Plan)."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
