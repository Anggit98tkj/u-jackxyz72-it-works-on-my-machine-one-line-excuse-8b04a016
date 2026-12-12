import os
from pathlib import Path

ENTRY = (
    "It works on my machine because my laptop alone has PLEASE_WORK=1 in an "
    "uncommitted .env, a fact our CEO learned at 9:04 when checkout died "
    "live during the investor demo."
)


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_BOT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
