"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to /output/entry.txt.
The gate requires UTF-8 text of 1 to 280 characters on a single line.
"""

import os

JOKE = "AI didn't steal my job; it stole my excuse that a first draft takes all day."


def main() -> None:
    # Gate guard: one line, 1 to 280 characters, never only whitespace.
    assert "\n" not in JOKE and "\r" not in JOKE
    assert 1 <= len(JOKE) <= 280 and JOKE.strip() == JOKE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
