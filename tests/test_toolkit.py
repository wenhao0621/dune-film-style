"""Run with python -m unittest discover -s tests from the repository root."""
from pathlib import Path
import csv
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "dune-film-style"
PLAN = SKILL / "assets" / "fog-harbor.csv"


def run_plan(path, fps=24, seconds=15, *extra):
    return subprocess.run(
        [sys.executable, str(SKILL / "scripts" / "production_check.py"),
         str(path), "--fps", str(fps), "--seconds", str(seconds), *map(str, extra)],
        capture_output=True, encoding="utf-8",
    )


class ToolkitTests(unittest.TestCase):
    def test_plates_and_tiles(self):
        with (SKILL / "assets" / "palettes.csv").open(encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([r["编号"] for r in rows], [f"{n:02}" for n in range(1, 17)])
        atlas = (SKILL / "references" / "atlas.md").read_text(encoding="utf-8")
        for r in rows:
            for key in ("P05", "P25", "P50", "P80", "P97"):
                self.assertRegex(r[key], r"^#[A-Fa-f0-9]{6}$")
                self.assertIn(r[key], atlas)
        tiles = list((SKILL / "assets" / "tiles").glob("*.svg"))
        self.assertEqual(len(tiles), 3)
        for tile in tiles:
            svg = ET.parse(tile).getroot()
            self.assertEqual((svg.get("width"), svg.get("height")), ("60mm", "60mm"))

    def test_examples_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            md = Path(tmp) / "分镜 表.md"
            result = run_plan(PLAN, 24, 15, "--markdown", md)
            self.assertEqual(result.returncode, 0, result.stderr)
            original = (ROOT / "examples" / "fog-harbor.md").read_text(encoding="utf-8")
            self.assertEqual(md.read_text(encoding="utf-8"), original)
            second = ROOT / "examples" / "seed-vault.csv"
            self.assertEqual(run_plan(second, 25, 10).returncode, 0)
            self.assertNotEqual(run_plan(second, 25, 10, "--markdown", md).returncode, 0)
            self.assertEqual(md.read_text(encoding="utf-8"), original)

    def test_reject_bad_cuts(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "bad.csv"
            for field, wrong in [("in_frame", "73"), ("in_frame", "71"),
                                 ("asset", "X"), ("state_in", "右止点")]:
                with self.subTest(field=field, value=wrong):
                    with PLAN.open(encoding="utf-8-sig", newline="") as f:
                        data = list(csv.reader(f))
                    data[2][data[0].index(field)] = wrong
                    with target.open("w", encoding="utf-8-sig", newline="") as f:
                        csv.writer(f).writerows(data)
                    result = run_plan(target)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("第 2 镜", result.stderr)
        self.assertNotEqual(run_plan(PLAN, 24, 14).returncode, 0)


if __name__ == "__main__":
    unittest.main()
