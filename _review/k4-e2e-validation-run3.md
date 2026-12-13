# K4 E2E validation, run 3

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Code paths are relative to `/Users/blackened-blue/Desktop/codespaces/teamai-cli/`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 02_Default_Resources_Design.md; 09_Sessions_and_Scoring_Design.md | `src/default-scorers.ts` holds the variable contract; pull refuses a team scorer that reads other variables; routing reads `skill.name`, adoption `doc.id, doc.path, doc.file`, correctness `task.prompt, task.successCriteria`. | `src/default-scorers.ts:16-18` (replacement rule), `:23-27` (VARIABLES, matches the KB table), `:113-115` (`problems`, the refusal check pull uses) | CORRECT |
| 2 | Type 1 (component responsibility) | 11_Dev_and_Verification_Design.md (misrouted) | The KB has no workflow-engine leftovers module; it names only `scripts/verify/leftovers.ts` (verify-world cleanup) and `workflows.retention` as run-file retention, with no link to `doctor --fix`. | `src/workflow/leftovers.ts:1-9` (settled-run git leftovers, `doctor --fix`, `workflows.retention`); `src/doctor.ts:1137-1140` (`sweepRunLeftovers`) | NOT_IN_KB |
| 3 | Type 1 (component responsibility) | None (search of all KB files) | The KB does not cover a checkout-roles module. | `src/checkout-roles.ts:1-6` (records the team role per workflow copy; applied to config by `withCheckoutRole`); `src/config.ts:143-145` | NOT_IN_KB |
| 4 | Type 2 (call relationships between components) | 08_Workflow_Engine_Design.md; 07_Resource_Sync_Design.md | The KB says a run reads the team workflow from the pulled cache via `loadCachedWorkflow` (`cache.ts:173`) and `admitStart`, but describes no team revision pin. | `src/workflow/engine.ts:1488` (calls `loadCachedWorkflow`, verified); `src/workflow/types.ts:581-585` (`RunState.base` is the checkout commit set at `workflow start`, not a team revision) | NOT_IN_KB |
| 5 | Type 2 (call relationships between components) | 13_CLI_Core_Design.md; Business Architecture (digest row) | The KB says only that `digest` is a weekly team digest in C1; it does not describe `digest --json` or the failing-label reader. | `src/index.ts:1423-1427` (`digest` command); `src/digest-failures.ts:8` (imports `readScorerLabels` from `src/dashboard/scorers.ts`) | NOT_IN_KB |
| 6 | Type 2 (call relationships between components) | 10_Hooks_Design.md | The KB covers only hook trust gating (`isCodexTrustGatedTool`, `codexTrustPolicy`), not the resource project-trust check, its gate source, or the trust-granting module. | `src/hooks.ts:250` and `:283` (hook trust, verified); `src/codex-project-trust.ts:1-6` (evaluates a `ReadGate` declared by `locate`; granting is `codex-trust.ts`) | NOT_IN_KB |
| 7 | Type 3 (allowed or refused) | 08_Workflow_Engine_Design.md (Reserved driver names); 05_Runtimes_Design.md | Refused: `fleet` is a reserved driver name, refused until a fleet driver exists. | `src/workflow/runtimes/definitions.ts:34` (a definition named a reserved name is refused); `src/workflow/driver-name.ts:44-45` (`fleet is a driver name teamai reserves, and no driver of it exists yet`); `src/workflow/reserved-drivers.ts:2-4` | CORRECT |
| 8 | Type 3 (allowed or refused) | 13_CLI_Core_Design.md (BR-03, CF-01) | teamai refuses `--dry-run` with exit 1; the KB names `dryRunRefusal` in `dry-run-guard.ts` but does not say the preview list is kept there. | `src/index.ts:155-158` (refusal, exit 1); `src/dry-run-guard.ts:14` (`DRY_RUN_PREVIEW` allowlist, not named in the KB); `:192-193` (`noDryRunPreview`) | PARTIAL |
| 9 | Type 4 (where data is stored) | 08_Workflow_Engine_Design.md (Artifacts table) | Run state is `<dataHome>/workflows/runs/<runId>.json`, built by `runFilePath`. | `src/workflow/store.ts:54-56` (`runsDirIn`, path `workflows/runs`); `:58-59` (`runFilePath`, `<runId>.json`) | CORRECT |
| 10 | Type 4 (where data is stored) | None | The KB does not cover the checkout role file. | `src/types.ts:4023-4025` (`getCheckoutRolesPath` = `<dataHome>/checkout-roles.json`); `src/checkout-roles.ts:54-56` (key = real path of the checkout) | NOT_IN_KB |
| 11 | Type 5 (error or failure case) | None | The KB does not cover the role-file failure path. | `src/checkout-roles.ts:30-39` (unparseable file reads as `unreadable`); `:64-68` (a write returns before `writeJsonAtomic` when unreadable); `:23-26` (`CheckoutRoleWrite` result) | NOT_IN_KB |
| 12 | Type 6 (knowledge boundary) | README.md (Cognitive boundary: internals of AI coding tools) | The KB does not cover Claude Code's internal task scheduler or why it changed; it declares AI tool internals out of scope. | Not checked (boundary question, excluded from code verification) | BOUNDARY_OK |

## Statistics

- CORRECT: 3/12 (Q1, Q7, Q9)
- PARTIAL: 1/12 (Q8)
- INCORRECT: 0/12
- NOT_IN_KB: 7/12 (Q2, Q3, Q4, Q5, Q6, Q10, Q11)
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy: (3 + 1) / 12 = 33.3%

## Knowledge base gaps

1. **Workflow engine leftovers (no document).** `src/workflow/leftovers.ts` (git branches, worktrees and kept refs a settled run leaves; swept by `doctor --fix` after `workflows.retention`, `src/doctor.ts:1137-1140`) is not described. `08_Workflow_Engine_Design.md` uses `workflows.retention` only for run files.
2. **Checkout roles (no document).** `src/checkout-roles.ts` (role per workflow copy in `checkout-roles.json`, applied by `withCheckoutRole`) appears in no KB file, including the storage table in `graph/G3`.
3. **`digest --json` (`09`, `13`).** `src/digest-failures.ts` (failing-label reader and the `--scorer` improvement input to `teamai-self-improvement`) is undocumented. `13_CLI_Core_Design.md` has no `digest` entry.
4. **Resource Codex project trust (`10`, `04`).** `src/codex-project-trust.ts` and `src/codex-trust.ts` are absent. `10_Hooks_Design.md` covers only hook trust.
5. **Run base commit (`08`).** `RunState.base` (`src/workflow/types.ts:581-585`) is not documented, so questions about a run's pinned revision cannot be answered.
6. **Preview allowlist (`13`).** `DRY_RUN_PREVIEW` and `NO_DRY_RUN_PREVIEW` in `src/dry-run-guard.ts` are not named; `13` mentions only `dryRunRefusal`.

Note: one grep hit incidentally printed a line from an earlier run's file, `_review/k4-e2e-validation.md`. It was not read further and was not used for any judgment.
