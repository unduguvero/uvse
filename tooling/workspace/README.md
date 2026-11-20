# Root tooling templates for Codex

These are **examples**, not installed configuration. The actual parent workspace at ~/Projects/undugu-vero is outside the independent uvse Git repository and cannot be modified via this GitHub connector.

1. Read existing root Makefile, undugu-vero.code-workspace, AGENTS.md, .agents/skills and code-review-graph files first.
2. Merge compatible targets from [Makefile.example](Makefile.example); do not overwrite a working Makefile. Note docs-check is a deliberate failing placeholder until a real checker is installed.
3. Merge [VS Code workspace template](undugu-vero.code-workspace.example) with actual folder names and user settings. Add uvse only after cloning.
4. Merge [root agent rules](AGENTS.example.md) while keeping owner-repo AGENTS.md authoritative.
5. Reuse the uvse/.agents/skills guidance selectively in the parent after reviewing existing skills.
6. Do not run verify-api-pg without the exact authorized guarded disposable PostgreSQL target. The parent orchestrator must not invoke production services or real provider actions.

For full requirements, see [workspace orchestration contract](../../docs/workspace/local-orchestration-and-agents.md) and [Codex master prompt](../../docs/UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md). The template pins are examples and must be reconciled against each package.json, .nvmrc and Python lock.
