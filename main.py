"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Chosen line: the reporter blames the printer, but the subject line
confesses everything — leaning on the Copy button while rehearsing
quitting produced 200 copies of the resignation. One breath, general
audience, twist on the last words, and a fresh angle versus the
saturated delete/alarm/pet-name jokes in the field sample.
"""

import os

LINE = "Bug: printer made 200 copies of my resignation — I leaned on Copy while rehearsing quitting"

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and "\r" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
