"""Explain a programmer's job to Grandma in one warm kitchen line."""

from pathlib import Path

LINE = (
    "Grandma, I'm a programmer: I write recipes for a robot cook "
    "and taste everything, because it still tries salting your tea."
)


def check(line: str) -> str:
    """Keep the joke inside the gate: one sentence, brief, and readable."""
    words = line.split()
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    if not 1 <= len(words) <= 25:
        raise ValueError("line must be at most 25 words")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be a single sentence")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    text = check(LINE)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
