import os
from pathlib import Path

LINE = "3 a.m.: you ate your roommate's last birthday cheesecake 'to check it hadn't gone off,' blamed the dog — I saw all, and the dog was asleep on your conscience."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
