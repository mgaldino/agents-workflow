#!/usr/bin/env python3
"""Validate a source-bound argument contract."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any


SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
REQUIRED_CHECKS = {
    "coverage",
    "anchors",
    "scope",
    "nonclaims",
    "preferred_specification",
    "ambiguities",
    "source_hash",
}
PROFILE_FIELDS = {
    "general": set(),
    "empirical": {"treatment", "outcome", "estimands", "preferred_specification", "mechanisms"},
    "formal": {"players", "timing", "information", "actions_strategies", "equilibrium_concept", "assumptions", "propositions", "mechanisms", "comparative_statics"},
    "consulting": {"mandate", "evaluation_type", "audience", "client_questions", "findings", "recommendations", "scope"},
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def nonempty(value: Any) -> bool:
    return value is not None and value != "" and value != [] and value != {}


def require_keys(obj: Any, keys: set[str], where: str, errors: list[str]) -> None:
    if not isinstance(obj, dict):
        errors.append(f"{where} must be an object")
        return
    for key in sorted(keys - set(obj)):
        errors.append(f"missing {where}.{key}")


def validate(data: Any, artifact: Path | None) -> list[str]:
    errors: list[str] = []
    require_keys(data, {"schema_version", "contract_id", "profile", "source", "document", "section_map", "synthesis", "reconciliation", "gate"}, "root", errors)
    if not isinstance(data, dict):
        return errors
    gate_status = data.get("gate", {}).get("status") if isinstance(data.get("gate"), dict) else None
    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be 1.0")
    if not nonempty(data.get("contract_id")):
        errors.append("contract_id must be non-empty")

    profile = data.get("profile")
    expected_profile_fields = PROFILE_FIELDS.get(profile) if isinstance(profile, str) else None
    if expected_profile_fields is None:
        errors.append("profile must be general, empirical, formal, or consulting")
    reconciliation = data.get("reconciliation", {})

    source = data.get("source", {})
    require_keys(source, {"reviewed_artifact", "sha256", "editable_sources"}, "source", errors)
    expected_hash = source.get("sha256") if isinstance(source, dict) else None
    if not isinstance(expected_hash, str) or not SHA256_RE.fullmatch(expected_hash):
        errors.append("source.sha256 must be 64 lowercase hex characters")
    editable_sources = source.get("editable_sources", []) if isinstance(source, dict) else []
    if not isinstance(editable_sources, list):
        errors.append("source.editable_sources must be a list")
    else:
        for index, item in enumerate(editable_sources):
            require_keys(item, {"path", "sha256"}, f"source.editable_sources[{index}]", errors)
            if isinstance(item, dict) and not SHA256_RE.fullmatch(str(item.get("sha256", ""))):
                errors.append(f"source.editable_sources[{index}].sha256 is invalid")
    if artifact is not None:
        if not artifact.is_file():
            errors.append(f"artifact does not exist: {artifact}")
        elif isinstance(expected_hash, str) and sha256_file(artifact) != expected_hash:
            errors.append("artifact hash does not match source.sha256")

    document = data.get("document", {})
    require_keys(document, {"title", "language", "format", "word_count", "page_count", "substantive_sections"}, "document", errors)
    if isinstance(document, dict) and not nonempty(document.get("title")):
        errors.append("document.title must be non-empty")

    sections = data.get("section_map")
    if not isinstance(sections, list) or not sections:
        errors.append("section_map must be a non-empty list")
    else:
        section_ids: set[str] = set()
        required = {"section_id", "title", "locator", "reader_id", "function", "claims", "evidence", "non_claims", "ambiguities"}
        for index, section in enumerate(sections):
            require_keys(section, required, f"section_map[{index}]", errors)
            if isinstance(section, dict):
                section_id = section.get("section_id")
                if not isinstance(section_id, str) or not section_id.strip():
                    errors.append(f"section_map[{index}].section_id must be a non-empty string")
                elif section_id in section_ids:
                    errors.append(f"duplicate section_id: {section_id}")
                else:
                    section_ids.add(section_id)
                for key in ("claims", "evidence", "non_claims", "ambiguities"):
                    if not isinstance(section.get(key), list):
                        errors.append(f"section_map[{index}].{key} must be a list")

    synthesis = data.get("synthesis", {})
    require_keys(synthesis, {"thesis", "research_question", "contribution", "claim_type", "core_claims", "evidence_map", "scope_conditions", "non_claims", "terminology", "ambiguities", "profile_fields", "not_applicable"}, "synthesis", errors)
    if isinstance(synthesis, dict):
        for key in ("thesis", "research_question", "contribution", "claim_type"):
            if not nonempty(synthesis.get(key)):
                errors.append(f"synthesis.{key} must be non-empty")
        for key in ("core_claims", "evidence_map", "non_claims"):
            if not isinstance(synthesis.get(key), list) or not synthesis.get(key):
                errors.append(f"synthesis.{key} must be a non-empty list")
        for key in ("scope_conditions", "terminology", "ambiguities"):
            if not isinstance(synthesis.get(key), list):
                errors.append(f"synthesis.{key} must be a list")
        evidence_map = synthesis.get("evidence_map")
        if isinstance(evidence_map, list):
            for index, item in enumerate(evidence_map):
                require_keys(
                    item, {"claim_id", "source_locator", "evidence", "scope"},
                    f"synthesis.evidence_map[{index}]", errors,
                )
        profile_fields = synthesis.get("profile_fields", {})
        not_applicable = synthesis.get("not_applicable", {})
        if not isinstance(profile_fields, dict):
            errors.append("synthesis.profile_fields must be an object")
        elif expected_profile_fields is not None:
            for key in sorted(expected_profile_fields):
                if key not in profile_fields:
                    errors.append(f"missing synthesis.profile_fields.{key}")
                elif not nonempty(profile_fields.get(key)):
                    reason = not_applicable.get(key) if isinstance(not_applicable, dict) else None
                    has_recorded_uncertainty = gate_status == "FAIL" and (
                        bool(synthesis.get("ambiguities"))
                        or (isinstance(reconciliation, dict) and bool(reconciliation.get("unresolved")))
                    )
                    if not nonempty(reason) and not has_recorded_uncertainty:
                        errors.append(f"empty profile field {key} requires synthesis.not_applicable.{key}")

    require_keys(reconciliation, {"questions", "responses", "unresolved"}, "reconciliation", errors)
    if isinstance(reconciliation, dict):
        for key in ("questions", "responses", "unresolved"):
            if not isinstance(reconciliation.get(key), list):
                errors.append(f"reconciliation.{key} must be a list")

    gate = data.get("gate", {})
    require_keys(gate, {"status", "round", "checked_at", "checks", "reasons"}, "gate", errors)
    if isinstance(gate, dict):
        status = gate.get("status")
        if status not in ("PASS", "FAIL"):
            errors.append("gate.status must be PASS or FAIL")
        checks = gate.get("checks", {})
        require_keys(checks, REQUIRED_CHECKS, "gate.checks", errors)
        if not isinstance(gate.get("reasons"), list) or not gate.get("reasons"):
            errors.append("gate.reasons must be a non-empty list")
        if status == "PASS":
            if isinstance(checks, dict) and any(checks.get(key) is not True for key in REQUIRED_CHECKS):
                errors.append("PASS requires every gate check to be true")
            if isinstance(reconciliation, dict) and reconciliation.get("unresolved"):
                errors.append("PASS requires reconciliation.unresolved to be empty")
            if isinstance(synthesis, dict) and synthesis.get("ambiguities"):
                errors.append("PASS requires synthesis.ambiguities to be empty")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contract", type=Path)
    parser.add_argument("--artifact", type=Path, required=True)
    args = parser.parse_args()
    try:
        data = json.loads(args.contract.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 1
    errors = validate(data, args.artifact)
    if errors:
        for error in errors:
            print(f"INVALID: {error}", file=sys.stderr)
        return 1
    print(f"VALID: {args.contract}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
