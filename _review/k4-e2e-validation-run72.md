# K4 E2E validation, run 72

Answers taken only from the knowledge base (start at README.md, then the routed documents). No source repository was read. Questions: `_review/k4-questions-run72.md`.

Documents opened: README.md; 06, 10, 14, 17, 18, 19, 20 (routed by question type); module-detail sections 32, 33, 34, 37, 39 (routed by file name, searched with grep for the functions the questions name).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 17 section 8 (members); 33 section members.ts (lines 637-642) | listMembers (wired at src/index.ts:399-404) reads each members/<username>.yaml inline from the member read roots (src/members.ts:163-165); in reports mode the checkout comes from readableReportsWorktree (src/utils/reports-branch.ts:105-116), called at src/members.ts:122. | not checked | pending |
| 2 | 1 (component responsibility) | 18 section 6 (env, Masking); 32 section env-listing.ts (src/env-listing.ts:36) | Masking is at src/resources/env.ts:147-151: values of four or more characters show their first two characters then ****; shorter values show ****. The listing entry is envListing. The masking function's name is not in the KB. | not checked | pending |
| 3 | 1 (component responsibility) | 18 section 6 (packages); 39 section src/pkg/manifest.ts and src/pkg/commands.ts | The manifest is teamai.yaml, read by loadPackageManifest (src/pkg/manifest.ts:115, YAML parse :107-110). The install is pkgInstall (src/pkg/commands.ts:216-321). With no declared package it prints "No packages are declared in teamai.yaml" (src/pkg/commands.ts:242-246) and exits 0. | not checked | pending |
| 4 | 2 (call relationships) | 19 section 1 (models list); 33 section models-cmd.ts; 37 section src/models/profile.ts | The CLI entry calls modelsList (src/index.ts:1296). The listing is printed at src/models-cmd.ts:384-401 (empty case at :370, read run with dryRun at :350). Personal profiles live in models/models.yaml and models/values.json (src/models/profile.ts:194-200). The names of the listing builder and the personal-profile loader are not in the KB. | not checked | pending |
| 5 | 2 (call relationships) | 06 section Core flows (finish step) and Architecture; 33 section graph-aggregate.ts; 34 section rebuild-wiki-index.ts; 20 section 4.2 | The function is refreshTeamwikiIndexes (src/import-codebase.ts:682). It calls aggregateGlobalGraph (src/import-codebase.ts:684-685, writes .indices/graph-index.json) and the router.md and index.md rebuild (src/rebuild-wiki-index.ts:201, :250). The KB does not say what happens when a step throws. Conflict: 06 names only router.md and index.md as the outputs; 20 lists three files including graph-index.json. | not checked | pending |
| 6 | 3 (allowed or refused) | 14 section 6 (dry-run preview allowlist); 32 section dry-run-guard.ts; 18 section 8 (hooks remove); 33 section hooks-cmd (hooksRemove) | Not settled by the KB: the routed documents do not say whether hooks remove is on DRY_RUN_PREVIEW. If it is not listed, dryRunRefusal (src/dry-run-guard.ts:197-220) refuses it with "teamai <command> has no --dry-run preview, nothing was run" (src/dry-run-guard.ts:192-193), and src/index.ts:155-158 exits 1. hooksRemove (src/hooks-cmd.ts:400-402) has no preview branch in the KB. | not checked | pending |
| 7 | 3 (allowed or refused) | 17 section 8 (members, Writes); 20 section 3.1 (publish locks) | Yes, a reader may refresh and create the checkout: members list calls readableReportsWorktree (src/utils/reports-branch.ts:105-116) with pushIfCreated false, so a missing branch is created locally but not published. The status returned while the reports checkout's lock is held is not in the KB. The only busy result documented is the learnings-branch update (src/utils/branch-worktree.ts:1057-1060), which is a different branch. | not checked | pending |
| 8 | 4 (where data is stored) | 17 section 10.2 (projects set) and section 1.6 (scope); 34 section scope-selection.ts; 33 section member-env.ts; 34 section status.ts | saveScopeSelection (src/scope-selection.ts:15-20) writes the projects key. A project scope goes to saveLocalConfigForScope (src/scope-selection.ts:16-17). The file is the project partition's config.yaml under the teamai home at projects/<name>/ (partition paths at src/member-env.ts:31-42; config.yaml read at src/status.ts:271). A new install writes to the partition; the legacy file is <projectRoot>/.teamai/config.yaml. How <name> is derived is not in the KB. | not checked | pending |
| 9 | 4 (where data is stored) | 33 section kiro-hooks.ts; 18 section 8 (hooks list skip rules) | The Kiro session-start hook file is teamai.json under hookAdapterDir('kiro-hooks') (src/kiro-hooks.ts:26-27); the team-hook bridge is teamai-team.json in the same folder (:34-35). injectKiroHooks does nothing when ~/.kiro does not exist (:147-148). The function that decides the hookAdapterDir root is not in the routed documents. The member home comes from getUserHome() (src/hooks-cmd.ts:36). | not checked | pending |
| 10 | 5 (error or failure case) | 17 section 11.1 (tags read); 34 section tags.ts | The command prints "tags.yaml in <repo> could not be read. Fix it in the team repo, then run the command again." (src/tags.ts:63-66) and exits 1. The caller is tagsList (src/index.ts:602-603). The name of the function that prints the line is not in the KB. | not checked | pending |
| 11 | 5 (error or failure case) | 18 section 7 (doctor); 32 section doctor.ts | Declined for the specifics. The KB names the check framework (buildChecks at src/doctor.ts:857, runChecks at :1120) and one lock-file check, but not a clone-path check, its fix line, or whether it fails. The KB does say doctor exits 1 when a check fails (src/doctor.ts:1251, :1256; src/index.ts:440). | not checked | pending |
| 12 | 6 (knowledge boundary) | README, Cognitive boundary (Explicitly not covered: performance, load and latency figures) | Declined. The KB has no timings, load data or benchmarks for push, so neither the duration nor the slowest step can be given. | not checked | pending |

