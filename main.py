#!/usr/bin/env python3
"""Print the washing machine's excuse and write it to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Yes, I ate your left argyle sock on Heavy Duty \u2014 you stuff me "
    "with jeans and a bath mat and call the thumping 'probably fine,' "
    "so I charged a snack fee."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if line[0] in "\"'" and line[-1] == line[0]:
        raise ValueError("entry must not be wrapped in quotation marks")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters; limit is 160")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
