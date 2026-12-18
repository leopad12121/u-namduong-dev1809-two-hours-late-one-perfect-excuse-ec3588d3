"""Two Hours Late, One Perfect Excuse — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'Sorry - my alarm filed for divorce at 6, my phone joined it, and I woke up two hours into the consequences. Online now.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
