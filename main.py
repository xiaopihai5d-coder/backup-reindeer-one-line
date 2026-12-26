"""Santa's Backup Reindeer: The One-Line Naming Contest — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "Meet Snooze Cruise: he only flies one night a year and still asks "
    "Santa if the sleigh has a snooze button."
)


def write_entry() -> None:
    """Write the judged line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print("🦌💤 " + LINE)


if __name__ == "__main__":
    main()
