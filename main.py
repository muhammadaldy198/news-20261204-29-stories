#!/usr/bin/env python3
"""Write the 4 December 2026 news image to the output directory."""
import os
import shutil
from pathlib import Path


def main():
    # The image is drawn by build.py and shipped beside this program.
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
