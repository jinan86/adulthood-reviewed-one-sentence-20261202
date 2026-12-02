"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence online-store-style review of being an
adult to /output/entry.txt.

Deterministic: no network, no clock, no randomness — the same sentence
every run.
"""

import os

SENTENCE = (
    "One star: the free trial ended at eighteen; now it auto-renews "
    "in rent, laundry, and pretending to understand taxes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
