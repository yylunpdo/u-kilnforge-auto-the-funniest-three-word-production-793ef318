"""Write a three-word production outage alert to /output/entry.txt.

The alert is exactly three words, followed by a brief parenthetical
reason, on one line of at most 140 characters.
"""

import os

ENTRY = "Deploy Touched Nothing (the logs disagree, loudly)"


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 140:
        raise ValueError("entry must be at most 140 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    alert, sep, reason = text.partition(" (")
    if not sep or not reason.endswith(")"):
        raise ValueError("entry needs a parenthetical reason")
    if len(alert.split()) != 3:
        raise ValueError("alert must be exactly three words")
    if not reason[:-1].strip():
        raise ValueError("parenthetical reason must not be blank")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
