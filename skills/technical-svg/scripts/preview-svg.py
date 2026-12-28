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

from svg_geometry import aspect_ratio


def browser():
    # Chrome registers with macOS even in headless mode. Under Codex Seatbelt
    # it can abort at registration, before processing any screenshot flags.
    if sys.platform == "darwin" and os.getenv("CODEX_SANDBOX") == "seatbelt":
        raise ValueError(
            "Chrome was not started. Request permission to run the preview "
            "outside the Codex macOS sandbox, then retry."
        )
    for name in (os.getenv("CHROME_BIN"), "google-chrome", "chromium", "chromium-browser",
                 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                 "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if name and shutil.which(name):
            return shutil.which(name)
    raise ValueError("Set CHROME_BIN to the local Chrome or Chromium executable")


def plan_outputs(src, out, widths, aspect, fixed_height):
    jobs = []
    for width in dict.fromkeys(widths):
        if not 1 <= width <= 2400:
            raise ValueError("Choose a width from 1 to 2400 px")
        height = width * aspect if fixed_height is None else fixed_height
        if not 0 < height <= 5000:
            raise ValueError("Choose a resulting height from 1 to 5000 px")
        target = out / f"{src.stem}-{width}.png"
        if target.exists() or target.is_symlink():
            raise ValueError(f"{target} already exists. Choose a fresh --out directory")
        jobs.append((width, math.ceil(height), target))
    return jobs


def image_uri(data, color=None):
    if color is not None:
        if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
            raise ValueError("Use quoted six-digit hex colors, e.g. '#18293c'")
        # Simulate inherited color on an in-memory copy. Keep SVG in image mode.
        root = ET.fromstring(data)
        root.attrib.setdefault("color", color)
        ET.register_namespace("", "http://www.w3.org/2000/svg")
        data = ET.tostring(root, encoding="utf-8")
    return "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii")


def preview(src, out, widths, fixed_height=None, colors=None):
    check = Path(__file__).with_name("validate-svg.py")
    subprocess.run([sys.executable, str(check), str(src)], check=True)
    data = src.read_bytes()
    root = ET.fromstring(data)
    if root.find(".//{http://www.w3.org/2000/svg}symbol") is not None:
        print("NOTE A symbol needs a visible <use> instance. Check sprites in their host.")
    jobs = plan_outputs(src, out, widths, aspect_ratio(root), fixed_height)
    if colors:
        light, dark = (image_uri(data, color) for color in colors)
    else:
        light = dark = image_uri(data)
    chrome = browser()
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        for width, height, target in jobs:
            css_height = f"{height}px" if fixed_height is not None else "auto"
            panel = max(width + 32, 240)
            canvas = max(height + 32, 120)
            page = work / "index.html"
            # The SVG runs in image mode. Each embedding context supplies its own scheme.
            page.write_text(f"""<!doctype html>
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'">
<style>
body {{ margin:0; display:flex; overflow:hidden }}
section {{ display:grid; place-items:center; width:{panel}px; height:{canvas}px }}
img {{ display:block; width:{width}px; height:{css_height} }}
.light {{ background:white; color-scheme:only light }}
.dark {{ background:#0d1117; color-scheme:dark }}
</style>
<section class="light"><img src="{light}"></section>
<section class="dark"><img src="{dark}"></section>""", encoding="utf-8")
            png = work / target.name
            result = subprocess.run([
                chrome, "--headless", "--no-first-run", "--no-default-browser-check",
                "--disable-background-networking", "--disable-extensions", "--disable-sync",
                "--disable-component-update", "--force-device-scale-factor=1", "--hide-scrollbars",
                f"--user-data-dir={work / 'profile'}", f"--window-size={panel * 2},{canvas}",
                f"--screenshot={png}", page.as_uri()
            ], capture_output=True, timeout=45)
            if result.returncode or not png.is_file():
                raise ValueError("Browser render failed. " + result.stderr.decode(errors="replace")[-500:])
        for _, _, target in jobs:
            with target.open("xb") as output:
                output.write((work / target.name).read_bytes())
            print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    parser.add_argument("--out", required=True, type=Path, help="Use a fresh preview directory")
    parser.add_argument("--widths", nargs="+", type=int, default=[720, 360])
    parser.add_argument("--height", type=int, help="Force the host height in px (default: auto)")
    parser.add_argument("--current-color", nargs=2, metavar=("LIGHT", "DARK"),
                        help="Simulate inherited colors on image copies, e.g. '#18293c' '#edf3fa'")
    args = parser.parse_args()
    try:
        preview(args.svg, args.out, args.widths, args.height, args.current_color)
    except (ValueError, OSError, ET.ParseError, subprocess.SubprocessError) as exc:
        sys.exit(f"Preview failed: {exc}")
