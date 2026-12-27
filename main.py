"""Entry for Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Writes the one-line entry to $OUTPUT_DIR/entry.txt (default /output).
Stdlib only; the line is checked against the competition limit first.
"""
import os
from pathlib import Path

LIMIT: int = 200
LINE = "I survived a hundred polite drizzles, but nobody told me the storm would hit like it had read my warranty and taken it personally."

def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
