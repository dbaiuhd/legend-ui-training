"""Exercise the still-image inspection CLI without a reference library."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

TOOL = Path(__file__).resolve().parents[1] / "scripts" / "check_regions.py"


class RegionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.blank = Image.new("RGBA", (6, 5))
        self.blank.save(self.folder / "before.png")

    def check(self, image, *args, error=None, full=False):
        if isinstance(image, Image.Image):
            image.save(self.folder / "after.png")
            image = "after.png"
        result = subprocess.run(
            [sys.executable, "-B", str(TOOL), "before.png", image, *map(str, args)],
            cwd=self.folder, capture_output=True, text=True,
        )
        if error is not None:
            self.assertEqual(result.returncode, 2)
            self.assertIn(error, result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        return report if full else report["regions"]

    def test_matte_preserves_raw_and_separates_hidden_rgb_from_filled_hole(self):
        edit = self.blank.copy()
        edit.putpixel((0, 0), (245, 102, 1, 0))
        edit.putpixel((1, 0), (0, 0, 0, 255))
        rect = ("--rect", 0, 0, 2, 1)
        raw = self.check(edit, *rect, full=True)
        self.assertNotIn("on_matte", raw)
        result = self.check(edit, *rect, "--matte", 0, 0, 0,
                            "--matte", 255, 255, 255, full=True)
        black, white = result.pop("on_matte")
        self.assertEqual(result, raw)
        self.assertEqual(raw["regions"][0]["inside"]["changed"], 2)
        self.assertEqual(black["rgb"], [0, 0, 0])
        self.assertEqual(white["rgb"], [255, 255, 255])
        self.assertEqual(black["regions"][0]["inside"]["changed"], 0)
        self.assertEqual(white["regions"][0]["inside"]["over"], 1)

    def test_partial_alpha_on_colored_matte_and_margin(self):
        edit = self.blank.copy()
        edit.putpixel((0, 0), (20, 100, 150, 128))
        edit.putpixel((1, 0), (42, 100, 150, 128))
        args = ("--rect", 0, 0, 1, 1, "--pad", 1, "--matte", 20, 100, 150)
        row = self.check(edit, *args, full=True)["on_matte"][0]["regions"][0]
        self.assertEqual(row["inside"]["changed"], 0)
        self.assertEqual(row["outside_band"]["over"], 1)
        row = self.check(edit, *args, "--threshold", 11, full=True)["on_matte"][0]["regions"][0]
        self.assertEqual(row["outside_band"]["over"], 0)

    def test_reject_invalid_matte(self):
        for value in (-1, 256):
            self.check(self.blank, "--rect", 0, 0, 1, 1, "--matte", 0, value, 0,
                       error="Matte channels")

    def test_alpha_hidden_rgb_threshold_and_corner(self):
        edit = self.blank.copy()
        edit.putpixel((0, 0), (0, 0, 0, 11))
        edit.putpixel((1, 0), (10, 10, 10, 0))
        edit.putpixel((2, 1), (255, 255, 255, 255))
        edit.putpixel((4, 3), (255, 255, 255, 255))
        corner, mark = self.check(edit, "--rect", 0, 0, 2, 1, "--rect", 2, 1, 1, 1, "--pad", 1)
        self.assertEqual(corner["inside"], {"pixels": 2, "changed": 2, "over": 1})
        self.assertEqual(corner["outside_band"], {"pixels": 4, "changed": 1, "over": 1})
        self.assertEqual(mark["inside"], {"pixels": 1, "changed": 1, "over": 1})

    def test_stray_mark_outside_preserved_text(self):
        edit = self.blank.copy()
        edit.putpixel((4, 2), (0, 0, 255, 0))
        row, = self.check(edit, "--rect", 2, 2, 2, 1, "--threshold", 255)
        self.assertEqual(row["inside"]["changed"], 0)
        self.assertEqual(row["outside_band"], {"pixels": 28, "changed": 1, "over": 0})
        row, = self.check(edit, "--rect", 4, 2, 2, 3, "--pad", 0, "--threshold", 0)
        self.assertEqual(row["outside_band"]["pixels"], 0)
        self.assertEqual(row["inside"]["over"], 1)

    def test_reject_misaligned_and_invalid_inputs(self):
        self.check(self.blank.crop((0, 0, 5, 5)), "--rect", 1, 1, 2, 2, error="sizes differ")
        for rect in [(-1, 1, 2, 3), (1, 2, 0, 1), (1, 3, 3, 3)]:
            self.check(self.blank, "--rect", *rect, error="outside canvas")
        for option, value in [("--pad", -1), ("--threshold", 256)]:
            self.check(self.blank, "--rect", 0, 0, 1, 1, option, value, error="threshold")

    def test_reject_animation(self):
        self.blank.save(self.folder / "clip.gif", save_all=True,
                        append_images=[Image.new("RGBA", self.blank.size, "red")])
        self.check("clip.gif", "--rect", 1, 1, 2, 2, error="same frame")


if __name__ == "__main__":
    unittest.main()
