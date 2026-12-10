#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes a single one-line joke about Wi-Fi passwords to /output/entry.txt.
The joke is a fixed, hand-written line: deterministic, no network, no
external input, so the grader sees exactly the same text on every run.
"""

import os

JOKE = "My Wi-Fi password is my ex's name \u2014 I type it every day and it still won't let me in."


def main() -> None:
    text = JOKE.strip()
    # Gate: 1 to 140 characters, UTF-8, not only whitespace.
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars, outside 1-140"
    assert text.strip(), "joke is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
