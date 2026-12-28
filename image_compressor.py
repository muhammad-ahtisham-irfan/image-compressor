#!/usr/bin/env python3
"""
Image Compressor — free tool by Muhammad Ahtisham Irfan.

Compresses and resizes images for the web: smaller files, faster
websites and WhatsApp/social uploads. Single file or whole folder.

Usage:
    python3 image_compressor.py photo.jpg
    python3 image_compressor.py photo.jpg --quality 70 --max-width 1200
    python3 image_compressor.py ./photos --batch --out-dir ./optimized

Requires Pillow:  pip install Pillow
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install it with:  pip install Pillow",
          file=sys.stderr)
    raise SystemExit(1)

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp"}


def human(size: int) -> str:
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size / 1024 / 1024:.2f} MB"


def compress(src: Path, dest: Path, quality: int, max_width: int) -> tuple[int, int]:
    """Compress one image; return (before_bytes, after_bytes)."""
    before = src.stat().st_size
    with Image.open(src) as img:
        img = img.convert("RGB") if dest.suffix.lower() in (".jpg", ".jpeg") \
            else img.copy()
        if max_width and img.width > max_width:
            height = round(img.height * max_width / img.width)
            img = img.resize((max_width, height), Image.LANCZOS)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.suffix.lower() in (".jpg", ".jpeg"):
            img.save(dest, "JPEG", quality=quality, optimize=True, progressive=True)
        elif dest.suffix.lower() == ".webp":
            img.save(dest, "WEBP", quality=quality, method=6)
        else:
            img.save(dest, "PNG", optimize=True)
    return before, dest.stat().st_size


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Compress/resize images for the web (single file or folder).")
    parser.add_argument("input", help="Image file, or folder with --batch")
    parser.add_argument("--quality", type=int, default=80,
                        help="JPEG/WebP quality 1-100 (default: 80)")
    parser.add_argument("--max-width", type=int, default=1600,
                        help="Resize wider images down to this width (default: 1600, 0 = keep)")
    parser.add_argument("--batch", action="store_true",
                        help="Treat input as a folder and compress every image in it")
    parser.add_argument("--out-dir", default="optimized",
                        help="Output folder for --batch (default: optimized)")
    parser.add_argument("-o", "--output",
                        help="Output path for a single image (default: <name>_compressed<ext>)")
    args = parser.parse_args(argv)

    if not 1 <= args.quality <= 100:
        print("Error: --quality must be between 1 and 100.", file=sys.stderr)
        return 1

    src = Path(args.input)
    jobs = []
    if args.batch:
        if not src.is_dir():
            print(f"Error: folder not found: {src}", file=sys.stderr)
            return 1
        out_dir = Path(args.out_dir)
        jobs = [(p, out_dir / p.name) for p in sorted(src.iterdir())
                if p.suffix.lower() in SUPPORTED]
        if not jobs:
            print(f"No supported images ({', '.join(sorted(SUPPORTED))}) in {src}")
            return 1
    else:
        if not src.is_file():
            print(f"Error: file not found: {src}", file=sys.stderr)
            return 1
        if src.suffix.lower() not in SUPPORTED:
            print(f"Error: unsupported type {src.suffix}. Supported: "
                  f"{', '.join(sorted(SUPPORTED))}", file=sys.stderr)
            return 1
        dest = Path(args.output) if args.output else \
            src.with_name(src.stem + "_compressed" + src.suffix.lower())
        jobs = [(src, dest)]

    total_before = total_after = 0
    for s, d in jobs:
        before, after = compress(s, d, args.quality, args.max_width)
        total_before += before
        total_after += after
        saved = 100 - (after * 100 / before) if before else 0
        print(f"{s.name}: {human(before)} -> {human(after)}  ({saved:.0f}% smaller)  [{d}]")

    if len(jobs) > 1:
        saved = 100 - (total_after * 100 / total_before) if total_before else 0
        print(f"Total: {human(total_before)} -> {human(total_after)}  ({saved:.0f}% smaller)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
