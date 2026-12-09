#!/usr/bin/env python3
"""Read-only validation for alleged PDF files.

Checks existence, nonzero size, PDF magic bytes, SHA-256, pdfinfo parsing when
available, and substantive text extraction with pdftotext. It never renames or
deletes an input.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path


MIN_ALPHANUMERIC_TEXT = 200


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_one(raw_path: str | Path) -> dict[str, object]:
    path = Path(raw_path).expanduser()
    result: dict[str, object] = {
        "path": str(path.resolve(strict=False)),
        "valid": False,
        "errors": [],
    }
    errors: list[str] = result["errors"]  # type: ignore[assignment]
    if not path.exists():
        errors.append("missing")
        return result
    if not path.is_file():
        errors.append("not_a_file")
        return result

    size = path.stat().st_size
    result["bytes"] = size
    if size == 0:
        errors.append("empty")
        return result

    with path.open("rb") as stream:
        magic = stream.read(5)
    result["magic"] = magic.decode("ascii", errors="replace")
    if magic != b"%PDF-":
        errors.append("invalid_pdf_magic")
        return result

    result["sha256"] = sha256(path)
    pdfinfo = shutil.which("pdfinfo")
    if pdfinfo:
        completed = subprocess.run(
            [pdfinfo, str(path)], capture_output=True, text=True, check=False
        )
        result["pdfinfo_checked"] = True
        if completed.returncode != 0:
            errors.append("pdfinfo_failed")
            result["pdfinfo_error"] = completed.stderr.strip()
            return result
        for line in completed.stdout.splitlines():
            if line.startswith("Pages:"):
                value = line.split(":", 1)[1].strip()
                result["pages"] = int(value) if value.isdigit() else value
                break
    else:
        result["pdfinfo_checked"] = False

    pdftotext = shutil.which("pdftotext")
    if not pdftotext:
        errors.append("pdftotext_unavailable")
        return result
    try:
        completed = subprocess.run(
            [pdftotext, "-layout", str(path), "-"],
            capture_output=True,
            text=True,
            check=False,
            timeout=120,
        )
    except subprocess.TimeoutExpired:
        errors.append("pdftotext_timeout")
        return result
    result["pdftotext_checked"] = True
    if completed.returncode != 0:
        errors.append("pdftotext_failed")
        result["pdftotext_error"] = completed.stderr.strip()
        return result
    extracted = completed.stdout
    alphanumeric = sum(character.isalnum() for character in extracted)
    result["text_characters"] = len(extracted)
    result["text_alphanumeric"] = alphanumeric
    if alphanumeric < MIN_ALPHANUMERIC_TEXT:
        errors.append("insufficient_extracted_text")
        return result

    result["valid"] = True
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="Alleged PDF files to validate")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    args = parser.parse_args()

    results = [validate_one(path) for path in args.paths]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for result in results:
            status = "PASS" if result["valid"] else "FAIL"
            detail = ",".join(result["errors"]) or "valid_pdf"
            print(f"{status}\t{result['path']}\t{detail}")
    return 0 if all(bool(result["valid"]) for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
