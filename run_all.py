"""Runs every task script of every lab and saves each terminal output to
Lab-XX/Output/results/<task>-output.txt. Screenshots are saved by the scripts
themselves into Lab-XX/Output/screenshots/.

Usage:   python run_all.py            (all labs)
         python run_all.py Lab-04     (only one lab)
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
only = sys.argv[1] if len(sys.argv) > 1 else None

for script in sorted(ROOT.glob("Lab-*/Tasks/Task-*/*.py")):
    lab = script.parents[2]
    task = script.parent.name
    if only and lab.name != only:
        continue
    results = lab / "Output" / "results"
    results.mkdir(parents=True, exist_ok=True)
    print(f"\n=== {lab.name} / {task} / {script.name} ===")
    proc = subprocess.run([sys.executable, script.name], cwd=script.parent,
                          capture_output=True, text=True)
    output = proc.stdout + proc.stderr
    print(output)
    out_file = results / f"{task.lower()}-output.txt"
    out_file.write_text(f"$ python {script.name}\n\n{output}", encoding="utf-8")
    print(f"-> saved {out_file.relative_to(ROOT)}")
