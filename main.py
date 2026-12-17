"""Explain Your Job to Grandma in One Line.

Writes one sentence of at most 25 words explaining a modern job
(data / recommendation work) in terms a grandmother instantly
recognises: knowing someone is hungry before the fridge opens.
"""

import os

ENTRY = (
    "I teach computers to guess what you'll buy next, Grandma, "
    "like you knowing I'm hungry before I open your fridge."
)


def main() -> None:
    """Write the entry to /output/entry.txt and print it."""
    # Guard the caps: one sentence, at most 25 words, 200 characters.
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
