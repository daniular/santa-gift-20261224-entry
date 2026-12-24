"""Santa's one-line excuse for delivering the wrong gift.

The excuse blames an elf's mislabelled box -- socks tagged
'bike' -- and pays off in the last few words: Santa turning
his own coal threat on the North Pole staff. The flustered
'Ho ho ho—sorry!' opening keeps it in Santa's voice, and the
joke lands on one reading with no setup to explain.
"""

from pathlib import Path

LINE = "Ho ho ho—sorry! The elves labelled these socks 'bike.' Someone at the North Pole is getting coal this year."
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
