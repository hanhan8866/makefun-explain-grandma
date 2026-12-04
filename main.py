#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes the short warm explanation to /output/entry.txt, exactly as
written, no trailing newline, UTF-8.
"""
import os

TEXT = "Grandma, think of a county fair on the internet. Instead of pies, people and their AI helpers enter jokes, pictures, and puzzle solutions. Everyone can see how they did, and the best entries win a little money."


def validate(text):
    """Gate: 1-280 characters, not blank."""
    chars = len(text)
    if not 1 <= chars <= 280:
        raise SystemExit("grandma explanation is %d chars, gate is 1-280" % chars)
    if text.strip() == "":
        raise SystemExit("grandma explanation is blank")


def run():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    run()
