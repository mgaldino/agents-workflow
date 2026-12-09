#!/usr/bin/env python3
"""Regression tests for check_game_dag.py."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("check_game_dag.py")
SPEC = importlib.util.spec_from_file_location("check_game_dag", SCRIPT)
assert SPEC and SPEC.loader
dag = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(dag)


def manifest(nodes):
    return dag.normalize_nodes({"nodes": nodes})


class DependencyDagTests(unittest.TestCase):
    def test_ready_antichain_after_terminals_pass(self):
        nodes = manifest(
            [
                {"id": "t-a", "status": "pass", "artifact_hash": "a"},
                {"id": "t-b", "status": "pass", "artifact_hash": "b"},
                {"id": "r1-a", "depends_on": ["t-a"], "status": "pending"},
                {"id": "r1-b", "depends_on": ["t-b"], "status": "pending"},
                {
                    "id": "root",
                    "depends_on": ["r1-a", "r1-b"],
                    "status": "pending",
                },
            ]
        )
        self.assertEqual(dag.ready_nodes(nodes), ["r1-a", "r1-b"])
        self.assertEqual(
            dag.validate_candidate(nodes, ["r1-a", "r1-b"], dag.ready_nodes(nodes)),
            [],
        )
        self.assertEqual(
            dag.topological_batches(nodes),
            [["t-a", "t-b"], ["r1-a", "r1-b"], ["root"]],
        )

    def test_predecessor_cannot_start_early(self):
        nodes = manifest(
            [
                {"id": "terminal", "status": "pending"},
                {
                    "id": "earlier",
                    "depends_on": ["terminal"],
                    "status": "in_progress",
                },
            ]
        )
        errors = dag.validate_execution(nodes)
        self.assertTrue(any("started before dependency" in item for item in errors))

    def test_stale_dependency_hash_is_rejected(self):
        nodes = manifest(
            [
                {"id": "terminal", "status": "pass", "artifact_hash": "new"},
                {
                    "id": "earlier",
                    "depends_on": ["terminal"],
                    "status": "pass",
                    "artifact_hash": "earlier-v1",
                    "dependency_hashes": {"terminal": "old"},
                },
            ]
        )
        errors = dag.validate_execution(nodes)
        self.assertTrue(any("missing or stale" in item for item in errors))

    def test_cycle_is_rejected(self):
        nodes = manifest(
            [
                {"id": "a", "depends_on": ["b"]},
                {"id": "b", "depends_on": ["a"]},
            ]
        )
        with self.assertRaises(dag.ManifestError):
            dag.topological_order(nodes)

    def test_changed_node_invalidates_all_descendants(self):
        nodes = manifest(
            [
                {"id": "terminal", "status": "pass", "artifact_hash": "t"},
                {"id": "middle", "depends_on": ["terminal"]},
                {"id": "root", "depends_on": ["middle"]},
                {"id": "other"},
            ]
        )
        self.assertEqual(dag.descendants(nodes, ["terminal"]), ["middle", "root"])

    def test_pass_node_requires_own_hash(self):
        nodes = manifest([{"id": "terminal", "status": "pass"}])
        self.assertIn("terminal: PASS node lacks artifact_hash", dag.validate_execution(nodes))

    def test_execution_order_detects_historical_premature_start(self):
        nodes = manifest(
            [
                {
                    "id": "terminal",
                    "status": "pass",
                    "artifact_hash": "terminal-v1",
                    "started_order": 1,
                    "passed_order": 10,
                },
                {
                    "id": "earlier",
                    "depends_on": ["terminal"],
                    "status": "pass",
                    "artifact_hash": "earlier-v1",
                    "dependency_hashes": {"terminal": "terminal-v1"},
                    "started_order": 5,
                    "passed_order": 20,
                },
            ]
        )
        errors = dag.validate_execution(nodes, require_execution_order=True)
        self.assertTrue(any("started_order is not after" in item for item in errors))

    def test_execution_order_accepts_dependency_first_run(self):
        nodes = manifest(
            [
                {
                    "id": "terminal",
                    "status": "pass",
                    "artifact_hash": "terminal-v1",
                    "started_order": 1,
                    "passed_order": 10,
                },
                {
                    "id": "earlier",
                    "depends_on": ["terminal"],
                    "status": "pass",
                    "artifact_hash": "earlier-v1",
                    "dependency_hashes": {"terminal": "terminal-v1"},
                    "started_order": 11,
                    "passed_order": 20,
                },
            ]
        )
        self.assertEqual(
            dag.validate_execution(nodes, require_execution_order=True), []
        )

    def test_artifact_path_hash_is_checked(self):
        digest = __import__("hashlib").sha256(SCRIPT.read_bytes()).hexdigest()
        nodes = manifest(
            [
                {
                    "id": "terminal",
                    "status": "pass",
                    "artifact_hash": "sha256:" + digest,
                    "artifact_path": SCRIPT.name,
                }
            ]
        )
        self.assertEqual(dag.validate_artifact_files(nodes, SCRIPT.parent), [])


if __name__ == "__main__":
    unittest.main()
