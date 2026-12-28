"""CLI checks and an opt-in image-mode test using the local Chromium browser."""
import os
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

PREVIEW = Path(__file__).resolve().parents[1] / "skills/technical-svg/scripts/preview-svg.py"


class PreviewTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name) / "png"
        self.source = Path(folder.name) / "test image.svg"
        self.write()

    def write(self, box="0 0 160 40", style=""):
        self.source.write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}"
                width="160" height="160" preserveAspectRatio="none">
            <style>{style}</style><rect width="160" height="40" fill="currentColor"/>
        </svg>''')

    def run_preview(self, *args):
        return subprocess.run([sys.executable, str(PREVIEW), str(self.source),
                               "--out", str(self.out), "--widths", *args],
                              capture_output=True, text=True)

    def test_malformed_viewbox_fails_before_render(self):
        self.write(",0 0 160 40")
        result = self.run_preview("160")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("viewBox", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_preflight(self):
        for args, reason in [(("160", "0"), "width"), (("2401",), "width"),
                             (("160", "--height", "5001"), "height"),
                             (("160", "--current-color", "bad", "#ffffff"), "hex")]:
            with self.subTest(args=args):
                result = self.run_preview(*args)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(reason, result.stderr)
                self.assertFalse(self.out.exists())

    def test_existing_output_preserved(self):
        self.out.mkdir()
        existing = self.out / "test image-160.png"
        existing.write_bytes(b"original")
        result = self.run_preview("80", "160")
        self.assertIn("already exists", result.stderr)
        self.assertEqual(existing.read_bytes(), b"original")
        self.assertEqual(list(self.out.iterdir()), [existing])

    @unittest.skipUnless(sys.platform == "darwin", "macOS launch guard")
    def test_seatbelt_stops_before_browser_launch(self):
        stub = self.out.parent / "stub-browser"
        stub.write_text('#!/bin/sh\ntouch "$0.started"\n')
        stub.chmod(0o700)
        with patch.dict(os.environ, CODEX_SANDBOX="seatbelt", CHROME_BIN=str(stub)):
            result = self.run_preview("160", "80")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Chrome was not started", result.stderr)
        self.assertFalse(stub.with_suffix(".started").exists())
        self.assertFalse(self.out.exists())

    @unittest.skipUnless(os.getenv("SVG_BROWSER_TESTS") == "1", "set SVG_BROWSER_TESTS=1 for Chrome")
    def test_browser_themes_and_sizing(self):
        def render(folder, *args):
            self.out = self.out.parent / folder
            original = self.source.read_bytes()
            result = self.run_preview("160", "160", *args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(self.source.read_bytes(), original)
            png = (self.out / "test image-160.png").read_bytes()
            self.assertTrue(png.startswith(b"\x89PNG\r\n\x1a\n"))
            return png

        # Compare solid fills within the same browser, avoiding platform-dependent fonts.
        simulated = render("simulated", "--current-color", "#ff0000", "#0000ff")
        self.assertEqual(struct.unpack(">II", simulated[16:24]), (480, 192))
        self.write(style="rect{fill:red}@media(prefers-color-scheme:dark){rect{fill:blue}}")
        self.assertEqual(render("adaptive"), simulated)
        self.write(style="rect{fill:red}")
        self.assertNotEqual(render("static"), simulated)
        forced = render("forced", "--height", "40")
        self.assertEqual(struct.unpack(">II", forced[16:24]), (480, 120))
