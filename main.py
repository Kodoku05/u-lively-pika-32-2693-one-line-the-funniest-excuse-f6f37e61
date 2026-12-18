import os
from pathlib import Path

LINE = (
    "Late for work? ExcuseCraft creates a believable one-line alibi in seconds: "
    "pick traffic, pets or tech, tune the tone, copy it, and walk in smiling."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
