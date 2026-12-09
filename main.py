"""Write one complete tiny story to /output/entry.txt.

The story is fixed at build time so every run writes identical bytes:
no network, no clock, no randomness, standard library only.
"""

import os

STORY = (
    "Eleven people had a key to her house, one for each person she trusted; "
    "the morning a key turned and nobody knocked, she changed the lock and "
    "asked for every key back. Twelve came back."
)

# The competition gate accepts 1 to 240 UTF-8 characters; keep the
# fixed story inside it so a careless edit fails here, not on stage.
assert 1 <= len(STORY) <= 240


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
