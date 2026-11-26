# Workspace tooling ownership transition

**Date:** 26 November 2026
**Scope:** ownership of workspace tooling only; no application or production-readiness change.

The sibling `unduguvero-workspace` repository is the canonical authority for
parent workspace configuration, orchestration, restoration, bootstrap,
repository audit, synchronization and graph management. Its `root-files/`
directory and `config/root-files-manifest.json` replace the former duplicate
sources under `uvse/tooling/workspace/`.

The management repository adopts the existing parent `AGENTS.md`, Makefile,
VS Code workspace and shareable root skills, together with the existing
workspace configuration auditor and its tests. It also owns sanitized reusable
Android helper code and the workspace governance scripts. Approved parent
commands are delegated to that repository; the seven product-workspace folders
remain independent Git repositories and the management repository remains a
sibling.

UVSE continues to own `check_docs.py` and its tests, the readiness renderer and
its tests, the structured readiness ledger, production audits, feature/role
matrices, product architecture and requirements, implementation roadmaps,
migration history and product/release acceptance evidence. The parent
`docs-check` and `readiness-report` targets continue to invoke those UVSE-owned
tools. Workspace migration verification does not close product gates or alter
the current production **NO-GO** decision.

After replacement parity and tests passed, the duplicate
`AGENTS.example.md`, `Makefile.example`, `unduguvero.code-workspace.example`,
`workspace_config_audit.py`, its tests and the former workspace-template README
were removed from UVSE. `check_docs.py`, `test_check_docs.py`,
`readiness_report.py` and `test_readiness_report.py` remain in UVSE. Historical
migration records were not rewritten.

## Verification

Verified on 26 November 2026:

- Management `make test` passed: 44 Python tests, shell syntax checks,
  `compileall`, and root-restoration shell tests.
- The product workspace `auth-check`, `workspace-doctor`, `workspace-status`,
  `workspace-config-check`, `workspace-stale-check`, `workspace-restore-check`,
  `graph-check`, `docs-check` and `readiness-report` targets passed.
- Configuration parity matched all 16 allowlisted root files; the stale scan
  found no old references in 83 active configuration files. Documentation
  verification passed 43 tests and checked local links in 33 Markdown files.
- `workspace-isolation-check` reported 51 passed, zero failed, zero unknown and
  zero skipped checks. It confirmed the existing `uvse_e2e` container, port
  5546 and original `uvse-api_uvse_e2e_pg_data` volume from Compose/Docker
  metadata only; it did not connect to or query the database. Four listening
  ports (53, 631, 5432 and 6379) remain unallocated by workspace configuration;
  their owners were not inferred or changed. No authorized Android device was
  attached during this check.
- The readiness renderer completed and reported **NO-GO** with 16 gates open.
  Workspace migration and verification do not satisfy product acceptance.
- The CI workflow's local manifest, JSON, executable-bit, and forbidden-path
  validations passed. The default bootstrap check passed without cloning or
  restoring files.
- Read-only main synchronization preflight correctly blocked the two dirty
  feature branches and reported the other six repositories ready; it changed
  no branch or file.

The pre-publication online audit wrote private text and JSON reports with mode
`0600` under `~/.local/state/unduguvero` (UTC report stamp
`20261125T235320Z`): 82 passed,
3 failed, 20 unknown and 0 skipped. The failures are the expected dirty UVSE
and management worktrees plus the management GitHub repository's current
default branch (`feature/workspace-management-repository`, where the audit
expects `main`). GitHub branch-protection/ruleset and combined-check data, and
exact-main workflow results for three repositories, remain unknown; the audit
does not count unavailable data as a pass. The management repository also has
no local `main` branch. No remote settings were changed.

At the pre-publication audit snapshot, UVSE was on
`chore/workspace-management-ownership` at
`b032394158b71bfe899b567c54d418719c7c4f43`; management was on
`feature/workspace-management-repository` at
`102cb1387ce12f3cc5deaf84b01f264192263a3c`. Those working-tree and PR findings
are historical and are superseded by the publication follow-up below.

## Publication follow-up (26 November 2026)

- Management commit `a6fcb408c02ee2c9451b663a7ea131852ca52ed8` was pushed to
  the existing feature branch and is included in
  [management PR #1](https://github.com/unduguvero/unduguvero-workspace/pull/1).
  Its `validate` check passed for this implementation commit.
- UVSE commit `da23969411fe49de047ec24b35ea1c6ab27c89c8` was pushed to
  `chore/workspace-management-ownership` and is included in
  [UVSE PR #5](https://github.com/unduguvero/uvse/pull/5). GitHub reported no
  hosted checks when inspected; the local documentation checks passed.
- Both PRs target `main` and remain open. No merge was performed. The remote
  management default branch was changed to `main` after owner authorization and
  verified through the repository API; local `origin/HEAD` now points to
  `origin/main`.
