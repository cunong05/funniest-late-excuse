"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt (the make.fun program/v1 harness output path).
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my GPS rerouted me through a medieval reenactment, "
    "and the knights wouldn't let me pass until I swore fealty to our office Wi-Fi router."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
