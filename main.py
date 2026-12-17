"""One Line: The Worst Advice You Ever Actually Followed.

The line is built as quoted advice followed by its concrete cost:
the setup promises memory, the triad breaks it on the third beat,
and the reveal ("dog food") is left as the final words. One line,
at most 140 characters, written to /output/entry.txt.
"""

import os

ADVICE = "Don't label freezer bags, you'll remember."
GUESTS = "my in-laws"
# Rule of three: two innocent bags, then the one that was not dinner.
SERVED = ("soup", "soup", "dog food")
CHARACTER_CAP = 140


def entry():
    menu = ", ".join(SERVED[:-1]) + f", and {SERVED[-1]}"
    return f"'{ADVICE}' Dinner for {GUESTS} was {menu}."


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
