# Argument contract schema

Use schema version `1.0`. `argument_contract.md` is the reader-facing rendering; `argument_contract.json` is the validated record. Both must describe the same contract.

## JSON shape

```json
{
  "schema_version": "1.0",
  "contract_id": "paper-slug:sha12:round1",
  "profile": "empirical",
  "source": {
    "reviewed_artifact": "paper.pdf",
    "sha256": "64-lowercase-hex",
    "editable_sources": [
      {"path": "paper.Rmd", "sha256": "64-lowercase-hex"}
    ]
  },
  "document": {
    "title": "Title",
    "language": "en",
    "format": "pdf",
    "word_count": 10000,
    "page_count": 40,
    "substantive_sections": 8
  },
  "section_map": [
    {
      "section_id": "S01",
      "title": "Introduction",
      "locator": "pp. 1-4",
      "reader_id": "reader-introduction",
      "function": "framing",
      "claims": ["C01"],
      "evidence": ["E01"],
      "non_claims": ["Does not claim universal scope"],
      "ambiguities": []
    }
  ],
  "synthesis": {
    "thesis": "One sentence",
    "research_question": "One sentence",
    "contribution": "One or more sentences",
    "claim_type": "causal",
    "core_claims": [
      {"claim_id": "C01", "text": "Claim", "strength": "scoped causal"}
    ],
    "evidence_map": [
      {
        "claim_id": "C01",
        "source_locator": "p. 3; Table 2",
        "evidence": "What supports the claim",
        "scope": "Where it applies"
      }
    ],
    "scope_conditions": ["Condition"],
    "non_claims": ["Explicit boundary"],
    "terminology": [
      {"preferred": "term", "avoid": ["broader term"], "reason": "scope"}
    ],
    "ambiguities": [],
    "profile_fields": {},
    "not_applicable": {}
  },
  "reconciliation": {
    "questions": [],
    "responses": [],
    "unresolved": []
  },
  "gate": {
    "status": "PASS",
    "round": 1,
    "checked_at": "2026-08-27T12:00:00-03:00",
    "checks": {
      "coverage": true,
      "anchors": true,
      "scope": true,
      "nonclaims": true,
      "preferred_specification": true,
      "ambiguities": true,
      "source_hash": true
    },
    "reasons": ["All required checks passed"]
  }
}
```

## Profile fields

### `empirical`

Required keys: `treatment`, `outcome`, `estimands`, `preferred_specification`, `mechanisms`.

### `formal`

Required keys: `players`, `timing`, `information`, `actions_strategies`, `equilibrium_concept`, `assumptions`, `propositions`, `mechanisms`, `comparative_statics`.

### `consulting`

Required keys: `mandate`, `evaluation_type`, `audience`, `client_questions`, `findings`, `recommendations`, `scope`.

### `general`

No additional keys are mechanically required. Explain why empirical or formal fields do not apply when their absence could otherwise be mistaken for incomplete reading.

For any required profile field genuinely inapplicable, set its value to `null` and add a non-empty reason under `synthesis.not_applicable` using the same key. `unclear` is not the same as inapplicable: unresolved uncertainty makes the gate fail.

## Markdown rendering

Use these headings in `argument_contract.md`:

1. Source-bound identity
2. Document profile
3. Thesis, question, and contribution
4. Core claims
5. Claim → evidence → scope map
6. Profile-specific contract
7. What the document does not claim
8. Terminology
9. Reconciliation log
10. Gate verdict

Include the full SHA-256 and contract ID near the top.
