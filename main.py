"""Houseplant's one-line complaint."""
from pathlib import Path

LINE = "It's been a week without water. I told the cactus you loved me, and now we both feel stupid."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
