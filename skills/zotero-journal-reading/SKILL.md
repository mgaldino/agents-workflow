---
name: zotero-journal-reading
description: Processar edições ou listas de leitura de periódicos em notas e itens Zotero, com fontes verificadas e leitores separados por artigo.
---

# Zotero Journal Reading

Turn a journal backlog into a trustworthy reading queue without asking one model context to absorb several papers. Preserve sources, delegate each research article to a new isolated reader, keep Zotero writes single-threaded, and do not call the work complete until handoffs, the final ledger, and Zotero agree.

## Non-negotiable architecture

The root agent is an orchestrator, not a batch reader.

- For every `research-article`, call the subagent-spawn mechanism again with exactly one article and `fork_turns="none"` when that parameter is available. Never use inherited/full-history context for a reader.
- Never assign two or three articles to one subagent. Never reuse a completed or failed reader for another article.
- Concurrency is allowed only as a sliding window of independent one-article agents. With three available child slots, run at most three different fresh readers simultaneously, wait for a slot, validate the finished handoff, and spawn a new agent for the next article.
- The orchestrator must not read several full texts or synthesize their contents itself. It prepares and freezes inputs, dispatches, validates structured outputs, writes to Zotero, and maintains the ledger.
- If a reader needs a retry, launch a new fresh subagent for the same article. Allow at most two total attempts per article, then mark it blocked.
- If subagents are unavailable, do not silently revert to multi-paper reading. Complete safe acquisition/metadata work and report the reading stage as blocked.

Read [references/orchestration.md](references/orchestration.md) before dispatching any research article.

## Companion skills

The PDF checks require Poppler’s `pdftotext` and use `pdfinfo` when present. Zotero writes require an authorized Zotero connector or another authorized interface to the library.

- Read and use the installed Zotero skill before operating the live library. Its helper is the preferred interface for status, searches, children, import, and export.
- Read the lit-review skill only when the user also requests synthesis across completed notes, debates, or gaps. That synthesis must use a separate fresh synthesis agent after article-level work finishes.
- Every reader must read [references/note-template.md](references/note-template.md) before drafting its one note.
- The orchestrator must read [references/final-manifest.md](references/final-manifest.md) before creating or auditing the ledger.

## Authorization boundary

Read-only discovery and local source validation are allowed when in scope. Adding, deleting, or changing Zotero items is a write action. Proceed without reconfirmation only when the user already asked to add, attach, annotate, repair, or audit-and-fix those items. Never infer permission to initialize Git, create worktrees, or reorganize unrelated files.

## Required workflow

### 1. Inventory and classify before dispatch

Record DOI, title, authors, year, journal, and publication type. Search Zotero by exact DOI and then title; reuse an existing top-level record instead of creating a duplicate.

Default type rules:

- `research-article`: one fresh reader subagent and one reading note.
- `review`: attach the review when available; no reader note, because the review is itself the reading.
- `editorial`, `correction`, `introduction`, or `other`: preserve metadata/source, but no reader note unless the user explicitly requests one.

### 2. Preserve acquisition evidence and final state separately

Use one directory per item. Preserve raw metadata, landing pages, downloads, access dates, URLs, failures, and hashes. Treat the raw acquisition manifest as immutable evidence of attempts.

Maintain a separate `final_manifest.csv` for the source actually read, accepted/final handoff, and observed Zotero state, plus `orchestration_log.json` for every spawn/finish attempt. Subagents must never edit either shared file. The orchestrator is their only writer. Follow [references/final-manifest.md](references/final-manifest.md).

### 3. Follow the source ladder

Use the strongest legitimate source available:

1. published full text;
2. author-accepted manuscript, working paper, repository copy, or other open full text;
3. official full-text HTML;
4. official abstract verbatim;
5. unavailable.

Do not infer design, findings, contribution, evidence, or limitations from metadata. If only an abstract is available, its fresh reader reproduces only the official abstract and labels it verbatim.

For an open version, compare title, authors, date, abstract, design, and main results against the final publisher record. Record `none_detected` or every material difference in the task handoff, note, and final manifest.

### 4. Validate and freeze the source before dispatch

Download to a neutral temporary name. A successful request, `.pdf` extension, or HTTP status is not proof of a PDF.

Run:

Substitute the installed skill directory for `DIRETORIO_DA_SKILL`.

