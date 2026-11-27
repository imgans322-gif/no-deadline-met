# Entry for One Line, No Deadline Met: write one deadline excuse to entry.txt.
import os
from pathlib import Path

LINE = "I finished on time in three time zones, just not the one with the meeting."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
