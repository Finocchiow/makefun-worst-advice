"""One Line: The Worst Advice You Ever Actually Followed — entry.

Writes the entry line to /output/entry.txt (program/v1 contract).
"""
import os

LINE = (
    "Dad said, 'Never pay for parking'; "
    "the tow truck charged me $240 to teach me geography."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
