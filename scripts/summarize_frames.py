#!/usr/bin/env python3
"""Read a normalized per-frame CSV (frame_ms). No game files are modified."""
import argparse
import csv
import json
import math
from pathlib import Path
import statistics

def load_frames(path):
    with Path(path).open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or reader.fieldnames.count("frame_ms") != 1:
            raise ValueError("CSV must have exactly one frame_ms column")
        frames = []
        for row in reader:
            try:
                value = float(row["frame_ms"])
            except (ValueError, TypeError):
                raise ValueError(f"Invalid frame_ms at CSV line {reader.line_num}") from None
            if not math.isfinite(value) or value <= 0:
                raise ValueError(f"Non-positive/non-finite frame_ms at CSV line {reader.line_num}")
            frames.append(value)
        return frames

def summarize(frames, target_fps):
    if not frames or any(not math.isfinite(x) or x <= 0 for x in frames):
        raise ValueError("Need nonempty positive finite frame durations")
    if not math.isfinite(target_fps) or target_fps <= 0:
        raise ValueError("Target FPS must be positive and finite")
    ordered = sorted(frames)
    n = len(ordered)
    total = math.fsum(ordered)
    budget = 1000 / target_fps
    def percentile(p):
        return ordered[math.ceil(n * p) - 1]
    return {
        "frames": n, "elapsed_s": total / 1000,
        "avg_fps": n * 1000 / total,
        "p50_ms": statistics.median(ordered),
        "p95_ms": percentile(.95), "p99_ms": percentile(.99),
        "one_percent_low_fps": 1000 / statistics.mean(ordered[-math.ceil(n * .01):]),
        "target_fps": target_fps, "budget_ms": budget,
        "over_budget_percent": 100 * sum(x > budget for x in ordered) / n,
        "over_2x_budget_frames": sum(x > 2 * budget for x in ordered),
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--target-fps", type=float, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(summarize(load_frames(args.csv), args.target_fps), indent=2, allow_nan=False))
    except (OSError, ValueError, OverflowError) as error:
        parser.error(str(error))
if __name__ == "__main__":
    main()