```bash
python3 "DIRETORIO_DA_SKILL/scripts/validate_pdf.py" path/to/download [more-paths]
```

A PDF must be nonempty, start with `%PDF-`, pass `pdfinfo` when available, and yield substantive text with `pdftotext -layout`. Keep challenge pages, empty files, and login screens under a raw/error location with their true extension; never attach them.

On HTTP 429, reduce request concurrency and use bounded exponential backoff. On a login or Cloudflare challenge, preserve the failure and move to legitimate open-source discovery; do not bypass access controls.

Before dispatch, compute the SHA-256 of the exact source. The attempt-specific task card under `item_dir/attempt-N/` freezes that path and hash. The reader must verify the same hash before reading; failed attempts remain preserved and are never overwritten.

### 5. Run the one-article fresh-agent loop

Use the protocol and schemas in [references/orchestration.md](references/orchestration.md).

For each research article, the orchestrator creates one immutable `item_task.json`, then spawns a fresh subagent whose prompt contains only:

- the skill path and instruction to read the note template;
- the one task-card path;
- the one article's source and metadata paths through that card;
- authorization to write only that item's note and `item_result.json`.

The reader writes the canonical UTF-8 Markdown note and its result sidecar, including section/page coverage for framing, theory, methods, results, conclusion/limitations, and key evidence. For long papers it reads incrementally by section rather than injecting the whole extracted text in one tool response. It returns only compact status and paths, never the note or full paper in its message. The orchestrator validates those files without loading all notes into its context.

After a completion, validate the handoff before opening another slot. Never use a follow-up task or message to give that agent a different paper; spawn a new agent with a new task name and `fork_turns="none"`.

### 6. Verify final metadata

Crossref and similar services are discovery inputs, not final authorities. Verify authors, title, year, DOI, journal, and publication type against the published PDF or publisher page. For an older open version, use final metadata and disclose version differences.

Do not put technical provenance in BibTeX `note`; Zotero may turn it into a visible child note. Keep provenance in raw/final manifests or use another field only after a one-item canary test.

### 7. Keep Zotero writes single-threaded

Reader subagents do not write to Zotero or the shared final manifest. After accepting a reader result, the orchestrator alone:

- probes Zotero status and confirms the destination;
- imports or reuses exactly one top-level record;
- attaches only validated source files;
- adds exactly one analytical or abstract-verbatim note for a research article;
- adds no note for a review by default;
- avoids removing pre-existing children or tags unless they were created by this run or cleanup was authorized.

If a UI edit is necessary, visible text is not proof of persistence. Re-read or reexport the saved item and compare it with the intended metadata.

### 8. Audit before declaring completion

Populate the final ledger from observed state, including task and result sidecars, then run:

```bash
python3 "DIRETORIO_DA_SKILL/scripts/audit_final_manifest.py" path/to/final_manifest.csv
```

Independently query each Zotero item's children and reexport corrected or ambiguous items. The audit must establish:

- one unique fresh reader agent and one single-article task for every research article;
- no reader-agent reuse across articles and no attempt above two;
- source and note hashes matching the handoff and manifest;
- no duplicate DOI, task ID, or Zotero item key;
- verified metadata and valid source files;
- exactly one note per research article with an available source;
- zero notes for reviews by default;
- at least one attachment for PDF source classes;
- no technical import note masquerading as a reading note.

Do not mark an item complete based on an expected or merely reported state. Name blocked and abstract-only cases explicitly.

## Cross-paper synthesis

If requested, wait until every item-level handoff is accepted. Spawn a separate fresh synthesis agent that receives only the completed notes and manifest, not the full PDFs. It may synthesize debates and gaps but must not rewrite the item notes or operate Zotero.

## Workspace isolation

One directory per item prevents file collisions. Worktrees are useful only for concurrent edits in an existing Git repository; verify the Git root and never initialize one without authorization. Worktrees do not isolate model context and are not a substitute for fresh subagents.

## Completion report

Return the final-manifest path and counts for items, item types, source classes, fresh reader agents, attempts/retries, notes, valid attachments, abstract-only cases, unavailable cases, duplicates prevented, and metadata corrections. Explicitly state that reader-agent reuse was zero, or report the violation. Name every exception and what the user will see in Zotero.
