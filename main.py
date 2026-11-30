#!/usr/bin/env python3
"""One Funny Line — writes a single original one-liner to /output/entry.txt.

Deterministic: the same line every run. No network, no input, no secrets.
"""
import os

LINE = (
    "I finally taught my dog to fetch my slippers, and now he brings me "
    "the neighbor's slippers, one at a time, like a tiny landlord collecting rent."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
