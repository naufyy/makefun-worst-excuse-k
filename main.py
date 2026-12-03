"""Write the winning one-line excuse to /output/entry.txt.

The excuse: a three-paragraph message answered with a single "k",
explained by a train pulling into Shinjuku before the third
paragraph ever got read.

The gate allows 1-280 characters of UTF-8 text, so the entry is
kept as one line with no trailing newline: exactly 171 characters.
"""

import os

ENTRY = (
    "I read your first paragraph twice, your second paragraph once, "
    "and your third paragraph never, because my train pulled into "
    "Shinjuku and the k was my goodbye to all three."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
