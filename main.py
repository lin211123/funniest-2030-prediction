"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic one-line prediction about 2030, at
most 160 characters, to /output/entry.txt. The joke pairs two
things that plausibly will work by 2030, a robot barista with a
memory and a self-parking car, against the one machine nobody
believes will ever change: the printer. Wholesome, all ages,
and believable enough to sting.
"""

import os

ENTRY = (
    "In 2030 the robot barista will quietly remember my order, my car will "
    "park itself, and my printer will still need me to turn it off "
    "and on."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
