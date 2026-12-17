"""Emit the houseplant complaint one-liner for the judge."""
import os
from pathlib import Path

WINNING_LINE = (
    "It's been a week without water. I told the cactus you loved me, "
    "and now we both feel stupid."
)

def main() -> None:
    assert "\n" not in WINNING_LINE
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(WINNING_LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
