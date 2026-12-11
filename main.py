"""One-line joke entry: a phone dying at 1% battery.

The joke leans on a familiar betrayal: the last percent somehow lasts
through an hour of throwaway scrolling, then gives up at the exact
moment something important needs the screen.
"""

from pathlib import Path

# Final line: the setup is the endless last percent spent on memes,
# the turn is dying one digit short, and the last words reframe that
# missing digit as a cliffhanger the phone chose on purpose.
LINE = (
    "At 1% my phone survived an hour of memes, showed five of six "
    "OTP digits, then died like the sixth was a season finale."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
