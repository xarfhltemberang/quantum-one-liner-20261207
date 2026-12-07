import os
from pathlib import Path

# One quantum one-liner, kept to a single line.
LINE = "I'm not indecisive; I'm in superposition, and measurement is just peer pressure from reality."


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
