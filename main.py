"""Emit a one-line review of the human experience."""

from pathlib import Path

ENTRY = (
    "Being human is rehearsing a phone call, then panicking when they "
    "actually answer; the fifth star is on hold: four stars."
)
OUTPUT_PATH = Path("/output/entry.txt")
STAR_ENDINGS = ("one star.", "two stars.", "three stars.", "four stars.", "five stars.")


def check_entry(text: str) -> None:
    """Reject anything that would wobble outside the entry contract."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry length must sit between 1 and 180 characters")
    if not text.strip():
        raise ValueError("entry cannot be only whitespace")
    if len(text.split()) > 25:
        raise ValueError("entry must stay within twenty-five words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("one sentence only, please, with its full stop at the very end")
    if any(mark in text for mark in ("!", "?")):
        raise ValueError("keep the review to one calm declarative sentence")
    if not text.lower().endswith(STAR_ENDINGS):
        raise ValueError("entry must close with a one-to-five star rating")


def main() -> None:
    check_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
