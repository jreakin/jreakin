#!/usr/bin/env python3
"""
Build script for jreakin GitHub profile README.

Tasks:
  1. Convert all SVGs in profile/assets/ to PNG fallbacks via cairosvg.
  2. Sync root README.md → profile/README.md so they never drift.

Usage:
  uv run python build.py          # run both tasks
  uv run python build.py --png    # only regenerate PNGs
  uv run python build.py --sync   # only sync README
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
PROFILE_DIR = REPO_ROOT / "profile"
ASSETS_DIR = PROFILE_DIR / "assets"


def convert_svgs_to_png() -> None:
    """Convert every .svg in profile/assets/ to a .png sibling."""
    try:
        import cairosvg
    except ImportError:
        print("ERROR: cairosvg not installed. Run: uv pip install cairosvg")
        raise SystemExit(1)

    svgs = sorted(ASSETS_DIR.glob("*.svg"))
    if not svgs:
        print("No SVG files found in", ASSETS_DIR)
        return

    for svg_path in svgs:
        png_path = svg_path.with_suffix(".png")
        print(f"  {svg_path.name} → {png_path.name}")
        cairosvg.svg2png(url=str(svg_path), write_to=str(png_path), scale=2)

    print(f"Converted {len(svgs)} SVGs to PNG.")


def sync_readme() -> None:
    """Copy root README.md to profile/README.md."""
    src = REPO_ROOT / "README.md"
    dst = PROFILE_DIR / "README.md"

    if not src.exists():
        print("ERROR: root README.md not found")
        raise SystemExit(1)

    shutil.copy2(src, dst)
    print(f"Synced {src} → {dst}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build profile assets")
    parser.add_argument("--png", action="store_true", help="Only convert SVGs to PNG")
    parser.add_argument("--sync", action="store_true", help="Only sync README")
    args = parser.parse_args()

    run_all = not args.png and not args.sync

    if run_all or args.png:
        print("Converting SVGs to PNG fallbacks...")
        convert_svgs_to_png()
        print()

    if run_all or args.sync:
        print("Syncing README...")
        sync_readme()
        print()

    print("Done.")


if __name__ == "__main__":
    main()
