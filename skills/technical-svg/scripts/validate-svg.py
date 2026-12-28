#!/usr/bin/env python3
"""Lint standalone static SVG documents. This checks structure, not safety or geometry."""
import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from svg_geometry import view_box

SVG = "{http://www.w3.org/2000/svg}"
CSS_ATTRIBUTES = {
    "style", "fill", "stroke", "clip-path", "mask", "filter", "cursor", "marker",
    "marker-start", "marker-mid", "marker-end", "color-profile", "shape-inside",
}
# Skip comments and ordinary strings, but keep quoted URL arguments intact.
CSS_TOKEN = re.compile(
    r"""/\*.*?\*/|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'"""
    r"""|\burl\(\s*(?:"([^"]*)"|'([^']*)'|([^\s'")]+))\s*\)"""
    r"""|(@import\b)|(@(?:-webkit-)?keyframes\b|(?<![\w-])(?:-webkit-)?animation(?:-name)?\s*:)""",
    re.I | re.S,
)


def check_css(value, tag, refs, errors):
    for token in CSS_TOKEN.finditer(value):
        double, single, bare, imported, animation = token.groups()
        if imported:
            errors.append("CSS import")
        elif animation:
            errors.append("CSS animation outside the portable static subset")
        elif token.lastindex:
            target = double or single or bare or ""
            if target.startswith("#"):
                refs.add(target[1:])
            else:
                errors.append(f"nonlocal url() on <{tag}>")


def inspect(path):
    raw = path.read_text(encoding="utf-8-sig")
    if re.search(r"<!DOCTYPE|<!ENTITY|<\?xml-stylesheet", raw, re.I):
        raise ValueError("Use self-contained XML without DTDs, entities or stylesheet links")
    root = ET.fromstring(raw)
    if root.tag != SVG + "svg":
        raise ValueError("Expected <svg xmlns=\"http://www.w3.org/2000/svg\">")
    view_box(root)

    ids, refs, errors, notes = set(), set(), [], []
    for node in root.iter():
        tag = node.tag.split("}")[-1]
        if tag in {"script", "foreignObject", "image", "iframe", "animate", "set",
                   "animateTransform", "animateMotion", "audio", "video", "styleSheet"}:
            errors.append(f"<{tag}> outside the portable static subset")
        if "id" in node.attrib:
            ident = node.get("id")
            if not ident or ident in ids or re.search(r"\s", ident):
                errors.append(f"empty, invalid or repeated ID {ident!r}")
            ids.add(ident)
        if tag == "style":
            check_css("".join(node.itertext()), tag, refs, errors)
        for attr, value in node.attrib.items():
            attr = attr.split("}")[-1]
            if attr.lower().startswith("on"):
                errors.append(f"event attribute {attr}")
            if attr in {"aria-labelledby", "aria-describedby"}:
                refs.update(value.split())
            if attr in {"href", "src"}:
                if value.startswith("#"):
                    refs.add(value[1:])
                else:
                    errors.append(f"nonlocal {attr} on <{tag}>")
            if attr in CSS_ATTRIBUTES:
                check_css(value, tag, refs, errors)
    errors.extend(f"missing reference #{key}" for key in sorted(refs - ids))
    if root.get("aria-hidden") != "true":
        if not (root.findtext(SVG + "title", "").strip() or
                root.get("aria-label", "").strip() or root.get("aria-labelledby", "").strip()):
            notes.append("check the accessible name or host alt text")
        if not root.findtext(SVG + "desc", "").strip():
            notes.append("consider a description for complex artwork")
    if "currentcolor" in raw.lower():
        notes.append("currentColor depends on context, verify the intended host color")
    if "prefers-color-scheme" not in raw:
        notes.append("no theme query, check both backgrounds")
    return errors, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    failed = False
    for path in parser.parse_args().files:
        try:
            errors, notes = inspect(path)
        except (OSError, ET.ParseError, ValueError) as exc:
            errors, notes = [str(exc)], []
        for note in notes:
            print(f"NOTE {path} — {note}")
        for error in dict.fromkeys(errors):
            print(f"FAIL {path} — {error}", file=sys.stderr)
        if not errors:
            print(f"PASS {path}")
        failed |= bool(errors)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
