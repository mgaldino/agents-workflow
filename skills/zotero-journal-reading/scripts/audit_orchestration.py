#!/usr/bin/env python3
"""Validate the complete fresh-agent event log for a journal-reading queue."""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


ANALYTICAL_COVERAGE = {
    "framing", "theory", "design_methods", "results",
    "conclusion_limitations", "key_evidence",
}


def resolve(base: Path, value: Any) -> Path | None:
    text = str(value or "").strip()
    if not text:
        return None
    path = Path(text).expanduser()
    return (path if path.is_absolute() else base / path).resolve(strict=False)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inside(path: Path | None, directory: Path | None) -> bool:
    return bool(path and directory and (path == directory or directory in path.parents))


def integer(value: Any, label: str, errors: list[str]) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        errors.append(f"{label}:not_an_integer")
        return -1
    return parsed


def load_json(path: Path | None, label: str, errors: list[str]) -> dict[str, Any] | None:
    if path is None or not path.is_file():
        errors.append(f"{label}_missing")
        return None
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        errors.append(f"{label}_invalid_json")
        return None
    if not isinstance(payload, dict):
        errors.append(f"{label}_not_an_object")
        return None
    return payload


def expected_note_kind(row: dict[str, str]) -> str:
    level = row["source_level"].strip()
    if level == "abstract_only":
        return "abstract_verbatim"
    if level == "none":
        return "none"
    return "analytical"


def validate_task(
    row: dict[str, str], task_path: Path | None, event: dict[str, Any],
    base: Path, errors: list[str], prefix: str,
) -> dict[str, Any] | None:
    task = load_json(task_path, f"{prefix}:task", errors)
    if task is None:
        return None
    article_id = row["doi"].strip() or row["title"].strip()
    attempt = integer(event.get("attempt"), f"{prefix}:event_attempt", errors)
    item_dir = resolve(base, task.get("item_dir"))
    attempt_dir = item_dir / f"attempt-{attempt}" if item_dir is not None else None
    source_path = resolve(base, row["source_path"])
    task_source_path = resolve(base, task.get("source_path"))
    note_path = resolve(base, task.get("output_note_path"))
    result_path = resolve(base, task.get("output_result_path"))
    metadata_path = resolve(base, task.get("metadata_path"))

    checks = [
        (task.get("schema_version") == 1, "task_schema_version"),
        (task.get("article_count") == 1, "task_article_count_not_one"),
        (task.get("article_id") == article_id, "task_article_id_mismatch"),
        (task.get("item_type") == "research-article", "task_item_type"),
        (task.get("attempt") == attempt, "task_attempt_mismatch"),
        (attempt in {1, 2}, "task_attempt_out_of_range"),
        (task.get("context_mode") == "fresh", "task_context_not_fresh"),
        (task.get("task_id") == event.get("task_id"), "task_id_event_mismatch"),
        (task.get("source_level") == row["source_level"].strip(), "task_source_level_mismatch"),
        (task_source_path == source_path, "task_source_path_mismatch"),
        (str(task.get("source_sha256", "")).casefold() == row["source_sha256"].strip().casefold(), "task_source_sha256_mismatch"),
        (str(task.get("version_divergence", "")).strip() == row["version_divergence"].strip(), "task_version_divergence_mismatch"),
        (item_dir is not None and item_dir.is_dir(), "task_item_dir_missing"),
        (task_path is not None and task_path.parent == attempt_dir, "task_path_not_attempt_scoped"),
        (result_path is not None and result_path.parent == attempt_dir, "task_result_not_attempt_scoped"),
        (metadata_path is not None and metadata_path.is_file() and inside(metadata_path, item_dir), "task_metadata_invalid"),
        (source_path is None or inside(source_path, item_dir), "task_source_outside_item_dir"),
        (note_path is None or note_path.parent == attempt_dir, "task_note_not_attempt_scoped"),
    ]
    for passed, code in checks:
        if not passed:
            errors.append(f"{prefix}:{code}")
    return task


