import tempfile
import unittest
from pathlib import Path
from scripts.summarize_frames import load_frames, summarize

class FramesTest(unittest.TestCase):
    def test_constant(self):
        result = summarize([25.0] * 100, 40)
        self.assertEqual(result["avg_fps"], 40)
        self.assertEqual(result["one_percent_low_fps"], 40)
        self.assertEqual(result["over_budget_percent"], 0)
    def test_hitch(self):
        result = summarize([25] * 99 + [100], 40)
        self.assertEqual(result["p99_ms"], 25)
        self.assertEqual(result["one_percent_low_fps"], 10)
        self.assertEqual(result["over_2x_budget_frames"], 1)
        self.assertEqual(result["over_budget_percent"], 1)
    def test_invalid(self):
        for data in ([], [0], [-1], [float("nan")], [float("inf")]):
            with self.assertRaises(ValueError):
                summarize(data, 30)
        with self.assertRaises(ValueError):
            summarize([10], 0)
    def test_csv(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.csv"
            path.write_text("frame_ms\n25\n50\n", encoding="utf-8")
            self.assertEqual(load_frames(path), [25, 50])
            path.write_text("frame_ms\ninvalid\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_frames(path)
