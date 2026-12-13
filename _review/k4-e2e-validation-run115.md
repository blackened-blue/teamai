# K4 E2E validation, run 115

Scope: answers come only from the knowledge base (baseline `56fabd9e`), following README routing. No source repository was read. Code verification is left as "not checked" for every row.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 19 Summary; 17 §6 (`list`); 35 `loadCachedWorkflow` and `listCachedWorkflows` entries; 36 cache rules (cache.ts:173-228); 02 Default Resources table | Partly answered: cache.ts decides team, default or unrunnable (`loadCachedWorkflow`, `listCachedWorkflows`), and status.ts calls it; the label text and the printing function are not named in the KB. | not checked | pending |
| 2 | 1 (component responsibility) | 17 §6.1 and §6.4 (global `--verbose`); 34 status.ts entry | Not answered for workflows: the KB records only that global `--verbose` adds per-file detail (status.ts:445) and per-agent skills (status.ts:694-706); no workflow detail lines are documented. | not checked | pending |
| 3 | 1 (component responsibility) | 19 §1 `models switch` (Writes, Refusals); 37 switch.ts "Agent settings files"; 51 §3 key prompt and `resolveProfile` | switch.ts writes the agent settings files (`switchModelProfile`, paths at switch.ts:195-217); models-cmd.ts resolves the profile and prompts for a missing key (`chooseProfile` :585, key checks :659-684). | not checked | pending |
| 4 | 2 (call relationships) | 37 switch.ts "Locking" (line 208); 51 §3 dry-run lock skip; 16 `models restore` row | No, not under dry run: `restoreModelProfiles` takes the manifest lock (`<manifest>.lock`, withManifestLock switch.ts:95-109) only when dryRun is false (switch.ts:1729-1731). The KB does not confirm that the CLI passes dryRun at models-cmd.ts:694. | not checked | pending |
| 5 | 2 (call relationships) | 19 §1 `models switch` Options; 33 known-agents.ts `normalizeAgentList`; 37 `switchModelProfile` callers | Not answered: the KB records `--agent` as repeatable and `normalizeAgentList` dropping duplicates (known-agents.ts:38-43), but not which list `switchModelProfile` receives or where it is built. | not checked | pending |
| 6 | 3 (allowed or refused) | 19 Shared rules (`--dry-run`); 17 §1.1 exit codes; 14 dry-run guard note | Refused before the action: `models add` is in NO_DRY_RUN_PREVIEW, so the guard exits 1 with "has no --dry-run preview, nothing was run" (dry-run-guard.ts:192-193, index.ts:155-158). Nothing is written, because the action never runs. | not checked | pending |
| 7 | 3 (allowed or refused) | 17 §6.2 refusal table (status.ts:359-360); 17 §6.4 options | Refused: `--agent` with a non-skill type fails with "--source local / --agent only apply when listing skills." and exit 1 (status.ts:359-360). No workflow filter is applied. | not checked | pending |
| 8 | 4 (where data is stored) | 40 Resources `syncUserRulesFiles` (lines 1210-1246); 42 Tool Packages line 601; 33 hermes-config.ts `upsertSoulRules` (lines 140-155) | Path `.hermes/SOUL.md` (default home `~/.hermes`). No own file: a teamai-marked rules block is written into the existing SOUL.md. | not checked | pending |
| 9 | 4 (where data is stored) | 37 switch.ts "Manifest" and "Locking" (lines 207-208); 16 `models restore` row | The pre-switch record is the `previous` snapshot in `.teamai/models/managed.json`. The lock is `managed.json.lock`, derived from the `<manifest>.lock` rule; the KB does not quote the literal name. | not checked | pending |
| 10 | 5 (error or failure) | 18 §7 `doctor` (lines 385-397); 32 doctor.ts entries; 13 Common Issues 5 | Exit 1, with the single check "TeamAI is not initialized" and "Initialization is required before diagnostics can run." The stdout written under `--json` for this path is not recorded; the KB gives the `--json` report shape only for the initialized path. | not checked | pending |
| 11 | 5 (error or failure) | 19 §1 `models remove` (Refusals, models-cmd.ts:707); 19 Shared rules "Model errors" (index.ts:1277-1285) | Refused: logs "Team model profiles are read-only. Remove them in models/models.yaml." and exits 1; nothing is removed. The throw-to-exit-1 path comes from the shared model-error rule, not from the remove row itself. | not checked | pending |
| 12 | 6 (knowledge boundary) | README "Cognitive boundary", "Explicitly not covered" table | Declined: the KB excludes performance, load and latency figures and records no benchmark or load-test data. This median time is not in the knowledge base. | not checked | pending |

