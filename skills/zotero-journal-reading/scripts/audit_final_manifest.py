#!/usr/bin/env python3
"""Audit a zotero-journal-reading final_manifest.csv without changing files."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any

from validate_pdf import validate_one
from audit_orchestration import audit_orchestration


REQUIRED = {
    "doi", "title", "item_type", "metadata_source", "metadata_verified",
    "source_level", "source_url", "source_path", "source_sha256",
    "source_validated", "reader_task_path", "reader_result_path",
    "orchestration_log_path",
    "note_path", "note_kind", "source_disclosed_in_note",
    "version_divergence", "zotero_item_key", "zotero_bibtex_key",
    "zotero_attachment_count", "zotero_note_count", "final_status", "exception",
}
ITEM_TYPES = {"research-article", "review", "editorial", "correction", "introduction", "other"}
SOURCE_LEVELS = {"published_pdf", "author_version", "official_html", "abstract_only", "none"}
NOTE_KINDS = {"analytical", "abstract_verbatim", "none"}
TRUE = {"1", "true", "yes", "y"}
ANALYTICAL_COVERAGE = {
    "framing", "theory", "design_methods", "results",
    "conclusion_limitations", "key_evidence",
}


def truth(value: str) -> bool:
    return value.strip().casefold() in TRUE


def integer(value: Any, label: str, errors: list[str]) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        errors.append(f"{label}:not_an_integer")
        return -1
    if parsed < 0:
        errors.append(f"{label}:negative")
    return parsed


def resolve(base: Path, value: str) -> Path | None:
    if not value.strip():
        return None
    path = Path(value).expanduser()
    return (path if path.is_absolute() else base / path).resolve(strict=False)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: Path | None, label: str, errors: list[str]) -> dict[str, Any] | None:
    if path is None:
        errors.append(f"missing_{label}_path")
        return None
    if not path.is_file():
        errors.append(f"{label}_path_missing")
        return None
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        errors.append(f"invalid_{label}_json")
        return None
    if not isinstance(payload, dict):
        errors.append(f"{label}_not_an_object")
        return None
    return payload


def same_path(base: Path, value: Any, expected: Path | None) -> bool:
    if expected is None:
        return str(value or "").strip() == ""
    candidate = resolve(base, str(value or ""))
    return candidate == expected


def is_within(path: Path | None, directory: Path | None) -> bool:
    if path is None or directory is None:
        return False
    return path == directory or directory in path.parents


def audit_handoff(
    row: dict[str, str], base: Path, source_path: Path | None,
    note_path: Path | None, errors: list[str]
) -> tuple[str, str]:
    task_path = resolve(base, row["reader_task_path"])
    result_path = resolve(base, row["reader_result_path"])
    task = load_json(task_path, "reader_task", errors)
    result = load_json(result_path, "reader_result", errors)
    if task is None or result is None:
        return "", ""

    article_id = row["doi"].strip() or row["title"].strip()
    if task.get("schema_version") != 1:
        errors.append("reader_task_schema_version")
    if task.get("article_count") != 1:
        errors.append("reader_task_article_count_not_one")
    if task.get("article_id") != article_id:
        errors.append("reader_task_article_id_mismatch")
    if task.get("item_type") != "research-article":
        errors.append("reader_task_item_type")
    task_attempt = integer(task.get("attempt"), "reader_task_attempt", errors)
    if task_attempt not in {1, 2}:
        errors.append("reader_task_attempt_out_of_range")
    if task.get("context_mode") != "fresh":
        errors.append("reader_task_context_not_fresh")
    item_dir = resolve(base, str(task.get("item_dir", "")))
    if item_dir is None or not item_dir.is_dir():
        errors.append("reader_task_item_dir_missing")
    if not is_within(task_path, item_dir):
        errors.append("reader_task_outside_item_dir")
    if task.get("source_level") != row["source_level"].strip():
        errors.append("reader_task_source_level_mismatch")
    if not same_path(base, task.get("source_path"), source_path):
        errors.append("reader_task_source_path_mismatch")
    if source_path is not None and not is_within(source_path, item_dir):
        errors.append("reader_task_source_outside_item_dir")
    if str(task.get("source_sha256", "")).casefold() != row["source_sha256"].strip().casefold():
        errors.append("reader_task_source_sha256_mismatch")
    if not same_path(base, task.get("output_note_path"), note_path):
        errors.append("reader_task_note_path_mismatch")
    if note_path is not None and not is_within(note_path, item_dir):
        errors.append("reader_task_note_outside_item_dir")
    if not same_path(base, task.get("output_result_path"), result_path):
        errors.append("reader_task_result_path_mismatch")
    if not is_within(result_path, item_dir):
        errors.append("reader_task_result_outside_item_dir")
    metadata_path = resolve(base, str(task.get("metadata_path", "")))
    if metadata_path is None or not metadata_path.is_file():
        errors.append("reader_task_metadata_path_missing")
    elif not is_within(metadata_path, item_dir):
        errors.append("reader_task_metadata_outside_item_dir")

    if result.get("schema_version") != 1:
        errors.append("reader_result_schema_version")
    if result.get("article_count") != 1:
        errors.append("reader_result_article_count_not_one")
    if result.get("article_id") != article_id:
        errors.append("reader_result_article_id_mismatch")
    if result.get("task_id") != task.get("task_id"):
        errors.append("reader_result_task_id_mismatch")
    result_attempt = integer(result.get("attempt"), "reader_result_attempt", errors)
    if result_attempt != task_attempt:
        errors.append("reader_result_attempt_mismatch")
    if result.get("context_mode") != "fresh":
        errors.append("reader_result_context_not_fresh")
    reader_agent_id = str(result.get("reader_agent_id", "")).strip()
    if not reader_agent_id:
        errors.append("missing_reader_agent_id")
    if str(result.get("source_sha256_verified", "")).casefold() != row["source_sha256"].strip().casefold():
        errors.append("reader_result_source_sha256_mismatch")
    if result.get("note_kind") != row["note_kind"].strip():
        errors.append("reader_result_note_kind_mismatch")
    if not same_path(base, result.get("note_path"), note_path):
        errors.append("reader_result_note_path_mismatch")

    expected_result_status = "complete" if row["final_status"].strip() == "complete" else "blocked"
    if row["final_status"].strip() != "skipped" and result.get("status") != expected_result_status:
        errors.append("reader_result_status_mismatch")

    if note_path is not None and note_path.is_file():
        if str(result.get("note_sha256", "")).casefold() != sha256(note_path):
            errors.append("reader_result_note_sha256_mismatch")
    elif str(result.get("note_sha256", "")).strip():
        errors.append("reader_result_hash_without_note")

    coverage = result.get("coverage")
    if not isinstance(coverage, dict):
        errors.append("reader_result_coverage_not_an_object")
    elif row["note_kind"].strip() == "analytical":
        for field in sorted(ANALYTICAL_COVERAGE):
            if not str(coverage.get(field, "")).strip():
                errors.append(f"reader_result_coverage_missing:{field}")
    elif row["note_kind"].strip() == "abstract_verbatim":
        if not str(coverage.get("official_abstract", "")).strip():
            errors.append("reader_result_coverage_missing:official_abstract")

    task_id = str(task.get("task_id", "")).strip()
    if not task_id:
        errors.append("missing_reader_task_id")
    return reader_agent_id, task_id


def audit_row(index: int, row: dict[str, str], base: Path, allow_incomplete: bool) -> dict[str, object]:
    label = row.get("doi", "").strip() or row.get("title", "").strip() or f"row_{index}"
    errors: list[str] = []
    item_type = row["item_type"].strip()
    source_level = row["source_level"].strip()
    note_kind = row["note_kind"].strip()
    status = row["final_status"].strip()
    attachments = integer(row["zotero_attachment_count"], "zotero_attachment_count", errors)
    notes = integer(row["zotero_note_count"], "zotero_note_count", errors)

    if item_type not in ITEM_TYPES:
        errors.append("invalid_item_type")
    if source_level not in SOURCE_LEVELS:
        errors.append("invalid_source_level")
    if note_kind not in NOTE_KINDS:
        errors.append("invalid_note_kind")
    if status not in {"complete", "blocked", "skipped"}:
        errors.append("invalid_final_status")
    if not allow_incomplete and status != "complete":
        errors.append("incomplete_status")
    if status == "complete" and not truth(row["metadata_verified"]):
        errors.append("metadata_not_verified")
    if status == "complete" and not truth(row["source_validated"]):
        errors.append("source_not_validated")
    if status == "complete" and not row["zotero_item_key"].strip():
        errors.append("missing_zotero_item_key")

    source_path = resolve(base, row["source_path"])
    if source_path is not None:
        if not source_path.is_file():
            errors.append("source_path_missing")
        else:
            actual_hash = sha256(source_path)
            expected_hash = row["source_sha256"].strip().casefold()
            if not expected_hash:
                errors.append("missing_source_sha256")
            elif actual_hash != expected_hash:
                errors.append("source_sha256_mismatch")
    elif row["source_sha256"].strip():
        errors.append("hash_without_source_path")

    if source_level in {"published_pdf", "author_version"}:
        if source_path is None:
            errors.append("pdf_source_without_path")
        elif source_path.is_file():
            pdf_result = validate_one(source_path)
            if not pdf_result["valid"]:
                errors.extend(f"pdf:{value}" for value in pdf_result["errors"])
        if attachments < 1:
            errors.append("pdf_source_without_zotero_attachment")
    elif source_level == "official_html":
        if source_path is None:
            errors.append("html_source_without_path")
        elif source_path.is_file():
            if source_path.suffix.casefold() == ".pdf":
                errors.append("html_source_mislabeled_pdf")
            if source_path.stat().st_size == 0:
                errors.append("empty_html_source")
    elif source_level == "abstract_only" and not row["source_url"].strip():
        errors.append("abstract_without_official_url")

    note_path = resolve(base, row["note_path"])
    if note_kind == "none":
        if note_path is not None:
            errors.append("note_path_present_for_none")
    else:
        if note_path is None or not note_path.is_file():
            errors.append("note_path_missing")
        elif note_path.stat().st_size < 80:
            errors.append("note_too_short")
        if not truth(row["source_disclosed_in_note"]):
            errors.append("source_not_disclosed_in_note")

    reader_agent_id = ""
    task_id = ""
    if item_type == "research-article":
        expected_note = "abstract_verbatim" if source_level == "abstract_only" else "analytical"
        if source_level == "none":
            expected_note = "none"
        if note_kind != expected_note:
            errors.append(f"research_note_kind_expected:{expected_note}")
        expected_count = 0 if expected_note == "none" else 1
        if notes != expected_count:
            errors.append(f"research_zotero_note_count_expected:{expected_count}")
        if source_level == "abstract_only" and not row["exception"].strip():
            errors.append("abstract_fallback_not_explained")
        if status != "skipped":
            reader_agent_id, task_id = audit_handoff(row, base, source_path, note_path, errors)
    else:
        if row["reader_task_path"].strip() or row["reader_result_path"].strip():
            errors.append("nonresearch_reader_handoff_present")
        if item_type == "review" and (note_kind != "none" or notes != 0):
            errors.append("review_must_not_have_note_by_default")

    divergence = row["version_divergence"].strip()
    if source_level == "author_version" and divergence in {"", "not_applicable"}:
        errors.append("author_version_not_compared")

    return {
        "row": index, "item": label, "valid": not errors, "errors": errors,
        "reader_agent_id": reader_agent_id, "reader_task_id": task_id,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", help="Path to final_manifest.csv")
    parser.add_argument("--allow-incomplete", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    manifest = Path(args.manifest).expanduser().resolve()
    if not manifest.is_file():
        print(f"FAIL\tmissing_manifest\t{manifest}")
        return 1

    with manifest.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = sorted(REQUIRED - set(reader.fieldnames or []))
        if missing:
            print("FAIL\tmissing_columns\t" + ",".join(missing))
            return 1
        rows = list(reader)

    results = [audit_row(i, row, manifest.parent, args.allow_incomplete) for i, row in enumerate(rows, start=2)]
    global_errors: list[str] = []

    for field in ("doi", "zotero_item_key"):
        values = [row[field].strip().casefold() for row in rows if row[field].strip()]
        duplicates = sorted(value for value, count in Counter(values).items() if count > 1)
        global_errors.extend(f"duplicate_{field}:{value}" for value in duplicates)

    orchestration = audit_orchestration(rows, manifest.parent)
    global_errors.extend(orchestration["errors"])
    summary = {
        "manifest": str(manifest),
        "rows": len(rows),
        "valid_rows": sum(bool(result["valid"]) for result in results),
        "reader_agents": orchestration["reader_agents"],
        "reader_attempts": orchestration["attempts"],
        "orchestration_events": orchestration["events"],
        "max_active_readers": orchestration["max_active"],
        "reader_capacity": orchestration.get("capacity", 0),
        "reader_agent_reuse": any(error.startswith("reader_agent_reused:") for error in global_errors),
        "item_types": dict(Counter(row["item_type"].strip() for row in rows)),
        "source_levels": dict(Counter(row["source_level"].strip() for row in rows)),
        "note_kinds": dict(Counter(row["note_kind"].strip() for row in rows)),
        "global_errors": global_errors,
        "results": results,
    }
    passed = not global_errors and all(bool(result["valid"]) for result in results)
    summary["status"] = "PASS" if passed else "FAIL"

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(f"{summary['status']}\trows={len(rows)}\tvalid={summary['valid_rows']}\treaders={summary['reader_agents']}\tevents={summary['orchestration_events']}")
        for error in global_errors:
            print(f"FAIL\tglobal\t{error}")
        for result in results:
            if not result["valid"]:
                print(f"FAIL\trow={result['row']}\t{result['item']}\t" + ",".join(result["errors"]))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
