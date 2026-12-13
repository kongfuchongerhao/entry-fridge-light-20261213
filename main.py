"""One-line entry: the fridge light saw everything."""

import os

ENTRY_TEXT = (
    "3 a.m.: you ate your roommate's last birthday cheesecake "
    "'to check it hadn't gone off,' blamed the dog — I saw all, "
    "and the dog was asleep on your conscience."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    return target


if __name__ == "__main__":
    write_entry(OUTPUT_DIR)
    print(ENTRY_TEXT)
