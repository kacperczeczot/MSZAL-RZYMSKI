#!/usr/bin/env python3
"""Run the full Msza? 1986 extraction pipeline."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def run(script: str) -> None:
    result = subprocess.run([sys.executable, str(SCRIPTS / script)], check=False)
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main() -> None:
    for script in ("extract.py", "segment.py", "format.py", "post_patch.py", "build_catalog.py", "validate.py"):
        print(f"\n=== Running {script} ===")
        run(script)
    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()
