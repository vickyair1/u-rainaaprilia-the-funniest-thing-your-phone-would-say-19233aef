#!/usr/bin/env python3
"""Entry for The Funniest Thing Your Phone Would Say.

The phone gets the last word here. After three hundred
face-first drops it still lights its screen for the hand
that dropped it, then dares that hand to find a human
with the same loyalty. One grievance, one pun, one dare.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 200

PHONE_LINE = (
    "You've dropped me 300 times, face-first, and I still "
    "light up when you pick me up; find a human who does that."
)


def check_shape(text: str) -> str:
    """Return text unchanged when it fits the gate, else raise.

    The gate counts characters, so the length test below
    mirrors it exactly; the encode call just proves the
    line survives as UTF-8 on its way to the judge.
    """
    if text.strip() == "":
        raise ValueError("blank text never reaches the judge")
    if "\n" in text or "\r" in text:
        raise ValueError("the phone gets one line, not two")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"{len(text)} chars breaks the 1-200 gate")
    text.encode("utf-8")
    if not text.endswith("."):
        raise ValueError("the dare needs its full stop")
    return text


def emit(text: str) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    emit(check_shape(PHONE_LINE))
