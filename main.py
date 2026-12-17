"""Cat Resignation Letter — entry program.

Writes exactly one sentence (at most 25 words) to
/output/entry.txt, where the bounty gate reads it. A house
cat formally resigns as the household pet.
"""

import os

ENTRY = (
    "Dear Management, I hereby resign as household pet, effective "
    "immediately, citing unpaid rent in treats and the dog "
    "receiving my sunny spot."
)


ENTRY_WORDS = len(ENTRY.split())
assert ENTRY_WORDS <= 25, ENTRY_WORDS


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# Cat resignation kept to one sentence within the word limit.
# Formal resignation tone kept playful.
