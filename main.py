"""Write one complete tiny story to /output/entry.txt.

The story is fixed at build time so every run writes identical bytes:
no network, no clock, no randomness, standard library only.
"""

import os

STORY = (
    "Every morning Marta left two cups out for her late husband; "
    "on the first morning she poured only one, she set the second "
    "cup in the garden, and by spring it held the first tulip."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
