#!/usr/bin/env python3
"""Write the bus's one-sentence excuse (side mirror, timetable, umbrella) to /output/entry.txt."""
import os

SENTENCE = (
    "I saw you waving in my side mirror, but I was four minutes behind "
    "the timetable taped above my windshield and your umbrella looked "
    "far more committed to this stop than I was."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
