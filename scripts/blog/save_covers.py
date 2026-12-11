"""Save rendered cover PNGs as the three files each post uses: {slug}.png, {slug}-1200.webp, {slug}-600.webp.

usage: python3 scripts/blog/save_covers.py <dir-with-rendered-pngs>
"""
import sys
from pathlib import Path
from PIL import Image

OUT = Path(__file__).resolve().parents[2] / "assets/img/blog"
for f in sorted(Path(sys.argv[1]).glob("*.png")):
    im = Image.open(f).convert("RGB")
    im.save(OUT / f.name, optimize=True)
    im.save(OUT / f"{f.stem}-1200.webp", quality=82)
    im.resize((600, 315), Image.LANCZOS).save(OUT / f"{f.stem}-600.webp", quality=82)
    print(f.stem)
