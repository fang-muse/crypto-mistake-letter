"""Entry for: Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter (at most 700 characters) to /output/entry.txt.
"""

from pathlib import Path

MAX_CHARS = 700
OUTPUT_PATH = Path("/output/entry.txt")

PARAGRAPHS = [
    "Hey,",
    (
        "You bought the top, sold the bottom, and now you're glaring at the "
        "chart like it owes you an apology. It doesn't. I know that hollow "
        "feeling — I earned mine in one red candle too."
    ),
    (
        "The one lesson I kept: the market doesn't care how sure you felt. "
        "Feelings aren't a strategy; size is. Next time, bet small enough "
        "that being wrong is boring instead of devastating. That's the "
        "whole trick."
    ),
    (
        "You didn't lose because you're bad at this. Everyone pays tuition "
        "once; you paid yours early, while amounts are small. Cheapest "
        "version of this education there is."
    ),
    (
        "Close the app. Drink some water. You're still in the game, and "
        "you know something yesterday's you didn't."
    ),
    "Proud of you for telling me.",
]


def compose_letter() -> str:
    return "\n\n".join(PARAGRAPHS)


def check_letter(text: str) -> None:
    if not text.strip():
        raise ValueError("letter must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"letter is {len(text)} chars, cap is {MAX_CHARS}")


def main() -> None:
    letter = compose_letter()
    check_letter(letter)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(letter + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
