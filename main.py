import os
from pathlib import Path

LINE = (
    "When the Wi-Fi dies, I promote the fern to IT manager, give it a tiny "
    "headset, and accept that by lunch it will fire me for questioning its "
    "silent leadership."
)


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("./output/entry.txt"))
    return paths


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")

    written = []
    for path in output_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(line + "\n", encoding="utf-8")
            written.append(str(path))
        except OSError:
            continue

    if not written:
        raise OSError("could not write entry.txt to any output path")

    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
