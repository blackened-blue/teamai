# E2E validation, run 43 (Phase K4 Step 4)

Baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Questions: `_review/k4-questions-run43.md`. Step A answered from the knowledge base only; Step B checked each claim in the code with Grep and Read (read only). Question 12 was not checked in code (boundary question).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 40 (marks.ts section), 53 (Round 9), 28 | Four lapses close a mark (MARK_LAPSES = 4); a lapse is not defined in the KB. | `src/scorers/marks.ts:19` (MARK_LAPSES = 4), `:18` comment; lapse counted when the launching run ends with the mark open (`:36-37`, `:70`); `:306-308` startsAgain. | PARTIAL: count and constant correct; what counts as a lapse (`marks.ts:36-37`, `:70`, `:254-268`) is not in the KB. |
| 2 | 1 (component responsibility) | 65 (section 3), 51 (Round 7), 09 | With empty scorers only the publish step runs; a failed score step does not unpublish (score has continue_on_failure). | `workflows/teamai-share-session.yaml:9` (publish gated by inputs.publish), `:15` (score gated by length(scorers) > 0), `:21` (continue_on_failure: true). | CORRECT |
| 3 | 1 (component responsibility) | 12 (NA-02, Flow), 20 (route table) | `/events` first sends the current session list; the KB does not say what is dropped on disconnect. | `src/dashboard.ts:917` (preamble), `:925` (initial data frame), `:930-933` (on close, client removed from `clients` and `clientScopes`). | PARTIAL: first send correct; disconnect cleanup (`dashboard.ts:930-933`) is not in the KB (NOT_IN_KB for that half). |
| 4 | 2 (call relationships) | 20 (section 5, import --from-mr), 13 (BR/CF notes), 32 (default-driver.ts) | `ImportFromMr.start` calls `runShortcut` for teamai-import-from-mr; the run uses the configured `workflows.driver`, local when unset. | `src/import.ts:232-242`; `src/import-from-mr.ts:406`, `:420-423` (runShortcut, workflow id at `:21`); `src/workflow-commands.ts:925` (driveByDefault for a shortcut outside a step); `src/default-driver.ts:39` (local fallback). | CORRECT (KB gap: doc 08 says the default driver is not used by shortcuts; see gaps). |
| 5 | 2 (call relationships) | 15 (section 4, exclude), 17 (command table, reset list) | `saveExcludeScopeConfig` resets `state.lastPullRev` to null so the next pull is a full sync that applies the change. | `src/exclude.ts:25-33` (reset); `src/pull.ts:2328-2332` (unchanged-revision fast path gated by lastPullRev). | CORRECT |
| 6 | 2 (call relationships) | 65 (section 3), 51 (line 130) | The score step is a `workflow:` step that runs `teamai-score` on subject `session:<source>:<session>`. | `workflows/teamai-share-session.yaml:15-17`; `workflows/teamai-score.yaml` exists. | CORRECT |
| 7 | 3 (allowed or refused) | 50 (Round 6, deliver pr), 35 (worktree.ts and pr-delivery.ts sections) | Delivery refuses protected paths (AGENTS.md or CLAUDE.md at any depth, CI and hook paths), so no PR is opened; the work stays in the run worktree under `.teamai/workflow-worktrees/`. | `src/workflow/pr-delivery.ts:116-127` (refusal), `:338-342` (protected_path); `src/workflow/worktree.ts:45-62` (lists), `:601` (worktree path). The message at `pr-delivery.ts:341` says the work is kept on origin in the branch. | PARTIAL: refusal correct; the KB omits that the branch is kept on origin (`pr-delivery.ts:341`). |
| 8 | 3 (allowed or refused) | 17 (init --scope, refusals table) | No. init refuses with "Cannot use the workspace scope in your home directory (paths would collide with user scope)..." and exits 1. | `src/init.ts:739-743` (refusal text), `:2134-2137` (log.error, exit 1); `src/init.ts:727-731` (resolveInitScope). | CORRECT |
| 9 | 4 (where data is written) | 20 (contribute section 3.1, writes) | One active namespace: `learnings/<ns>/<file>`; several with no `--namespace`: shared root `learnings/<file>`. | `src/contribute.ts:45-57` (resolveLearningsSubdir), `:416` (learningsSubdir from ownNamespaces), `:423` (relPath). | CORRECT |
| 10 | 4 (where data is written) | 20 (section 5.3, deep-enrich writes), 32 (deep-enrich.ts section) | `teamwiki/evidence/code/<project>/docs/`, with component docs as `<slug>.md` and `architecture.md`. | `src/deep-enrich.ts:1106-1108` (evidenceDirOf), `:1217` (docsDir), `:631` (`${slug}.md`), `:651` (architecture.md). | CORRECT |
| 11 | 5 (error or failure) | 18 (section `teamai doctor`, exit codes), 32 (doctor.ts entries) | Exit code 1 when a check fails; the decision is the `allPassed` flag at doctor.ts:1251 and :1256; the KB does not name the function. | `src/doctor.ts:1250-1256` (allPassed from runChecks results and package report); `src/doctor.ts:1187` (`doctor()` returns boolean); `src/index.ts:438-440` (`process.exitCode = 1`). | PARTIAL: exit code and lines correct; the function that computes the result (`doctor()`, `doctor.ts:1187`) is not named in the KB. |
| 12 | 6 (knowledge boundary) | README (boundary, "Explicitly not covered"), 06 (tree-sitter use) | Declined: the KB does not cover web-tree-sitter internals; it records only how teamai calls the parser. | Not checked in code (boundary question). | BOUNDARY_OK |

## Statistics

- CORRECT: 7/12 (Q2, Q4, Q5, Q6, Q8, Q9, Q10)
- PARTIAL: 4/12 (Q1, Q3, Q7, Q11)
- INCORRECT: 0/12
- NOT_IN_KB: 0/12 (Q1 and Q3 each have one part that is not in the KB; they are scored PARTIAL)
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT 7 + BOUNDARY_OK 1) / 12 = 8/12 = 66.7%

## Knowledge base gaps (general)

1. **Workflow Engine (doc 08, driver table, "Default driver" row).** It says the default driver is read only by score, drain and finished-session hook runs, and that `workflow start` never reads it. Feature shortcuts that call `runShortcut` (for example `teamai import --from-mr`) also read `workflows.driver` (code: `src/workflow-commands.ts:925`). Doc 13 states this correctly, so the two documents disagree.
2. **Scorers (docs 40, 53, 28).** The mark lapse limit is recorded, but the event that counts as a lapse and the uncounted-lapse rule inside the 14-day window are not (code: `src/scorers/marks.ts:36-37`, `:254-268`).
3. **Dashboard (docs 12, 20).** The `/events` stream is described only for its first send. Cleanup when a browser disconnects (`src/dashboard.ts:930-933`) is missing.
4. **Workflow Core (doc 35, pr-delivery section).** It lists the failure code but not the outcome. The code says the work is kept on origin in the run's branch (`src/workflow/pr-delivery.ts:341`), which the KB does not record.
5. **Machine and Hooks (doc 18, `doctor` section).** It cites the exit lines (`src/doctor.ts:1251`, `:1256`) but does not name the function that returns the result (`doctor()`, `src/doctor.ts:1187`).
6. **Deep branches (doc 65, section 3).** It marks the `teamai-score` inputs as [not verified] because the file was not read. The file `workflows/teamai-score.yaml` exists and could be read to close the gap.
