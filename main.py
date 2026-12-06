"""One line: a cat's name and why it's called that.

Writes a single line of plain text to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (default /output).
Pure standard library, no network, deterministic.
"""

import os


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    line = (
        "Miso — named after the night she tipped over a bowl of miso soup, "
        "licked the bowl clean, then fell asleep curled inside it like it "
        "was her throne."
    )
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
