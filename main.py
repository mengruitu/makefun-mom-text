import os
from pathlib import Path


ENTRY = "Honey, how do I take Aunt Linda off this group text just long enough to discuss her eyebrows?"


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
