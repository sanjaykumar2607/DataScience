"""Check a reference invoice without changing the learner's selection."""
from pathlib import Path
import subprocess
import sys

lesson = Path(__file__).with_name("lesson_01.py")
result = subprocess.check_output([sys.executable, str(lesson), "536365"], text=True)
expected = ["Invoice: 536365", "Product lines: 7", "Units: 40", "Invoice total: GBP 139.12"]
for line in expected:
    if line not in result.splitlines():
        raise ValueError(f"Missing expected output: {line}")
print("Reference invoice verified.")