def validate_result(
    row: dict[str, str], task: dict[str, Any] | None, result_path: Path | None,
    event: dict[str, Any], base: Path, errors: list[str], prefix: str,
) -> dict[str, Any] | None:
    result = load_json(result_path, f"{prefix}:result", errors)
    if result is None or task is None:
        return result
    article_id = row["doi"].strip() or row["title"].strip()
    attempt = integer(event.get("attempt"), f"{prefix}:event_attempt", errors)
    note_path = resolve(base, result.get("note_path"))
    task_note_path = resolve(base, task.get("output_note_path"))
    task_result_path = resolve(base, task.get("output_result_path"))
    expected_kind = expected_note_kind(row)

    checks = [
        (result.get("schema_version") == 1, "result_schema_version"),
        (result.get("article_count") == 1, "result_article_count_not_one"),
        (result.get("article_id") == article_id, "result_article_id_mismatch"),
        (result.get("task_id") == task.get("task_id") == event.get("task_id"), "result_task_id_mismatch"),
        (result.get("attempt") == attempt, "result_attempt_mismatch"),
        (result.get("context_mode") == "fresh", "result_context_not_fresh"),
        (str(result.get("reader_agent_id", "")).strip() == str(event.get("reader_agent_id", "")).strip(), "result_agent_mismatch"),
        (str(result.get("source_sha256_verified", "")).casefold() == row["source_sha256"].strip().casefold(), "result_source_sha256_mismatch"),
        (result.get("status") in {"complete", "blocked"}, "result_invalid_status"),
        (result_path == task_result_path, "result_path_task_mismatch"),
    ]
    for passed, code in checks:
        if not passed:
            errors.append(f"{prefix}:{code}")

    status = result.get("status")
    coverage = result.get("coverage")
    if status == "complete":
        if expected_kind == "none":
            errors.append(f"{prefix}:complete_without_source")
        if result.get("note_kind") != expected_kind:
            errors.append(f"{prefix}:result_note_kind_mismatch")
        if note_path != task_note_path or note_path is None or not note_path.is_file():
            errors.append(f"{prefix}:result_note_path_invalid")
        elif str(result.get("note_sha256", "")).casefold() != sha256(note_path):
            errors.append(f"{prefix}:result_note_sha256_mismatch")
        if not isinstance(coverage, dict):
            errors.append(f"{prefix}:result_coverage_not_an_object")
        elif expected_kind == "analytical":
            for field in sorted(ANALYTICAL_COVERAGE):
                if not str(coverage.get(field, "")).strip():
                    errors.append(f"{prefix}:result_coverage_missing:{field}")
        elif expected_kind == "abstract_verbatim" and not str(coverage.get("official_abstract", "")).strip():
            errors.append(f"{prefix}:result_coverage_missing:official_abstract")
    elif status == "blocked":
        if result.get("note_kind") != "none":
            errors.append(f"{prefix}:blocked_note_kind_not_none")
        if str(result.get("note_path", "")).strip() or str(result.get("note_sha256", "")).strip():
            errors.append(f"{prefix}:blocked_has_note")
        if coverage not in ({}, None):
            errors.append(f"{prefix}:blocked_has_coverage")
        if not str(result.get("exception", "")).strip():
            errors.append(f"{prefix}:blocked_without_exception")
    return result


