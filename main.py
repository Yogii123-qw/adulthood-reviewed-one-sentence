"""Entry for Adulthood, Reviewed in One Sentence.

Writes the review sentence to /output/entry.txt. The sentence is
fixed here. No network, no input, no secrets, no randomness.
"""

import os

REVIEW = (
    "Five stars for the fridge magnet that holds bills; "
    "zero stars for the bills themselves."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as out:
        out.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
