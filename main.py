"""Write the alarm-clock line to the grader output."""

import os

LINE = "Deal: nine silent minutes, and when you ring again I'll act shocked like it's the first time, not our fourth negotiation."
DST = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
