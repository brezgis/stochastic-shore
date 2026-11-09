#!/usr/bin/env python3
"""Build the web-sized sprite derivatives from the PNG masters in assets/.

    python3 tools/build_sprites.py          # from the repo root

The PNGs in assets/ are the source art and stay untouched. The page loads:

  assets/sm/<key>.webp  canvas sprites (life.js ITEMS + CREATURES), resized to
                        SM_SCALE x their on-shore width `w`. The beach is drawn
                        at most ~4 CSS px per internal px and the canvas caps
                        devicePixelRatio at 2, so 8x covers every real screen.
  assets/hd/<name>.webp click-to-zoom overlays (held shells, catches, gull
                        heads), at full master resolution.

Re-run it after adding or changing a sprite, then commit the .webp files too.
"""
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SM_SCALE = 8
QUALITY = 90          # lossy RGB; alpha is kept lossless
HD_MAX = 1200         # overlay cap (masters are <= 800px today)


def save_webp(src: Path, dst: Path, width: int | None) -> None:
    im = Image.open(src)
    im = im.convert("RGBA") if "A" in im.getbands() or im.mode == "P" else im.convert("RGB")
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    dst.parent.mkdir(exist_ok=True)
    im.save(dst, "WEBP", quality=QUALITY, alpha_quality=100, method=6)


def main() -> None:
    life = (ROOT / "life.js").read_text()
    main_js = (ROOT / "main.js").read_text()

    canvas = re.findall(r"key: '([^']+)', file: '([^']+)', w: (\d+)", life)
    shells = set(re.findall(r"key: '([^']+)', file: '[^']+', w: \d+, weight: [\d.]+, shell: true", life))
    catches = re.findall(r'\{ key: "([^"]+)", weight: [\d.]+, name:', main_js)
    gulls = re.findall(r'file: "(seagull_response[^"]+)\.png"', main_js)

    before = after = 0
    for key, file, w in canvas:
        src = ASSETS / file
        dst = ASSETS / "sm" / f"{key}.webp"
        save_webp(src, dst, int(w) * SM_SCALE)
        before += src.stat().st_size; after += dst.stat().st_size
    print(f"sm: {len(canvas)} sprites  {before/1e6:.1f} MB -> {after/1e6:.2f} MB")

    before = after = 0
    hd = sorted(shells) + catches + gulls
    for name in hd:
        src = ASSETS / f"{name}.png"
        dst = ASSETS / "hd" / f"{name}.webp"
        save_webp(src, dst, HD_MAX)
        before += src.stat().st_size; after += dst.stat().st_size
    print(f"hd: {len(hd)} overlays  {before/1e6:.1f} MB -> {after/1e6:.2f} MB")


if __name__ == "__main__":
    main()
