"""Your fridge writes your dating profile, one line (200 characters max)."""

import os
from pathlib import Path

LINE = (
    "Emotionally available-ish: three condiments, one heroic egg, and a "
    "yogurt from March we're both pretending not to see — swipe right, he cooks."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
