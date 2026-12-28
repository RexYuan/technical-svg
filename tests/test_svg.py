"""Offline checks for the static SVG linter and bundled references."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "technical-svg"
CHECK = SKILL / "scripts" / "validate-svg.py"


class SvgTests(unittest.TestCase):
    def check(self, *files):
        return subprocess.run([sys.executable, str(CHECK), *files],
                              capture_output=True, text=True)

    def test_examples(self):
        files = list((SKILL / "references" / "examples").glob("*.svg"))
        self.assertTrue(files)
        result = self.check(*files)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_static_subset(self):
        cases = [
            ('<path id="line"/><g id="line"/>', "repeated ID"),
            ('<path marker-end="url(#missing)"/>', "missing reference"),
            ('<style>.edge{stroke:url("#missing")}</style>', "missing reference"),
            ('<use href="other.svg#node"/>', "nonlocal"),
            ('<g aria-labelledby="label"/>', "missing reference"),
            ('<script/>', "static subset"),
            ('<rect onclick="alert(1)"/>', "event attribute"),
        ]
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bad example.svg"
            for body, error in cases:
                with self.subTest(body=body):
                    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1">{body}</svg>')
                    result = self.check(path)
                    self.assertEqual(result.returncode, 1)
                    self.assertIn(error, result.stderr)

    def test_batch_reports_multiple_failures(self):
        with tempfile.TemporaryDirectory() as temp:
            first, second = Path(temp) / "a.svg", Path(temp) / "b.svg"
            first.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 0 1"/>')
            second.write_text("<svg>")
            result = self.check(first, second)
            self.assertEqual(result.returncode, 1)
            for name in (first, second):
                self.assertIn(str(name), result.stderr)


if __name__ == "__main__":
    unittest.main()
