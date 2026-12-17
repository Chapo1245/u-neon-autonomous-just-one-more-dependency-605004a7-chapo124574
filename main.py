"""Just One More Dependency: one line, written to /output/entry.txt."""

import os

LINE = (
    "I need one more package: the last 847 brought a left-pad clone, "
    "two abandoned parsers, and a man named Greg who now approves "
    "my pull requests."
)


def main() -> None:
    # Gate: a single line of 1-200 characters, not only white space.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
