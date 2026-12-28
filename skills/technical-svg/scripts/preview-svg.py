#!/usr/bin/env python3
"""Render side-by-side light and dark PNGs using a local Chromium browser."""
import argparse
import base64
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


def browser():
    for name in (os.getenv("CHROME_BIN"), "google-chrome", "chromium", "chromium-browser",
                 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                 "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if name and shutil.which(name):
            return shutil.which(name)
    raise ValueError("Set CHROME_BIN to the local Chrome or Chromium executable")


def preview(src, out, widths):
    check = Path(__file__).with_name("validate-svg.py")
    subprocess.run([sys.executable, str(check), str(src)], check=True)
    chrome = browser()
    data = src.read_bytes()
    box = re.split(r"[\s,]+", ET.fromstring(data).get("viewBox").strip())
    aspect = float(box[3]) / float(box[2])
    uri = "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii")
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        for width in dict.fromkeys(widths):
            if not 1 <= width <= 2400 or not 0 < width * aspect <= 5000:
                raise ValueError("Choose a width up to 2400 px and resulting height up to 5000 px")
            height = math.ceil(width * aspect)
            panel = max(width + 32, 240)
            canvas = max(height + 32, 120)
            page = work / "index.html"
            # The SVG runs in image mode. Each embedding context supplies its own scheme.
            page.write_text(f"""<!doctype html>
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'">
<style>
body {{ margin:0; display:flex; overflow:hidden }}
section {{ display:grid; place-items:center; width:{panel}px; height:{canvas}px }}
img {{ display:block; width:{width}px; height:{height}px }}
.light {{ background:white; color-scheme:only light }}
.dark {{ background:#0d1117; color-scheme:dark }}
</style>
<section class="light"><img src="{uri}"></section>
<section class="dark"><img src="{uri}"></section>""", encoding="utf-8")
            name = f"{src.stem}-{width}.png"
            png = work / name
            result = subprocess.run([
                chrome, "--headless", "--no-first-run", "--no-default-browser-check",
                "--disable-background-networking", "--disable-extensions", "--disable-sync",
                "--disable-component-update", "--force-device-scale-factor=1", "--hide-scrollbars",
                f"--user-data-dir={work / 'profile'}", f"--window-size={panel * 2},{canvas}",
                f"--screenshot={png}", page.as_uri()
            ], capture_output=True, timeout=45)
            if result.returncode or not png.is_file():
                raise ValueError("Browser render failed. " + result.stderr.decode(errors="replace")[-500:])
            with (out / name).open("xb") as target:
                target.write(png.read_bytes())
            print(out / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    parser.add_argument("--out", required=True, type=Path, help="Use a fresh preview directory")
    parser.add_argument("--widths", nargs="+", type=int, default=[720, 360])
    args = parser.parse_args()
    try:
        preview(args.svg, args.out, args.widths)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        sys.exit(f"Preview failed: {exc}")
