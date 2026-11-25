# Readiness Reporting Design — 25 November 2026

## Intent

Provide a permanent, evidence-backed view of the remaining mobile-only UVSE launch backlog. The report must show implementation progress separately from acceptance evidence, retain the NO-GO decision, and make pending, blocked, deferred and unverified work visible.

## Goals and non-goals

- Keep one structured source of truth in `docs/status/readiness-evidence-2026-11-25.json`.
- Render a deterministic text report by default and Markdown on request using Python's standard library.
- Record exact repository SHAs and source-document references for every gate.
- Keep workspace migration checks in an environment-baseline section, separate from product acceptance.
- Preserve mobile-only launch scope, optional KYC and deferred Web/Control Center work.
- Do not implement application features, infer approval from source presence, or promote production to GO.

## Approaches

1. Parse status prose and Markdown tables at report time. Rejected because the existing documents are narrative snapshots with different scopes and dates; extraction would be fragile and could turn old claims into current evidence.
2. Maintain a versioned JSON evidence ledger and render it with a small standard-library Python tool. Selected because the repo already uses Python tooling and JSON, the model can validate status values and provenance, and it avoids runtime dependencies.
3. Add YAML and a schema package. Rejected because the workspace has no YAML runtime contract for this task and the extra parser/schema dependency would not improve the evidence boundary.

## Model and report behavior

Each gate records its owner repositories, whether it is a first-launch requirement, implementation status, acceptance status, concise evidence summary, remaining proof and evidence IDs. Evidence records carry a date, source document, source kind, exact repository SHAs and a note describing what the evidence does and does not establish. Dates later than the ledger's `as_of` are rejected. The workspace migration and read-only database inspection are recorded as environment evidence and never satisfy product gates.

The renderer prints the decision from the ledger. A successful render only means the ledger validated and the report was generated. A GO ledger is invalid unless every required gate is production-released with a shared release ID, SHA-256 artifact digest(s), and full source SHAs for every gate owner repository. Owner approval and independent-review evidence must identify distinct actors and bind to that same release ID, with approval dates no later than the snapshot. User-optional KYC/avatar fields stay explicitly optional; this does not make safe feature acceptance optional. Deferred web and hub work remain visible but outside the mobile release gate count. Markdown links are calculated from the report's actual repository-relative output directory; Markdown output outside the repository is rejected.

## Constraints and remaining calls

- Keep exact test scope and environment distinctions: local, hosted disposable PostgreSQL, device smoke, provider sandbox and production are separate evidence kinds.
- Do not expose secrets, full identity numbers, private files or member data.
- Preserve the existing `make readiness-report` and `make docs-check` behavior. The latter already discovers all `test_*.py` files under `tooling/workspace`.
- The initial 25 November baseline is a documentation snapshot, not fresh application execution. Migration evidence is referenced from its completion report and existing main SHAs.
