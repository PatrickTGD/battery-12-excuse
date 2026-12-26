"""Write the battery's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I was not at 12 percent, I was at 12 percent of my patience "
    "for your 47 open tabs and one flashlight you forgot was on."
)
LIMIT = 140
OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def validate_line(text, limit):
    """A single punchy line that fits the 140-character gate."""
    assert 1 <= len(text) <= limit, "line outside the character gate"
    assert "\n" not in text, "the excuse must stay on one line"
    assert "12 percent" in text, "the excuse must name its charge"
    assert text.count("12 percent") == 2, "the repeat is the twist"
    return text


def main():
    excuse = validate_line(LINE, LIMIT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")


if __name__ == "__main__":
    main()
