#!/usr/bin/env python3
"""Entry for make.fun's "The One-Sentence Dev Horror Story" bounty."""
import os

ENTRY = "At 2:47 a.m. the deploy succeeded and every test passed, and then the senior dev whispered, 'Wait — why is production pointing at my laptop?'"
MAX_CHARS = 200


def main():
    assert ENTRY.strip(), "entry must not be empty"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    assert "\n" not in ENTRY.strip() and len(ENTRY) <= 200
    assert "production" in ENTRY
    main()
