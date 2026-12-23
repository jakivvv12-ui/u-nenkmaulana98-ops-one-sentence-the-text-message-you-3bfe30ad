import os
from pathlib import Path

TEXT = (
    "I typed 'I forgive you' in March, then deleted it when I realized "
    "I was really asking you to forgive me."
)


def main() -> None:
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
