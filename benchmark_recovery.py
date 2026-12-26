#!/usr/bin/env python3
"""Measure the free local demonstration, not an AI model or paid DDS installation."""
import argparse
import json
from pathlib import Path
import shutil
import statistics
import subprocess
import sys
import tempfile
import time


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=5, choices=range(1, 21))
    args = parser.parse_args()
    source = Path(__file__).resolve().parent / "recovery.py"
    samples = {command: [] for command in ("start", "resume", "repeat")}
    for _ in range(args.trials):
        with tempfile.TemporaryDirectory(prefix="dds-bench-") as name:
            root = Path(name)
            script = root / "recovery.py"
            shutil.copyfile(source, script)
            for command in samples:
                start = time.perf_counter()
                p = subprocess.run([sys.executable, str(script), command], capture_output=True,
                                   text=True, encoding="utf-8", check=True, timeout=30, cwd=root)
                samples[command].append(round((time.perf_counter() - start) * 1000, 3))
                if command == "repeat" and "NO-OP" not in p.stdout:
                    raise RuntimeError("Replay detection was not confirmed")
    result = {
        "scope": "free offline synthetic Git checkpoint demo only",
        "trials": args.trials,
        "python": sys.version.split()[0],
        "git": subprocess.check_output(["git", "--version"], text=True).strip(),
        "median_ms": {name: round(statistics.median(values), 3) for name, values in samples.items()},
        "samples_ms": samples,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
