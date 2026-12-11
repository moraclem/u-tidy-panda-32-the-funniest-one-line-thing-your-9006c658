"""Write the laptop's dying one-liner to /output/entry.txt."""

import os

LINE = "My screen's flickering in Morse: 1% left — plug me in, coward."


def main() -> None:
    # The gate wants 1-120 UTF-8 characters; guard the line before writing.
    assert 1 <= len(LINE) <= 120 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
