"""Write a three-word production outage alert to entry.txt."""

import os
from pathlib import Path

LINE = "Database Said No (it has seen the query and chosen peace)"


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert len(LINE.split(" (")[0].split()) == 3
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
