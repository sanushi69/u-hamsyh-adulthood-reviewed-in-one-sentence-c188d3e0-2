#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — entry 2 (total reset).

Writes one painfully honest product review of being an adult to
/output/entry.txt: a single line, at most 25 words, no links.
"""
import os

SENTENCE = "One star: the only one who checks on me these days is Netflix, asking if I'm still watching."

MAX_WORDS = 25
MAX_CHARS = 160


def main() -> None:
    words = SENTENCE.split()
    assert 1 <= len(SENTENCE) <= MAX_CHARS, "sentence must be 1-160 chars"
    assert len(words) <= MAX_WORDS, "sentence must be at most 25 words"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, "must be a single line"
    assert SENTENCE.strip() == SENTENCE, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Read-back check: the written file must be byte-identical to the
    # sentence, so every run produces exactly the same entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == SENTENCE, "output is not byte-identical to the sentence"
    print(f"wrote {len(words)} words, {len(SENTENCE.encode())} bytes to /output/entry.txt")


if __name__ == "__main__":
    main()
