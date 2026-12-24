"""Santa's one-line excuse for delivering the wrong gift.

The naughty-or-nice list is Santa's ultimate authority, so the
joke lets modern autocorrect corrupt it: a bike becomes socks,
and Santa hides behind the list rather than admit fault. The
'Ho ho ho' opening keeps it unmistakably in Santa's voice.
"""

from pathlib import Path

LINE = "Ho ho ho, sorry — the naughty-or-nice list autocorrected 'bike' to 'socks', and who is Santa to argue with the list?"
OUTPUT = Path("/output/entry.txt")


def check(line: str) -> str:
    # One line only, and inside the 200-character gate with room
    # to spare for the trailing newline in the output file.
    assert "\n" not in line, "entry must be a single line"
    assert 0 < len(line) + 1 <= 200, "entry is empty or too long"
    return line


def main() -> None:
    check(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
