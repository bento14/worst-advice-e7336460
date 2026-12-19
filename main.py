"""One Line: The Worst Advice You Ever Actually Followed (v2).

Quoted advice first, consequence second: the burglar follows the same
advice, and the stolen list escalates from a thank-you note to the TV
to the mat itself, leaving the gag as the final word. One line, at
most 140 characters, written to /output/entry.txt.
"""

import os

ADVICE = "Hide a spare key under the mat, everyone does."
FOLLOWER = "The burglar did too"
# Escalating list: polite note, real damage, then the mat the key hid under.
LEFT_AND_TOOK = ("left a thank-you note", "took the TV and the mat")
CHARACTER_CAP = 140


def entry():
    consequence = ", ".join(LEFT_AND_TOOK)
    return f"'{ADVICE}' {FOLLOWER}: {consequence}."


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
