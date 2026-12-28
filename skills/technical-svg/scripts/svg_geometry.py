"""Sizing for the standalone SVG checker and image previews."""
import math
import re

NUMBER = r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?"
SEPARATOR = r"(?:[ \t\r\n]*,[ \t\r\n]*|[ \t\r\n]+)"
VIEW_BOX = re.compile(f"({NUMBER})" + f"{SEPARATOR}({NUMBER})" * 3)
UNITS = {"": 1, "px": 1, "in": 96, "cm": 96 / 2.54, "mm": 96 / 25.4,
         "pt": 96 / 72, "pc": 16, "q": 96 / 101.6}


def view_box(root):
    match = VIEW_BOX.fullmatch(root.get("viewBox", "").strip(" \t\r\n"))
    if not match:
        raise ValueError("Expected four SVG numbers in viewBox")
    box = tuple(map(float, match.groups()))
    if not all(map(math.isfinite, box)) or min(box[2:]) <= 0:
        raise ValueError("Expected a finite viewBox with positive dimensions")
    return box


def absolute_length(value):
    match = re.fullmatch(f"({NUMBER})([a-zA-Z]*)", value.strip())
    if not match or match[2].lower() not in UNITS:
        return None
    length = float(match[1]) * UNITS[match[2].lower()]
    if not math.isfinite(length) or length <= 0:
        raise ValueError("Preview requires positive, finite image dimensions")
    return length


def aspect_ratio(root):
    _, _, box_width, box_height = view_box(root)
    width = absolute_length(root.get("width", ""))
    height = absolute_length(root.get("height", ""))
    if width and height:
        return height / width
    return box_height / box_width
