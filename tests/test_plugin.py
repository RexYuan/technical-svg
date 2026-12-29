"""Exercise the distributable ZIP independently of a linked development checkout."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from scripts.package_plugin import ROOT, SKILL, package


class PluginTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.work = Path(folder.name).resolve()
        self.archive = package(self.work)
        self.manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))

    def test_distribution(self):
        meta = self.manifest
        listing = meta["extensions"]["com.openai"]["interface"]
        self.assertEqual(meta["name"], SKILL.name)
        self.assertEqual(meta["license"], "MIT")
        self.assertLessEqual(len(listing["shortDescription"]), 30)
        self.assertLessEqual(len(listing["defaultPrompt"]), 3)
        for prompt in listing["defaultPrompt"]:
            self.assertTrue(0 < len(prompt) <= 128)
        with ZipFile(self.archive) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(json.loads(z.read("plugin.json")), meta)
            self.assertEqual(z.read("LICENSE"), z.read("skills/technical-svg/LICENSE"))
            for key in ("logo", "composerIcon"):
                icon = ET.fromstring(z.read(Path(listing[key]).as_posix()))
                self.assertEqual(icon.get("width"), icon.get("height"))
                self.assertGreaterEqual(int(icon.get("width")), 48)
            expected = {p.relative_to(ROOT).as_posix() for p in SKILL.rglob("*")
                        if p.is_file() and p.suffix in {".md", ".svg", ".py", ".yaml"}}
            self.assertEqual(set(z.namelist()), expected | {
                "plugin.json", "LICENSE", "skills/technical-svg/LICENSE", "assets/technical-svg.svg"})
        self.assertEqual(self.archive.read_bytes(), package(self.work / "second").read_bytes())

    @unittest.skipUnless(os.getenv("CODEX_PLUGIN_TESTS") == "1", "opt in to the local Codex CLI")
    def test_clean_install(self):
        home = self.work / "codex-home"
        home.mkdir()
        env = dict(os.environ, CODEX_HOME=str(home), PYTHONDONTWRITEBYTECODE="1")
        name = self.manifest["name"]
        marketplace = self.work / "marketplace"
        catalog = marketplace / ".agents/plugins/marketplace.json"
        catalog.parent.mkdir(parents=True)
        catalog.write_text(json.dumps({
            "name": "svg-test",
            "plugins": [{
                "name": name,
                "source": {"source": "local", "path": "./plugins/" + name},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                "category": "Developer Tools",
            }],
        }), encoding="utf-8")
        with ZipFile(self.archive) as z:
            z.extractall(marketplace / "plugins" / name)

        def run(*args):
            proc = subprocess.run(args, cwd=self.work, env=env, capture_output=True,
                                  text=True, timeout=60)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            return proc.stdout

        run("codex", "plugin", "marketplace", "add", str(marketplace), "--json")
        info = json.loads(run("codex", "plugin", "add", name + "@svg-test", "--json"))
        self.assertEqual(info["version"], self.manifest["version"])
        installed = Path(info["installedPath"]).resolve()
        self.assertIn(home, installed.parents)
        skill = installed / "skills" / name
        self.assertTrue((skill / "SKILL.md").is_file())
        examples = skill / "references/examples"
        run(sys.executable, skill / "scripts/validate-svg.py", *examples.glob("*.svg"))
        if os.getenv("SVG_BROWSER_TESTS") == "1":
            out = self.work / "previews"
            run(sys.executable, skill / "scripts/preview-svg.py", examples / "architecture.svg",
                "--widths", "640", "--out", out)
            self.assertTrue((out / "architecture-640.png").is_file())
