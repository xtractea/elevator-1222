"""One line, in the elevator's own voice, excusing the stop.

The grudge is specific rather than generic: not 'I needed a break' but
a named floor, a named passenger habit (the alarm button treated as a
snooze bar), and a petty, deliberate consequence in the back half.
"""
from pathlib import Path

WHERE = "between 7 and 8"
GRUDGE = "the man from 8 presses my alarm button like a snooze bar"
PAYBACK = "today he can finally hear himself think"


def excuse() -> str:
    return f"I stopped {WHERE} because {GRUDGE}, and {PAYBACK}."


def main() -> None:
    text = excuse()
    assert len(text) <= 160, len(text)
    assert "\n" not in text and not text.startswith('"')
    # First-person voice, concrete grudge, punchline in the back half.
    assert text.startswith("I stopped") and "alarm button" in text[40:]
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
