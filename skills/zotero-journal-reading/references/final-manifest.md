# Final manifest contract

Create `final_manifest.csv` in UTF-8 after acquisition and recovery. It is distinct from the immutable raw acquisition log and records the source actually read, the one-article fresh-agent handoff, and observed Zotero state. Only the orchestrator writes it.

Read [orchestration.md](orchestration.md) for task-card and result-sidecar schemas.

## Required columns

| Column | Meaning |
|---|---|
| `doi` | Canonical DOI without `https://doi.org/`; blank only if no DOI exists. |
| `title` | Final title verified at the publisher or in the published source. |
| `item_type` | `research-article`, `review`, `editorial`, `correction`, `introduction`, or `other`. |
| `metadata_source` | Publisher page, published PDF, Crossref plus verification, or another named source. |
| `metadata_verified` | `true` only after authors, title, year, DOI, journal, and type were checked against a primary source. |
| `source_level` | `published_pdf`, `author_version`, `official_html`, `abstract_only`, or `none`. |
| `source_url` | URL of the source or official abstract. |
| `source_path` | Local source actually read; blank only for `none` or an abstract preserved in the note with an official URL. |
| `source_sha256` | SHA-256 of `source_path`; blank only when `source_path` is blank. |
| `source_validated` | `true` only after content and readability checks. |
| `reader_task_path` | `item_task.json` for the accepted attempt; required for research articles except explicitly skipped items. |
| `reader_result_path` | `item_result.json` for the accepted or final blocked attempt; required for research articles except explicitly skipped items. |
| `orchestration_log_path` | Shared batch `orchestration_log.json` containing every spawn/finish event, including discarded attempts. The same path appears on every row. |
| `note_path` | Canonical UTF-8 Markdown note; blank when `note_kind=none`. |
| `note_kind` | `analytical`, `abstract_verbatim`, or `none`. |
| `source_disclosed_in_note` | `true` when the note identifies the exact source/version read. |
| `version_divergence` | `not_applicable`, `none_detected`, or a concise description of material differences. |
| `zotero_item_key` | Observed Zotero top-level item key. |
| `zotero_bibtex_key` | Reexported BibTeX key when available. |
| `zotero_attachment_count` | Observed attachment-child count. |
| `zotero_note_count` | Observed note-child count. |
| `final_status` | `complete`, `blocked`, or `skipped`. |
| `exception` | Empty for ordinary complete cases; otherwise explain fallback, blocker, or user-directed exception. |

## Orchestration invariants

- Every non-skipped `research-article` has one accepted/final task card and result sidecar, while `orchestration_log.json` preserves every attempt.
- Each task contains exactly one article, `context_mode=fresh`, and attempt 1 or 2.
- Task DOI/local ID, source level, source path, and source hash match the manifest; its task card, source, metadata, note, and result remain inside the assigned `item_dir`.
- Result task ID, article ID, attempt, source hash, note kind, note path, note hash, and required section/page coverage match the task, manifest, and files.
- Each reader agent ID and task ID is unique across every event, including failed/discarded attempts. Reuse is a failure.
- The event log records `fork_turns=none`, enforces the configured active-reader capacity, and is work-conserving: whenever a pending article/retry and a free slot exist, the next event is a spawn rather than another finish.
- `review` and other non-research items have blank reader task/result paths by default.

## Content and Zotero invariants

- Nonempty DOIs, task IDs, reader agent IDs, and Zotero item keys are unique.
- A `complete` row has verified metadata and a validated source.
- `published_pdf` and `author_version` require a valid local PDF, matching SHA-256, and at least one Zotero attachment.
- `official_html` requires nonempty local HTML with matching SHA-256 and must not be mislabeled `.pdf`.
- A full-text research article uses `analytical`, one note, source disclosure, and exactly one Zotero note.
- An `abstract_only` research article uses `abstract_verbatim`, one note, source disclosure, exactly one Zotero note, and an exception explaining the fallback.
- A `review` uses `none`, blank `note_path`, and zero Zotero notes by default.
- `author_version` records explicit comparison as `none_detected` or a description.
- Technical acquisition messages never count as reading notes.

## Audit

Run:

Substitute the installed skill directory for `DIRETORIO_DA_SKILL`.

```bash
python3 "DIRETORIO_DA_SKILL/scripts/audit_final_manifest.py" final_manifest.csv
```

The command exits nonzero for broken invariants. Use `--allow-incomplete` only for a deliberately unfinished queue; the report must still name every blocked or skipped row.
