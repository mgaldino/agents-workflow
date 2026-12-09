# Adjudication finding schema

Use schema version `1.0`. The JSON record is authoritative; render the same information in Markdown for readers.

```json
{
  "schema_version": "1.0",
  "adjudication_id": "paper-slug:sha12:round1",
  "source": {
    "reviewed_artifact": "paper.pdf",
    "sha256": "64-lowercase-hex",
    "artifact_intact": true
  },
  "contract": {
    "required": true,
    "path": "quality_reports/argument_contracts/paper/sha/argument_contract.json",
    "sha256": "64-lowercase-hex",
    "contract_id": "paper:sha12:round1",
    "artifact_sha256": "64-lowercase-hex",
    "status": "PASS",
    "stale": false
  },
  "review_sources": [
    {"review_id": "R1", "path": "review.md", "sha256": "64-lowercase-hex"}
  ],
  "findings": [
    {
      "finding_id": "R1-F001",
      "source_review": "R1",
      "quoted_finding": "Verbatim or faithful normalized finding",
      "type": "overclaim",
      "severity": "major",
      "scientific_dimension": "scope",
      "held_decision": false,
      "status": "PARTIAL",
      "source_locations": ["p. 12, paragraph 2"],
      "defect_evidence": ["The sentence is broader than the estimate"],
      "refuting_evidence": ["The abstract already limits the population"],
      "mechanical_checks": [],
      "reasoning": "The local sentence is broad, but the paper does not make the universal claim alleged by the reviewer.",
      "proposed_fix_assessment": "safe",
      "disposition": "Narrow only the local sentence."
    }
  ],
  "summary": {
    "total": 1,
    "confirmed": 0,
    "partial": 1,
    "refuted": 0,
    "unresolved": 0,
    "held_decisions": 0
  },
  "adjudication": {
    "verdict": "READY_FOR_IMPLEMENTATION",
    "checked_at": "2026-08-27T12:00:00-03:00",
    "reasons": ["One bounded partial defect is ready for implementation"]
  }
}
```

When no argument contract is required, keep the `contract` object and set:

```json
{
  "required": false,
  "path": null,
  "sha256": null,
  "contract_id": null,
  "artifact_sha256": null,
  "status": null,
  "stale": false
}
```

Allowed `proposed_fix_assessment` values are `safe`, `unsafe`, `owner_decision`, `not_provided`, and `needs_design`.

## Markdown rendering

1. Source and contract identity
2. Executive disposition
3. Findings table
4. Evidence and reasoning by finding
5. Unsafe fixes and owner decisions
6. Unresolved items
7. Adjudication verdict
