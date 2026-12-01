"""One-line entry for make.fun: The Funniest Gym Excuse.

The funniest excuse for skipping the gym today, in a voice a real person
would actually use: a 2am pre-workout misfire, a spotless kitchen, and a
body convinced the workout already happened — the payoff lands in the
last few words, on one specific, vivid gym detail (squats).

The program writes the line to /output/entry.txt and enforces the
bounty gate: the entry must be UTF-8 text of 1-200 characters.
"""

import os

LINE = (
    "Skipping the gym today: my pre-workout kicked in at 2am, "
    "I deep-cleaned the whole kitchen, and now my quads "
    "are convinced we already did squats."
)

MIN_LEN = 1
MAX_LEN = 200


def validate(line: str) -> None:
    """Raise if the entry falls outside the 1-200 character gate."""
    length = len(line)
    if not MIN_LEN <= length <= MAX_LEN:
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {length}"
        )


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
