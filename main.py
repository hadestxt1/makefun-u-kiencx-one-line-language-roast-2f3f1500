# One-Line Language Roast — make.fun entry.
#
# The whole job of this program is to place one roast line into
# /output/entry.txt for the sealed gate and the judge. The line is a
# fixed constant: no clock, no randomness, no network, no model call,
# so every run produces byte-identical output.

from pathlib import Path

OUTPUT_DIRECTORY = Path("/output")
OUTPUT_FILE = OUTPUT_DIRECTORY / "entry.txt"

# The roast itself. JavaScript's Array.prototype.sort converts elements
# to strings when no comparator is given, so [10, 9, 80] really does
# come back as [10, 80, 9]. The punch is saved for the last two words.
ROAST_LINE = (
    "JavaScript's default sort makes [10, 9, 80] into [10, 80, 9] "
    "— numbers, alphabetically."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not 1 <= len(text) <= 160:
        raise ValueError("roast must be between 1 and 160 characters")
    if not text.strip():
        raise ValueError("roast must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("roast must be a single line")


def main() -> None:
    check_gate(ROAST_LINE)
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ROAST_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
