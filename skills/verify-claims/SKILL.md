---
name: verify-claims
description: Verificar afirmações factuais de um texto em fontes independentes e reconciliar a evidência encontrada.
---

# /verify-claims — Chain-of-Verification on a Draft

Fact-check a draft using the Post-Flight Verification protocol.

Provide the draft as a file (.md, .qmd, .tex, .Rmd) or a text selection. Optional flags:

- `--source <path-or-url>` — one or more source-material pointers (repeat for multiple). If omitted, the skill infers from context (e.g., papers referenced, cited arXiv URLs).
- `--no-fail-closed` — downgrade FAIL outcomes to warnings without regeneration. Use sparingly.

## When to pick this skill

- **`/verify-claims`** (this skill) — ad-hoc fact-checking on any draft or text block the user hands you. One-shot, user-invoked.
- **`/proofread`** — grammar, typos, overflow. Different lens.
- **`/review-paper`** — full manuscript review, not just claim verification.

## How it works

Implements the 4-step CoVe loop from Dhuliawala et al. 2023 (arXiv:2309.11495), with architectural enforcement of the fresh-context independence trick.

### Phase 0 — Pre-Flight

Confirm:
- Draft file exists and is readable
- At least one source pointer available (either `--source` or auto-detected from draft)

If any fail → surface the failure, do NOT proceed.

### Phase 1 — Extract claims

Read the draft. Identify factual assertions of these types:

| Type | Example |
|------|---------|
| Citation | "Smith (2019, *JEL*) shows X" |
| Numerical fact | "N = 10,000", "ATT = 0.42" |
| Negative literature | "No prior work studies X" |
| Named entity | researcher, paper title, venue, package, estimator name |
| Dataset claim | "The CPS contains field `educ_attain`" |

Skip: opinions, forward-looking suggestions, definitions the draft introduces.

Output a claims table:

```markdown
| ID | Claim | Source hint |
|----|-------|-------------|
| C1 | ... | ... |
```

### Phase 2 — Generate verification questions

One question per claim. Make it specific and answerable from the source alone.

### Phase 3 — Spawn independent verifier (fresh context)

Use a reader with a fresh context that receives the claim IDs, verification questions and source pointers. Keep the draft and its proposed answers with the coordinator until reconciliation. The reader returns a report with answers and source locations. If a fresh reader is unavailable, check the sources and record the review as a non-independent check.

### Phase 4 — Reconcile

Based on the report:

- **PASS** (all claims match source): produce a green Post-Flight block and return.
- **PARTIAL** (unverifiable claims remain): produce a yellow block flagging which claims need manual review.
- **FAIL** (at least one contradiction): produce a red block listing discrepancies with evidence. If the draft is writeable and the user asked for auto-correction, regenerate the affected sections using the verifier's evidence. Otherwise return the report and let the user decide.

Respect `--no-fail-closed`: on FAIL, produce the warning but do not regenerate.

## Example

```
/verify-claims manuscript.Rmd --source references/article-a.pdf --source references/article-b.pdf
```

## Exit behavior

- **All PASS:** summary printed.
- **Any FAIL:** summary printed with discrepancies highlighted.
- **UNMATCHED > 0 (with 0 FAIL):** warning — user must manually review.

## What this skill does NOT do

- **Re-run your analysis.** It compares claims against sources, not against code outputs.
- **Catch wrong specifications.** Whether a claim is the RIGHT claim is a review-paper question.
