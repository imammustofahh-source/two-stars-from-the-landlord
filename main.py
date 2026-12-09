"""Two Stars, From the Landlord — the cat reviews its human's life.

The human works for the bigger home; the cat keeps the sunny spot.
Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os
from pathlib import Path

ENTRY = "Two stars: he works all day to afford a bigger home, then sits in one chair staring at a glowing rectangle while I, the landlord, get the sunny spot."


def main() -> None:
    # 199-char gate: the review is long because the cat had a lot to say.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
