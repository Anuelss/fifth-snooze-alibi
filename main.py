"""Write one alarm-clock text to the output directory."""

import os
from pathlib import Path


LINE = (
    "Snooze five. Last night: a morning run. "
    "This morning: the blanket bribed me with warmth, and the cold floor lost."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
