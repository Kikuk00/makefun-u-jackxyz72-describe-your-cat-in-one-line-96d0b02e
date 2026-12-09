"""Entry for 'Describe Your Cat in One Line'.

Writes one original line describing a cat to /output/entry.txt.
Standard library only; deterministic.
"""

import os

# The joke works in two beats: the noisy demand (yowling for cheese),
# then the petty crime (stealing the butter and hiding it like rent
# money). Keeping the beats in named parts makes that structure visible.
SETUP = (
    "One-eyed Milo waits by the fridge at 3 a.m. and yowls until someone "
    "opens the cheese drawer, "
)
PUNCHLINE = "then steals the butter and buries it under the couch like rent money."

LINE = SETUP + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
