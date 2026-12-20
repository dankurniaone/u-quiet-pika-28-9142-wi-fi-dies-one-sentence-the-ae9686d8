import os
from pathlib import Path

LINE = (
    "When the Wi-Fi died at 9:04, my little sister launched a paper-plane "
    "postal service, charged two cookies per message, and had unionized "
    "the whole house against me by lunch."
)


def write_entry(target):
    path = Path(target)
    path.mkdir(parents=True, exist_ok=True)
    (path / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for target in targets:
        try:
            write_entry(target)
        except OSError:
            pass


if __name__ == "__main__":
    main()
