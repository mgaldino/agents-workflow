# Templates for dependency-safe dynamic games

Use only the fields relevant to the game, but do not omit a field whose value can change equilibrium incentives.

## 1. Extensive-form contract

| Field | Specification | Primitive or derived? | Status/source |
|---|---|---|---|
| Players and types |  |  |  |
| Common prior / Nature |  |  |  |
| Horizon |  |  |  |
| Ordered moves |  |  |  |
| Simultaneous moves |  |  |  |
| Public observations |  |  |  |
| Private observations |  |  |  |
| Actions |  |  |  |
| Transition rule |  |  |  |
| Leaf decision problems |  |  |  |
| Terminal outcomes |  |  |  |
| Payoff dates |  |  |  |
| Discount convention |  |  |  |
| Outside/exit options |  |  |  |
| Solution concept |  |  |  |
| Tie-breaking |  |  |  |
| Equilibrium selection |  |  |  |
| Off-path beliefs |  |  |  |

## 2. History and information-set table

| History/node | Stage | Mover(s) | Observed history | Information set | Feasible actions | Successor state(s) |
|---|---:|---|---|---|---|---|
|  |  |  |  |  |  |  |

Audit questions:

- Are nodes in one information set observationally indistinguishable to the mover?
- Does any proposed strategy condition on information unavailable at that information set?
- Does a claimed proper subgame begin at a singleton information set and avoid cutting other information sets?
- When do simultaneous actions become public?

## 3. Sufficient-state registry

| State id | State key | Histories represented | Why payoff-sufficient | Why belief-sufficient | Compression risk |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

If two histories differ in feasible actions, transition probabilities, beliefs, payoffs, or admissible strategies, do not merge them without proof.

## 4. Continuation interface

| Field | Value |
|---|---|
| State id |  |
| Native payoff date |  |
| Strategies |  |
| Beliefs |  |
| Payoff vector/correspondence |  |
| Existence/uniqueness |  |
| Tie/selection rule |  |
| Assumptions used |  |
| Checks performed |  |
| Status | pending / in_progress / pass / failed / blocked |
| Artifact hash |  |

## 5. Derivation ledger

| Claim/result | State id | Depends on | Method | Status | Evidence/artifact | Reviewer |
|---|---|---|---|---|---|---|
|  |  |  |  | proved / checked numerically / conjecture / pending / rejected |  |  |

## 6. JSON dependency manifest

Use dependency direction, not chronology: `depends_on` lists the later continuation problems whose solutions the current node consumes.

```json
{
  "nodes": [
    {
      "id": "terminal-low",
      "depends_on": [],
      "status": "pass",
      "artifact_hash": "sha256:terminal-low-v1",
      "started_order": 10,
      "passed_order": 20
    },
    {
      "id": "terminal-high",
      "depends_on": [],
      "status": "pass",
      "artifact_hash": "sha256:terminal-high-v1",
      "started_order": 11,
      "passed_order": 21
    },
    {
      "id": "earlier-decision",
      "depends_on": ["terminal-low", "terminal-high"],
      "status": "pending"
    }
  ]
}
```

Allowed statuses are `pending`, `in_progress`, `pass`, `failed`, and `blocked`.

For a historical execution audit, encode the actual orchestrator-log order with numeric `started_order` and `passed_order` fields and invoke `--require-execution-order`. Event indices are preferable to worker-local clock times because concurrent workers may have unsynchronized clocks. A dependent node's `started_order` must be strictly greater than every dependency's `passed_order`.

When a node starts, add a `dependency_hashes` object freezing the exact inputs it consumed:

```json
{
  "id": "earlier-decision",
  "depends_on": ["terminal-low", "terminal-high"],
  "status": "in_progress",
  "dependency_hashes": {
    "terminal-low": "sha256:terminal-low-v1",
    "terminal-high": "sha256:terminal-high-v1"
  }
}
```

A `pass` node must also have its own `artifact_hash`. If an upstream hash changes, the verifier identifies affected descendants; reset them to `pending`, remove stale hashes and reviews, and rederive them.

For persistent work, serialize the exact continuation interface as a stable UTF-8 Markdown file or canonical JSON file. Generate its identifier with:

Use the installed skill directory for `DIRETORIO_DA_SKILL`.

```bash
python3 "DIRETORIO_DA_SKILL/scripts/hash_artifact.py" path/to/continuation-interface.json
```

Optionally record `artifact_path` in the manifest. The DAG verifier will then recompute the file hash relative to the manifest directory and reject mismatches. For an elementary game completed by one agent in one turn, an inline ledger is sufficient; do not create files merely to simulate provenance.

## 7. Parallelization schedule

| Batch | Ready nodes | Closed dependencies | Why no ancestor relation | Frozen input hashes | Authorized? |
|---:|---|---|---|---|---|
|  |  |  |  |  |  |

Same-stage labels are not proof of independence. Use the actual manifest and the verifier's `--candidate` option.

## 8. Discount and native-time ledger

| Imported value | Native date | Current decision date | Transformation | Number of discount applications |
|---|---:|---:|---|---:|
|  |  |  |  |  |

Every adjacent temporal transport should be visible. An immediate outside option and a delayed continuation must not be combined without an explicit primitive governing the choice.

## 9. Audit report

```text
GAME CLASS:
SOLUTION CONCEPT:
CONTRACT STATUS: PASS / PENDING PROTOCOL DECISION
GRAPH STATUS: ACYCLIC / CYCLIC-FIXED-POINT REQUIRED
TERMINAL STATES CLOSED:
READY ANTICHAIN:
ILLEGAL OR PREMATURE WORK:
MULTIPLICITY/SELECTION STATUS:
NATIVE-TIME AND DISCOUNT CHECK:
BELIEF/INFORMATION-SET CHECK:
DOWNSTREAM INVALIDATION REQUIRED:
OVERALL STATUS: PASS / FAIL / PENDING
```
