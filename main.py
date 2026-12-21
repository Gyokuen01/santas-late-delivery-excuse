"""Santa's late delivery excuse: one line, written to the output directory."""

import os

LINE = (
    "Sorry I'm late \u2014 your cat sat in my sleigh, "
    "and by North Pole law that made it her sleigh."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
