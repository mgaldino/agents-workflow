# Fresh one-article orchestration protocol

Read this file whenever at least one research article will be read or annotated.

## Core invariant

`one research article = one newly spawned reader agent = one isolated task card = one result sidecar`

This is a loop, not a delegation of mini-batches. Three concurrent agents may each read one different article, but no agent may receive multiple articles or be reused after completion.

## Roles and write ownership

### Orchestrator

- inventories and classifies items;
- acquires, validates, and hashes sources;
- creates task cards;
- maintains the sliding concurrency window;
- validates result sidecars and retries;
- is the only writer to `final_manifest.csv` and Zotero;
- does not ingest or summarize several full papers.

### Reader subagent

- is newly spawned with `fork_turns="none"` when the collaboration interface exposes that parameter;
- receives exactly one `item_task.json` and reads exactly one article;
- verifies the frozen source hash before reading;
- for long articles, reads incrementally by page/section and records coverage rather than loading all extracted pages at once;
- reads the note template and writes only its assigned note and result sidecar;
- does not edit Zotero, the final manifest, another item directory, or another paper's output;
- returns only status, exception, and output paths, not the note body.

## Sliding-window loop

1. Order pending research articles deterministically by DOI or stable item ID.
2. While capacity exists, create an attempt-specific task card and spawn a new agent with fresh context for the next article.
3. Wait for any reader to finish; do not wait for all active readers as a fixed batch.
4. Validate its task, result, source hash, note hash, and expected note kind.
5. If valid, accept the item, update the final manifest, and let the orchestrator write it to Zotero.
6. If invalid, preserve the failed artifacts and launch a different fresh agent for attempt 2 with the original frozen source and a concise machine-readable failure reason.
7. If attempt 2 fails, mark the item `blocked`. Never continue by handing another paper to either failed agent.
8. Fill the newly available slot with a new agent for the next article.

The number of simultaneously active readers is an execution detail. The unit of delegation is always one article.

## Task-card schema

Write one immutable task and result pair per attempt under `item_dir/attempt-N/`. Failed attempts are never overwritten:

```json
{
  "schema_version": 1,
  "task_id": "stable-article-id-attempt-1",
  "article_count": 1,
  "article_id": "10.1234/example",
  "title": "Final verified title",
  "item_type": "research-article",
  "attempt": 1,
  "context_mode": "fresh",
  "item_dir": "/absolute/path/item-directory",
  "source_level": "published_pdf",
  "source_path": "/absolute/path/article.pdf",
  "source_sha256": "hex digest",
  "metadata_path": "/absolute/path/metadata.json",
  "version_divergence": "not_applicable",
  "output_note_path": "/absolute/path/item-directory/attempt-1/nota_analitica.md",
  "output_result_path": "/absolute/path/item-directory/attempt-1/item_result.json"
}
```

Use DOI as `article_id` when available; otherwise use a stable local ID. `attempt` may be only `1` or `2`. `context_mode` must be `fresh`. The task card, metadata, source, note, and result must all remain inside `item_dir`. Do not put multiple source paths or article IDs in the card.

For `abstract_only`, `source_path` may point to the preserved official page; the reader copies only the official abstract verbatim. For `none`, the reader records `blocked` without fabricating a note.

## Reader prompt

The orchestrator's prompt should be compact and contain no other article content:

```text
Use $zotero-journal-reading as a fresh one-article reader.
Read the skill and its note template completely.
Your only assignment is the article in ITEM_TASK_PATH.
Verify its source SHA-256 before reading.
Write only output_note_path when the task requires a note and output_result_path.
Do not edit Zotero, final_manifest.csv, or any other item.
Return only status and the two output paths; do not paste the note.
```

Spawn with `fork_turns="none"`. Use a unique task name derived from the stable article ID and attempt. Do not send a follow-up task or message containing another article; the next article always receives a newly spawned agent.

## Result-sidecar schema

The reader writes `item_dir/attempt-N/item_result.json`:

```json
{
  "schema_version": 1,
  "task_id": "stable-article-id-attempt-1",
  "article_id": "10.1234/example",
  "article_count": 1,
  "attempt": 1,
  "context_mode": "fresh",
  "reader_agent_id": "unique-agent-id",
  "status": "complete",
  "source_sha256_verified": "hex digest",
  "note_kind": "analytical",
  "note_path": "/absolute/path/item-directory/attempt-1/nota_analitica.md",
  "note_sha256": "hex digest",
  "coverage": {
    "framing": "pp. 1-3",
    "theory": "pp. 3-8",
    "design_methods": "pp. 8-12",
    "results": "pp. 12-20",
    "conclusion_limitations": "pp. 20-23",
    "key_evidence": "Figure 2 and Table 3"
  },
  "exception": ""
}
```

Allowed statuses are `complete` and `blocked`. A completed analytical note requires all six nonempty coverage fields; page ranges may be replaced by section names when pagination is unavailable. A blocked result uses `note_kind: none`, blank `note_path` and `note_sha256`, empty coverage, and a concrete exception. An `abstract_only` completion uses `note_kind: abstract_verbatim` and `coverage: {"official_abstract": "source locator"}`.

The orchestrator rejects a result when the agent ID was already used in any earlier attempt, context is not fresh, article count is not one, task/result IDs differ, attempts exceed two, source hashes differ, note hashes differ, or paths point outside the assigned item and attempt directory.

## Batch orchestration log

The orchestrator is the sole writer of `orchestration_log.json`. It records every attempt, including failures that are not referenced as the final accepted row:

```json
{
  "schema_version": 1,
  "capacity": 3,
  "research_article_ids": ["10.1234/a", "10.1234/b"],
  "events": [
    {
      "seq": 1,
      "event": "spawn",
      "article_id": "10.1234/a",
      "attempt": 1,
      "task_id": "a-attempt-1",
      "reader_agent_id": "unique-agent-a1",
      "fork_turns": "none",
      "task_path": "/absolute/path/a/attempt-1/item_task.json"
    },
    {
      "seq": 2,
      "event": "finish",
      "article_id": "10.1234/a",
      "attempt": 1,
      "task_id": "a-attempt-1",
      "reader_agent_id": "unique-agent-a1",
      "result_path": "/absolute/path/a/attempt-1/item_result.json"
    }
  ]
}
```

Events are appended in observed order. The auditor simulates the ready queue and active readers. If a pending article or retry exists and capacity is free, the next event must be `spawn`; waiting for all current readers to finish before refilling the slot is rejected as fixed-batch scheduling.

## Context hygiene

- Do not paste reader notes into orchestration messages.
- Do not ask the root agent to compare full papers.
- Keep status messages limited to stable IDs, paths, hashes, note kind, and exceptions.
- Keep reading coverage in the result sidecar rather than pasting excerpts into orchestration messages.
- For cross-paper synthesis, spawn a new synthesis agent after completion and give it notes rather than PDFs.
