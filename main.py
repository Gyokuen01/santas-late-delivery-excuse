"""Santa's late delivery excuse: one line, written to the output directory.

The gate accepts UTF-8 text of 1 to 140 characters, so the line is checked
against that bound before anything is written.
"""

import os

LINE = (
    "Sorry I'm late \u2014 your cat sat in my sleigh, "
    "and by North Pole law that made it her sleigh."
)


def checked_line() -> str:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("excuse line falls outside the 1-140 character gate")
    return LINE


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(checked_line())


if __name__ == "__main__":
    main()
