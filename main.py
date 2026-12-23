import os
from pathlib import Path

LINE = "Sorry, I was ready twenty minutes ago, but then I sat down 'for one second' and woke up legally classified as furniture."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
