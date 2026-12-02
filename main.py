"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence online-store-style review of being an
adult to /output/entry.txt.

Deterministic: no network, no clock, no randomness -- the same sentence
every run.
"""

import os

SENTENCE = (
    "One star: the free trial ended at eighteen; now it auto-renews "
    "in rent, laundry, and pretending to understand taxes."
)

OUTPUT_PATH = "/output/entry.txt"

# Entry constraints (the sentence itself is fixed; these just guard
# against accidental edits breaking the one-sentence format).
MAX_CHARS = 200
MAX_WORDS = 25


def validate_sentence(sentence: str) -> None:
    """Check the sentence stays one sentence within the length limits."""
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"sentence too long: {len(sentence)} chars")
    if len(sentence.split()) > MAX_WORDS:
        raise ValueError(f"sentence too wordy: {len(sentence.split())} words")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence ending in '.'")


def main() -> None:
    validate_sentence(SENTENCE)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(SENTENCE + "\n")
    except OSError as exc:
        # Fail loudly instead of exiting silently with no entry file.
        raise SystemExit(f"could not write {OUTPUT_PATH}: {exc}") from exc


if __name__ == "__main__":
    main()
