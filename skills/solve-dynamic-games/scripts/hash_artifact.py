#!/usr/bin/env python3
"""Print reproducible SHA-256 identifiers for continuation artifacts."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Hash exact continuation-interface files for a game DAG manifest."
    )
    parser.add_argument("artifacts", nargs="+", type=Path)
    args = parser.parse_args()

    for path in args.artifacts:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        print(f"sha256:{digest}  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
