#!/usr/bin/env python3
"""Lint standalone static SVG documents. This checks structure, not safety or geometry."""
import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG = "{http://www.w3.org/2000/svg}"
URL = re.compile(r"""url\(\s*['"]?([^'")\s]+)['"]?\s*\)""", re.I)


def inspect(path):
    raw = path.read_text(encoding="utf-8-sig")
    if re.search(r"<!DOCTYPE|<!ENTITY|<\?xml-stylesheet", raw, re.I):
        raise ValueError("Use self-contained XML without DTDs, entities or stylesheet links")
    root = ET.fromstring(raw)
    if root.tag != SVG + "svg":
        raise ValueError("Expected <svg xmlns=\"http://www.w3.org/2000/svg\">")
    box = [float(n) for n in re.split(r"[\s,]+", root.get("viewBox", "").strip()) if n]
    if len(box) != 4 or not all(map(math.isfinite, box)) or min(box[2:]) <= 0:
        raise ValueError("Expected a finite viewBox with positive dimensions")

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
        values = []
        if tag == "style":
            values.append("".join(node.itertext()))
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
            values.append(value)
        for value in values:
            if re.search(r"@import\b", value, re.I):
                errors.append("CSS import")
            for target in URL.findall(value):
                if target.startswith("#"):
                    refs.add(target[1:])
                else:
                    errors.append(f"nonlocal url() on <{tag}>")
    errors.extend(f"missing reference #{key}" for key in sorted(refs - ids))
    if root.get("aria-hidden") != "true":
        if not (root.findtext(SVG + "title", "").strip() or
                root.get("aria-label") or root.get("aria-labelledby")):
            notes.append("check the accessible name or host alt text")
        if not root.findtext(SVG + "desc", "").strip():
            notes.append("consider a description for complex artwork")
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
