#!/usr/bin/env python3
"""Validate and schedule a dynamic-game dependency manifest.

The manifest uses ``depends_on`` to record continuation problems consumed by a
node. A node may start only after every dependency is PASS with a frozen hash.
The scripts use only the Python standard library. Dependency output is grouped
into ready antichains rather than an arbitrary total order.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import defaultdict, deque
from pathlib import Path
from typing import Any


ALLOWED_STATUSES = {"pending", "in_progress", "pass", "failed", "blocked"}
STARTED_STATUSES = {"in_progress", "pass"}


class ManifestError(ValueError):
    """Raised when a dependency manifest violates the contract."""


def load_manifest(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ManifestError(f"manifest not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ManifestError(f"invalid JSON at line {exc.lineno}: {exc.msg}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("nodes"), list):
        raise ManifestError("manifest must be an object containing a 'nodes' list")
    return data


def normalize_nodes(data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    nodes: dict[str, dict[str, Any]] = {}
    for index, raw in enumerate(data["nodes"]):
        if not isinstance(raw, dict):
            raise ManifestError(f"nodes[{index}] must be an object")
        node_id = raw.get("id")
        if not isinstance(node_id, str) or not node_id.strip():
            raise ManifestError(f"nodes[{index}].id must be a non-empty string")
        if node_id in nodes:
            raise ManifestError(f"duplicate node id: {node_id}")
        depends_on = raw.get("depends_on", [])
        if not isinstance(depends_on, list) or not all(
            isinstance(item, str) and item for item in depends_on
        ):
            raise ManifestError(f"{node_id}.depends_on must be a list of node ids")
        if len(depends_on) != len(set(depends_on)):
            raise ManifestError(f"{node_id}.depends_on contains duplicates")
        status = raw.get("status", "pending")
        if status not in ALLOWED_STATUSES:
            allowed = ", ".join(sorted(ALLOWED_STATUSES))
            raise ManifestError(f"{node_id}.status must be one of: {allowed}")
        node = dict(raw)
        node["depends_on"] = depends_on
        node["status"] = status
        nodes[node_id] = node

    for node_id, node in nodes.items():
        for dep in node["depends_on"]:
            if dep == node_id:
                raise ManifestError(f"self-dependency at node: {node_id}")
            if dep not in nodes:
                raise ManifestError(f"{node_id} depends on missing node: {dep}")
    return nodes


def topological_order(nodes: dict[str, dict[str, Any]]) -> list[str]:
    """Return a flattened dependency-first order."""
    return [node_id for batch in topological_batches(nodes) for node_id in batch]


def topological_batches(nodes: dict[str, dict[str, Any]]) -> list[list[str]]:
    """Return dependency-first antichains; raise if the graph is cyclic."""
    indegree = {node_id: len(node["depends_on"]) for node_id, node in nodes.items()}
    dependents: dict[str, list[str]] = defaultdict(list)
    for node_id, node in nodes.items():
        for dep in node["depends_on"]:
            dependents[dep].append(node_id)

    current = sorted(node_id for node_id, degree in indegree.items() if degree == 0)
    batches: list[list[str]] = []
    visited = 0
    while current:
        batches.append(current)
        visited += len(current)
        next_batch: list[str] = []
        for node_id in current:
            for child in sorted(dependents[node_id]):
                indegree[child] -= 1
                if indegree[child] == 0:
                    next_batch.append(child)
        current = sorted(next_batch)

    if visited != len(nodes):
        cycle_nodes = sorted(node_id for node_id, degree in indegree.items() if degree > 0)
        raise ManifestError("cycle detected among: " + ", ".join(cycle_nodes))
    return batches


def dependency_is_frozen(node: dict[str, Any]) -> bool:
    return node["status"] == "pass" and bool(node.get("artifact_hash"))


def validate_execution(
    nodes: dict[str, dict[str, Any]], require_execution_order: bool = False
) -> list[str]:
    errors: list[str] = []
    for node_id, node in nodes.items():
        if node["status"] == "pass" and not node.get("artifact_hash"):
            errors.append(f"{node_id}: PASS node lacks artifact_hash")

        if require_execution_order and node["status"] in STARTED_STATUSES:
            started_order = node.get("started_order")
            if not isinstance(started_order, (int, float)):
                errors.append(f"{node_id}: started node lacks numeric started_order")
            if node["status"] == "pass":
                passed_order = node.get("passed_order")
                if not isinstance(passed_order, (int, float)):
                    errors.append(f"{node_id}: PASS node lacks numeric passed_order")
                elif isinstance(started_order, (int, float)) and passed_order < started_order:
                    errors.append(f"{node_id}: passed_order precedes started_order")

        if node["status"] not in STARTED_STATUSES:
            continue

        frozen = node.get("dependency_hashes", {})
        if not isinstance(frozen, dict):
            errors.append(f"{node_id}: dependency_hashes must be an object")
            continue

        for dep_id in node["depends_on"]:
            dep = nodes[dep_id]
            if not dependency_is_frozen(dep):
                errors.append(
                    f"{node_id}: started before dependency {dep_id} was PASS and hashed"
                )
                continue
            if frozen.get(dep_id) != dep.get("artifact_hash"):
                errors.append(
                    f"{node_id}: frozen hash for {dep_id} is missing or stale"
                )
            if require_execution_order:
                started_order = node.get("started_order")
                dependency_passed = dep.get("passed_order")
                if not isinstance(dependency_passed, (int, float)):
                    errors.append(f"{node_id}: dependency {dep_id} lacks numeric passed_order")
                elif isinstance(started_order, (int, float)) and started_order <= dependency_passed:
                    errors.append(
                        f"{node_id}: started_order is not after {dep_id}.passed_order"
                    )

        unexpected = sorted(set(frozen) - set(node["depends_on"]))
        if unexpected:
            errors.append(
                f"{node_id}: dependency_hashes contains undeclared inputs: "
                + ", ".join(unexpected)
            )
    return errors


def validate_artifact_files(
    nodes: dict[str, dict[str, Any]], manifest_directory: Path
) -> list[str]:
    errors: list[str] = []
    for node_id, node in nodes.items():
        artifact_path = node.get("artifact_path")
        if artifact_path is None:
            continue
        if not isinstance(artifact_path, str) or not artifact_path:
            errors.append(f"{node_id}: artifact_path must be a non-empty string")
            continue
        path = Path(artifact_path)
        if not path.is_absolute():
            path = manifest_directory / path
        try:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
        except OSError as exc:
            errors.append(f"{node_id}: cannot read artifact_path {path}: {exc}")
            continue
        expected = "sha256:" + digest
        if node.get("artifact_hash") != expected:
            errors.append(f"{node_id}: artifact_hash does not match artifact_path")
    return errors


def ready_nodes(nodes: dict[str, dict[str, Any]]) -> list[str]:
    ready: list[str] = []
    for node_id, node in nodes.items():
        if node["status"] != "pending":
            continue
        if all(dependency_is_frozen(nodes[dep]) for dep in node["depends_on"]):
            ready.append(node_id)
    return sorted(ready)


def descendants(nodes: dict[str, dict[str, Any]], changed: list[str]) -> list[str]:
    dependents: dict[str, set[str]] = defaultdict(set)
    for node_id, node in nodes.items():
        for dep in node["depends_on"]:
            dependents[dep].add(node_id)

    seen: set[str] = set()
    queue = deque(changed)
    while queue:
        current = queue.popleft()
        for child in dependents[current]:
            if child not in seen:
                seen.add(child)
                queue.append(child)
    return sorted(seen)


def has_path(nodes: dict[str, dict[str, Any]], start: str, target: str) -> bool:
    """Return whether start depends directly or indirectly on target."""
    queue = deque(nodes[start]["depends_on"])
    seen: set[str] = set()
    while queue:
        current = queue.popleft()
        if current == target:
            return True
        if current in seen:
            continue
        seen.add(current)
        queue.extend(nodes[current]["depends_on"])
    return False


def validate_candidate(
    nodes: dict[str, dict[str, Any]], candidate: list[str], ready: list[str]
) -> list[str]:
    errors: list[str] = []
    if len(candidate) != len(set(candidate)):
        errors.append("candidate batch contains duplicate node ids")
    for node_id in candidate:
        if node_id not in nodes:
            errors.append(f"candidate node does not exist: {node_id}")
        elif node_id not in ready:
            errors.append(f"candidate node is not ready: {node_id}")
    existing = [node_id for node_id in candidate if node_id in nodes]
    for index, left in enumerate(existing):
        for right in existing[index + 1 :]:
            if has_path(nodes, left, right) or has_path(nodes, right, left):
                errors.append(f"candidate nodes are ancestor-related: {left}, {right}")
    return errors


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate dynamic-game dependencies and report ready nodes."
    )
    parser.add_argument("manifest", type=Path, help="JSON dependency manifest")
    parser.add_argument(
        "--candidate",
        nargs="+",
        default=[],
        metavar="NODE",
        help="verify that these nodes form a ready parallel batch",
    )
    parser.add_argument(
        "--changed",
        nargs="+",
        default=[],
        metavar="NODE",
        help="list descendants invalidated if these node artifacts change",
    )
    parser.add_argument(
        "--require-execution-order",
        action="store_true",
        help="require log-derived order fields and audit actual start/pass chronology",
    )
    parser.add_argument("--json", action="store_true", help="emit machine-readable output")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        data = load_manifest(args.manifest)
        nodes = normalize_nodes(data)
        batches = topological_batches(nodes)
        order = [node_id for batch in batches for node_id in batch]
        execution_errors = validate_execution(nodes, args.require_execution_order)
        artifact_errors = validate_artifact_files(nodes, args.manifest.parent)
        ready = ready_nodes(nodes)

        changed_errors = [node_id for node_id in args.changed if node_id not in nodes]
        if changed_errors:
            raise ManifestError("changed node does not exist: " + ", ".join(changed_errors))
        invalidated = descendants(nodes, args.changed) if args.changed else []
        candidate_errors = validate_candidate(nodes, args.candidate, ready)
        errors = execution_errors + artifact_errors + candidate_errors
        result = {
            "valid": not errors,
            "dependency_first_order": order,
            "dependency_batches": batches,
            "ready": ready,
            "candidate": args.candidate,
            "invalidated_descendants": invalidated,
            "errors": errors,
        }
    except ManifestError as exc:
        result = {
            "valid": False,
            "dependency_first_order": [],
            "dependency_batches": [],
            "ready": [],
            "candidate": args.candidate,
            "invalidated_descendants": [],
            "errors": [str(exc)],
        }

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("VALID" if result["valid"] else "INVALID")
        if result["dependency_batches"]:
            rendered_batches = [
                "[" + ", ".join(batch) + "]" for batch in result["dependency_batches"]
            ]
            print("Dependency batches: " + " -> ".join(rendered_batches))
        print("Ready: " + (", ".join(result["ready"]) or "none"))
        if result["invalidated_descendants"]:
            print("Invalidated descendants: " + ", ".join(result["invalidated_descendants"]))
        for error in result["errors"]:
            print("ERROR: " + error)
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
