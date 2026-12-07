#!/usr/bin/env python3
"""Regenerate all language glue files in ``../glue/`` and ``../python/urusai/``."""

from __future__ import annotations

import glob
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    os.chdir(HERE)
    failed: list[str] = []
    for script in sorted(glob.glob("gen_*.py")):
        rc = subprocess.call([sys.executable, script])
        if rc != 0:
            failed.append(script)
    if failed:
        print(f"Glue generation failed for: {', '.join(failed)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
