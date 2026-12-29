"""Build a reproducible, skills-only Technical SVG plugin ZIP."""
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "technical-svg"


def package(out):
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    # Ship only the documented library. A scratch SVG or script must not leak into a ZIP.
    files = [ROOT / "plugin.json", ROOT / "LICENSE", ROOT / "assets/technical-svg.svg",
             SKILL / "LICENSE", SKILL / "SKILL.md", SKILL / "DESIGN.md",
             SKILL / "agents/openai.yaml"]
    files.extend(SKILL / "scripts" / name for name in
                 ("preview-svg.py", "validate-svg.py", "svg_geometry.py"))
    files.extend(SKILL / "references" / name for name in
                 ("compact.md", "diagrams.md", "icons.md", "saving.md"))
    gallery = (ROOT / "GALLERY.md").read_text(encoding="utf-8")
    examples = SKILL / "references/examples"
    names = re.findall(r"\]\(skills/technical-svg/references/examples/([\w.-]+\.svg)\)", gallery)
    for page in re.findall(r"\]\((docs/gallery/[\w-]+\.md)\)", gallery):
        chapter = (ROOT / page).read_text(encoding="utf-8")
        names.extend(re.findall(
            r"\]\(\.\./\.\./skills/technical-svg/references/examples/([\w.-]+\.svg)\)", chapter))
    if not names or sorted(names) != sorted(p.name for p in examples.glob("*.svg")):
        raise ValueError("Check GALLERY.md against references/examples before packaging")
    files.extend(examples / name for name in names)

    out.mkdir(parents=True, exist_ok=True)
    target = out / f"{manifest['name']}-{manifest['version']}.zip"
    with ZipFile(target, "w") as archive:
        for path in sorted(files):
            if path.is_symlink() or path.resolve() != path:
                raise ValueError(f"Unexpected link: {path}")
            info = ZipInfo(path.relative_to(ROOT).as_posix())
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)
    return target


if __name__ == "__main__":
    print(package(ROOT / "dist"))
