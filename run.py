"""Rebuild the dashboard from bundled data and verify the reference results."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
STEPS = (
    "analysis/verify.py",
    "analysis/run_analysis.py",
    "analysis/monthly.py",
    "analysis/rfm.py",
    "analysis/build_site.py",
)

if __name__ == "__main__":
    for script in STEPS:
        print(f"Running {script}", flush=True)
        subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, check=True)
    print("Analysis and checks complete.")
