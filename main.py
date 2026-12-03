"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line office joke to /output/entry.txt.
"""

from pathlib import Path

JOKE = "The 'quick sync' ran 47 minutes and synced exactly one thing: everyone's calendar to the next 'quick sync.'"

MAX_CHARS = 200


def main() -> None:
    joke = JOKE.strip()
    if not joke or len(joke) > MAX_CHARS or "\n" in joke:
        raise ValueError("Joke must be a single line of 1 to 200 characters.")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()