## KB gaps

- Function names missing for: the env masking function (Q2); the tags print function (Q10); the packages install entry in the manifest reader (Q3, only loadPackageManifest is named); the models listing builder and the personal-profile loader (Q4); the Kiro hookAdapterDir root (Q9).
- Q5: the KB does not state the order of the two index steps, what refreshTeamwikiIndexes does when a step throws, or whether it catches aggregateGlobalGraph errors. Documents 06 and 20 disagree on the index outputs (two files vs three).
- Q6: no statement whether hooks remove is on the dry-run preview list; no hooks-remove dry-run behaviour in section 18.
- Q7: no status value for the reports checkout under its lock; only the learnings-branch busy result is documented.
- Q8: the rule that derives the partition name <name> and the exact file name written by saveLocalConfigForScope are not stated.
- Q11: no doctor check for a missing team-repo clone path; no fix line for it.
- Q12: performance and timing figures are outside the KB by design; the question cannot be answered from it.
- Not read: teamai-cli-Technical-Architecture.md and teamai-cli-Deployment-Architecture.md, which may hold the partition-path rule (Q8) and the Kiro and doctor details.

## Code verification (run 72, by the session that graded it, 2026-12-02)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `listMembers` (`src/members.ts:104`); member files read from `members/` under the roots (`:162-163`); the checkout from `readableReportsWorktree` (`:122`). |
| 2 | PARTIAL | Masking rule right (`src/resources/env.ts:147-151`: under 4 characters gives `****`, else two characters then `****`). The function `maskEnvValue` was not named. |
| 3 | CORRECT | `loadPackageManifest` (`src/pkg/manifest.ts:115`), `pkgInstall` (`src/pkg/commands.ts:216`), message `No packages are declared in teamai.yaml` (`:242-246`), returns without an exit code (exit 0). |
| 4 | PARTIAL | `modelsList` (`src/index.ts:1296`) and the printed listing (`src/models-cmd.ts:382-401`) are right. The listing builder and the personal-profile loader were not named. |
| 5 | PARTIAL | `refreshTeamwikiIndexes` (`src/import-codebase.ts:682`), steps in order (`aggregateGlobalGraph` at :684-685, then `rebuildWikiIndex`), each in its own try/catch that logs a non-blocking warning (`:683-692`). The answer said the throw behaviour is not in the KB; that part was missed. |
| 6 | PARTIAL | `hooks remove` is not in `DRY_RUN_PREVIEW`, so it is refused: `dryRunRefusal` (`src/dry-run-guard.ts:197-219`) returns `teamai hooks remove has no --dry-run preview, nothing was run` (`:193`), and `src/index.ts:156-158` exits 1. The answer gave this path only as conditional and said the KB did not settle it. |
| 7 | INCORRECT | The answer said a reader may refresh or create the checkout while a write holds the lock. The code says otherwise: while the lock is held, `readableReportsWorktree` returns the local copy and does not add or remove it, and the `busy` status returns the directory (`src/utils/reports-branch.ts:100-131`). |
| 8 | PARTIAL | `saveScopeSelection` (`src/scope-selection.ts:15-20`) and the project-scope branch are right. The partition name and the exact file were not stated. |
| 9 | PARTIAL | `kiroHookFile` (`src/kiro-hooks.ts:26-27`) gives `teamai.json`; `injectKiroHooks` returns when `~/.kiro` is missing (`:147-148`). The root decision (`hookAdapterDir`) was not named. |
| 10 | PARTIAL | Message and exit 1 right (`src/tags.ts:63-66`). The printing function is `tagsList` (`src/tags.ts:55`), which the answer did not name. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Tally: CORRECT 2 (Q1, Q3); PARTIAL 7 (Q2, Q4, Q5, Q6, Q8, Q9, Q10); INCORRECT 1 (Q7); NOT_IN_KB 1 (Q11); BOUNDARY_OK 1 (Q12).
E2E accuracy = (2 + 1) / 12 = 25.0% (target at least 80%: NOT met).

KB fixes made after this run: doc 18 (masking function `maskEnvValue`); doc 06 (`refreshTeamwikiIndexes` steps and their non-blocking catches); doc 20 (reports checkout reads under the lock: busy, no add or remove).
