import os
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies at 6:31, I promote my 7-year-old to Internet "
    "Manager with a flashlight, and by 6:35 she's charging her older "
    "brother two cookies per 'still broken' update on the blinking box "
    "she refuses to touch."
)


def write_entry(directory):
    try:
        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        (path / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        write_entry(output_dir)
    write_entry("/output")
    write_entry("./output")


if __name__ == "__main__":
    main()