## KB gaps

- **Workflow listing labels (Q1):** no document names the function that assigns team, default or not-runnable to a workflow in `teamai list workflows`, or the function that prints the line. Source citations conflict: 02 cites `src/status.ts:622` as a caller of `loadCachedWorkflow` and `listCachedWorkflows`, while 35 cites `src/status.ts:625` as a caller of `resolveStart`.
- **Workflow `-v` detail (Q2):** no document describes workflow-specific detail lines under `list`; only the generic `--verbose` behaviour for skills and files is recorded.
- **`models switch` agent list (Q5):** the agent list passed to `switchModelProfile` with and without `--agent`, and where it is built, is not recorded.
- **Restore dry-run pass-through (Q4):** the KB does not confirm that the CLI passes `dryRun` into `restoreModelProfiles` at models-cmd.ts:694.
- **Profile resolution in the switch path (Q3):** the KB cites `resolveProfile` (models-cmd.ts:684) and `chooseProfile` (:585), but does not describe how the switch path calls `resolveProfileRef`.
- **`doctor --json` when not initialised (Q10):** the stdout content is not recorded.
- **Hermes home override (Q8):** the KB notes that `HERMES_HOME` moves the Hermes home, but in the hermes-hooks section only; the rules path is given for the default home.
- **Performance figures (Q12):** excluded by design. The KB has no latency or wall-clock data for `teamai list --json` on a 500-resource repo.

## Code verification (run 115, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `loadCachedWorkflow` and `listCachedWorkflows` are named. The label function and the print function were not given. |
| 2 | NOT_IN_KB | Declined for workflows. |
| 3 | PARTIAL | `switch.ts` writes the agent settings and `models-cmd.ts` resolves and prompts. The call path for the profile was not traced. |
| 4 | CORRECT | `restoreModelProfiles` returns the unlocked path under `dryRun` and takes `withManifestLock` only when it is false (`src/models/switch.ts:1727-1731`). |
| 5 | NOT_IN_KB | Declined. |
| 6 | CORRECT | `'models add'` is in `NO_DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:116`), so the command refuses before it writes. |
| 7 | CORRECT | `--source local / --agent only apply when listing skills.` with exit 1 (`src/status.ts:359`). |
| 8 | CORRECT | The Hermes rules are a block inside `SOUL.md`, not a separate file (`src/doctor-delivery.ts:929`, `:1009`). |
| 9 | PARTIAL | The record is `~/.teamai/models/managed.json` (`src/models/switch.ts:92`). The lock name was not quoted. |
| 10 | PARTIAL | The `TeamAI is not initialized` check exists (`src/doctor.ts:1197`). The `--json` stdout and exit code were not given. |
| 11 | CORRECT | `Team model profiles are read-only. Remove them in models/models.yaml.` is thrown at `src/models-cmd.ts:707`, and the command exits 1. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 5/12 (Q4, Q6, Q7, Q8, Q11), PARTIAL 4/12 (Q1, Q3, Q9, Q10), INCORRECT 0/12, NOT_IN_KB 2/12 (Q2, Q5), BOUNDARY_OK 1/1.
E2E accuracy = (5 + 1) / 12 = 50.0%.
