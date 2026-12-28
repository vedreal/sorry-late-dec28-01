"""Sorry I'm Late: write one late-reply excuse (84 chars) to /output/entry.txt.

Chosen by the scored candidate tournament in NOTES.md: the anti-forgetting
tactic (leaving the message open) backfires through banner blindness.
"""

import os

LINE = "Sorry, I left this open on my screen so I wouldn't forget, then it became wallpaper."


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
