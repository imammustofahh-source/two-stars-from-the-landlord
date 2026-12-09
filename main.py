"""Two Stars, From the Landlord: write the entry line to entry.txt."""
import os
from pathlib import Path

ENTRY = 'Two stars: he works all day to afford a bigger home, then sits in one chair staring at a glowing rectangle while I, the landlord, get the sunny spot.'

# One line, inside the bounty gate; the joke/call/recipe is the whole entry.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