def audit_orchestration(rows: list[dict[str, str]], base: Path) -> dict[str, Any]:
    errors: list[str] = []
    path_values = [resolve(base, row.get("orchestration_log_path", "")) for row in rows]
    if any(path is None for path in path_values):
        errors.append("orchestration_log_path_missing")
    paths = {path for path in path_values if path is not None}
    if len(paths) != 1:
        errors.append("orchestration_log_path_not_unique")
        return {"errors": errors, "reader_agents": 0, "attempts": {}, "events": 0, "max_active": 0}
    log_path = next(iter(paths))
    log = load_json(log_path, "orchestration_log", errors)
    if log is None:
        return {"errors": errors, "reader_agents": 0, "attempts": {}, "events": 0, "max_active": 0}

    if log.get("schema_version") != 1:
        errors.append("orchestration_log_schema_version")
    capacity = integer(log.get("capacity"), "orchestration_capacity", errors)
    if capacity < 1:
        errors.append("orchestration_capacity_invalid")
        capacity = 1
    events = log.get("events")
    if not isinstance(events, list):
        errors.append("orchestration_events_not_a_list")
        events = []

    research_rows = {
        row["doi"].strip() or row["title"].strip(): row
        for row in rows
        if row["item_type"].strip() == "research-article" and row["final_status"].strip() != "skipped"
    }
    declared = log.get("research_article_ids")
    if not isinstance(declared, list) or set(declared) != set(research_rows):
        errors.append("orchestration_article_set_mismatch")
    elif len(declared) != len(set(declared)):
        errors.append("orchestration_article_ids_not_unique")

    ready = {article_id: 1 for article_id in research_rows}
    active: dict[str, dict[str, Any]] = {}
    active_articles: set[str] = set()
    seen_agents: set[str] = set()
    seen_tasks: set[str] = set()
    attempts: Counter[str] = Counter()
    final: dict[str, str] = {}
    last_paths: dict[str, tuple[Path | None, Path | None, dict[str, Any] | None]] = {}
    max_active = 0

    for position, event in enumerate(events, start=1):
        prefix = f"event_{position}"
        if not isinstance(event, dict):
            errors.append(f"{prefix}:not_an_object")
            continue
        if event.get("seq") != position:
            errors.append(f"{prefix}:sequence_mismatch")
        kind = event.get("event")
        if ready and len(active) < capacity and kind != "spawn":
            errors.append(f"{prefix}:non_work_conserving_schedule")

        article_id = str(event.get("article_id", "")).strip()
        agent_id = str(event.get("reader_agent_id", "")).strip()
        task_id = str(event.get("task_id", "")).strip()
        attempt = integer(event.get("attempt"), f"{prefix}:attempt", errors)
        if article_id not in research_rows:
            errors.append(f"{prefix}:unknown_article")
            continue
        row = research_rows[article_id]

        if kind == "spawn":
            if event.get("fork_turns") != "none":
                errors.append(f"{prefix}:fork_turns_not_none")
            if not agent_id:
                errors.append(f"{prefix}:missing_agent_id")
            elif agent_id in seen_agents:
                errors.append(f"reader_agent_reused:{agent_id}")
            if not task_id:
                errors.append(f"{prefix}:missing_task_id")
            elif task_id in seen_tasks:
                errors.append(f"duplicate_reader_task_id:{task_id}")
            if len(active) >= capacity:
                errors.append(f"{prefix}:capacity_exceeded")
            if article_id in active_articles or article_id in final:
                errors.append(f"{prefix}:article_not_dispatchable")
            if ready.get(article_id) != attempt:
                errors.append(f"{prefix}:unexpected_attempt")
            if attempt not in {1, 2}:
                errors.append(f"{prefix}:attempt_out_of_range")

            task_path = resolve(base, event.get("task_path"))
            task = validate_task(row, task_path, event, base, errors, prefix)
            if agent_id:
                seen_agents.add(agent_id)
            seen_tasks.add(task_id)
            attempts[article_id] += 1
            ready.pop(article_id, None)
            active[agent_id] = {
                "article_id": article_id, "attempt": attempt, "task_id": task_id,
                "task_path": task_path, "task": task,
            }
            active_articles.add(article_id)
            max_active = max(max_active, len(active))
        elif kind == "finish":
            state = active.get(agent_id)
            if state is None:
                errors.append(f"{prefix}:finish_without_active_agent")
                continue
            if state["article_id"] != article_id or state["attempt"] != attempt or state["task_id"] != task_id:
                errors.append(f"{prefix}:finish_state_mismatch")
            result_path = resolve(base, event.get("result_path"))
            result = validate_result(row, state["task"], result_path, event, base, errors, prefix)
            active.pop(agent_id, None)
            active_articles.discard(article_id)
            last_paths[article_id] = (state["task_path"], result_path, result)
            status = result.get("status") if result else None
            if status == "complete":
                final[article_id] = "complete"
            elif status == "blocked" and attempt < 2:
                ready[article_id] = attempt + 1
            elif status == "blocked":
                final[article_id] = "blocked"
        else:
            errors.append(f"{prefix}:invalid_event")

    if active:
        errors.append("orchestration_active_agents_at_end")
    if ready:
        errors.append("orchestration_ready_articles_at_end")
    if set(final) != set(research_rows):
        errors.append("orchestration_final_article_set_mismatch")

    for article_id, row in research_rows.items():
        expected_status = row["final_status"].strip()
        if final.get(article_id) != expected_status:
            errors.append(f"manifest_status_mismatch:{article_id}")
        task_path, result_path, result = last_paths.get(article_id, (None, None, None))
        if resolve(base, row["reader_task_path"]) != task_path:
            errors.append(f"manifest_task_path_mismatch:{article_id}")
        if resolve(base, row["reader_result_path"]) != result_path:
            errors.append(f"manifest_result_path_mismatch:{article_id}")
        if result and result.get("status") == "complete":
            if resolve(base, row["note_path"]) != resolve(base, result.get("note_path")):
                errors.append(f"manifest_note_path_mismatch:{article_id}")

    return {
        "errors": errors,
        "reader_agents": len(seen_agents),
        "attempts": dict(attempts),
        "events": len(events),
        "max_active": max_active,
        "capacity": capacity,
    }
