# not verified marker log: docs 19 and 20

Code read at teamai-cli commit `56fabd9e8e7493efc140133ed095131e6ef26f8f` (working tree was clean). Read only: no repository file changed, no command run against `~/.teamai` or the team repo. Edits were made only to the two documents.

## Counts

| | Doc 19 | Doc 20 | Total |
|---|---|---|---|
| Markers before | 14 | 31 | 45 |
| Markers resolved | 8 | 22 | 30 |
| Markers still open | 6 | 9 | 15 |

The legend lines that name the marker (doc 19 line 26, doc 20 line 25) are not markers and are unchanged.

Still open, by kind: 8 narrowed (a part is resolved, the rest is kept as a marker with its note), 7 with no progress.

## Corrections made while resolving

- Doc 19 item 4 (`--inputs`): the claim said `invalid_inputs` comes from `parseInputsFlag`. Code: `parseInputsFlag` returns only `invalid_json` (`src/workflow/drivers/skill/skill-driver.ts:309-317`). `invalid_inputs` comes from admission.
- Doc 19 `benchmark try` writes: "scratch checkout of the suite repo at the starting commit" replaced. Code: a temporary commit cache under `os.tmpdir()` (`src/benchmark/start.ts:689`, removed at `:708`); the task's commits are read from the checkout or that cache (`:706`, `:716`).
- Doc 20 negative feedback (votes): the claim said it writes the team reports votes dir. Code: it writes the same local votes file (`src/votes.ts:942`); the team reports votes dir is only read (`:902-913`).
- Doc 20 reports checkout refresh: scorer refresh is at `src/dashboard.ts:401` (scorer readers at `src/dashboard/scorers.ts:377-380`), not `:378-379`.

## Resolved markers

Doc 19 (8)

1. Line 50, `benchmark try` (scratch clone): temporary commit cache under `os.tmpdir()`, removed after. Read: `src/benchmark/start.ts:689`, `:708`.
2. Line 51, `benchmark plan` (commit cache): `<data home>/benchmarks/objects/<sha256(repo)[:16]>.git`. Read: `src/workflow/place/clone.ts:131-132`; `src/benchmark/start.ts:632`.
3. Line 113, models switch (agent settings files): per-agent paths. Read: `src/models/switch.ts:133`, `:137`, `:145`, `:160`, `:182`, `:187`, `:192`, `:215`, `:217` (via `agentSettingsPath` `:195` and `ownSettingsPath` `:204`).
4. Line 142, `--inputs` refusal: `invalid_json`, message `Could not parse --inputs as JSON` (corrected, see above). Read: `src/workflow/drivers/skill/skill-driver.ts:309-317`, `:315`; `src/workflow-commands.ts:626-632`.
5. Line 304, `benchmark try` path: temporary cache path (same as item 1, corrected wording). Read: `src/benchmark/start.ts:689`, `:706`, `:708`, `:716`.
6. Line 360, `label` error texts: refusal codes `busy`, `evidence_unreadable`, `hand_label_refused`, `stage_record_missing`, `label_invalid`. Read: `src/scorers/score-labels.ts:290`, `:318`, `:320`, `:327`, `:336`, `:363`, `:365`, `:368`, `:389`.
7. Line 404, `session push` archive layout: `sessions/repos/<encoded identity>/<author>/`, `_index.json` per repo, `sessions/_unattributed/` without identity. Read: `src/session-flow/sync.ts:810-817`; header `:7-22`; `_index.json` `:312-314`.
8. Line 421, `--idle` default: `idle: 6h` from `workflows/teamai-finished-sessions/params.yaml:1`, read by `SessionCaptures.finishedAfter`. Read: `src/session-flow/captures.ts:57-58`; `src/session-flow/finished-sessions.ts:223`, `:358`.

Doc 20 (22)

1. Line 104, `/api/self-improvement` responses: 405, 200 without config, 200 with view, 500. Read: `src/dashboard.ts:431`, `:436-437`, `:448`, `:451`.
2. Line 122, distribution roles/projects saver: `saveRoles`/`saveProjects` then `saveScopeSelection`. Read: `src/dashboard.ts:252-253`; `src/dashboard/distribution.ts:231-242`; `src/scope-selection.ts:15-27`.
3. Line 123, skill exclusion saver: `setSkillExclusion`, saved to project or user local config. Read: `src/dashboard.ts:886`; `src/dashboard/resources-skills.ts:240`, `:299-302`.
4. Line 124, workflow answer: `answerFromDashboard` to `respondToHitl`, saves run when changed. Read: `src/dashboard.ts:362-363`; `src/dashboard/workflow-runs.ts:608`; `src/workflow/run-controls.ts:217`, `:49-63`.
5. Line 125, reports checkout refresh from origin (git): `readableReportsWorktree` to `refreshImpl` to `syncWorktree` to `git fetch origin`. Read: `src/dashboard.ts:45`, `:276-281`, `:401`, `:478`; `src/dashboard/scorers.ts:377-380`; `src/utils/reports-branch.ts:105-116`; `src/utils/branch-worktree.ts:178-179`, `:1366`, `:1477`.
6. Line 182, `.gitignore` self-heal body: `migrateSelfModeGitignore` adds entries and writes atomically. Read: `src/contribute.ts:440-443`; `src/init.ts:1369`, `:1424-1442`, `:1438-1439`.
7. Line 185, search index path: `<data home>/workspaces/<id>/search-index.json` or `<data home>/search-index.json`. Read: `src/types.ts:3894-3904`; `src/contribute.ts:68`, `:473`, `:488`.
8. Line 192, `learningsBranch.update` locks and remnant move: busy on branch lock, fetch before write, sync lock in publish, remnant move under lock, `related:` warnings only. Read: `src/utils/learnings-publish.ts:78-79`, `:96`, `:219`, `:605`; `src/utils/branch-worktree.ts:1057-1060`, `:1069`, `:1075`; `src/contribute.ts:425-427`.
9. Line 202, `--depth` effect: `route` loads `router.md` only; `context` allow-list; `lookup` alone uses graph and 20000-token budget. Read: `src/recall.ts:1343`; `src/code-knowledge-recall.ts:362-364`, `:552`, `:647-649`, `:685`, `:691-697`, `:708`.
10. Line 236, relation/freshness helpers, index save path, votes debug log: `buildRelationContexts` and `annotateCodebaseSourceFreshness`; `loadOrBuildScopeIndex` builds and saves unless dry run; busy votes logged at debug. Read: `src/recall.ts:451`, `:856-861`, `:936`, `:947`, `:1054-1058`, `:1507`, `:1522`.
11. Line 259, negative feedback write target (corrected, see above). Read: `src/votes.ts:883`, `:902-913`, `:942`.
12. Line 269, maintenance publish path: `publishLearningsMaintenance` to `commitMaintenance` to `commitAndPush`. Read: `src/index.ts:2692`; `src/utils/learnings-publish.ts:384`, `:466`, `:538`, `:554`, `:583`.
13. Line 284, promotion PR: entry written, committed with category body, pushed to `teamai/push/...`, PR opened with that body. Read: `src/maintenance/promote.ts:181`, `:244`; `src/maintenance/promotion-publish.ts:75-76`, `:83`, `:86`, `:90`, `:101`; `src/utils/git.ts:1700-1711`.
14. Line 327, team repo push on `--dir` import: `autoPushTeamRepo` pushes directly, throws with git's reason. Read: `src/import-from-repo.ts:500-501`; `src/utils/git.ts:1054-1071`.
15. Line 343, MR branch name: `teamai/push/<username>/<timestamp>`, unused name chosen. Read: `src/utils/git.ts:1084`, `:1093`, `:1700`, `:1705-1711`, `:1719`.
16. Line 369, teamwiki update and MR push on `--from-mr`: `updateTeamwiki` then `autoPushViaMR`. Read: `src/import-from-mr.ts:290`, `:350-357`.
17. Line 389, `--from-org` and `--max-repos`: option and default 200. Read: `src/index.ts:1687-1688`; `src/import.ts:103-130`.
18. Line 433, lint-resource-graph internal reads: read-only (dry run default, index load, in-memory relations; no write call in the file). Read: `src/lint-resource-graph.ts:174`, `:211-212`, `:260`, `:279`, `:285`; grep for write calls found none.
19. Line 450, `assertWithinRoot` message: default `path traversal detected: "<candidate>" is outside "<root>"`. Read: `src/utils/path-safety.ts:42-47`; `src/deep-enrich.ts:1119`.
20. Line 453, `deep-enrich-plan` exit 65 with no component: returns nothing, verb calls `rejectVerbInput`. Read: `src/deep-enrich.ts:1156-1159`; `src/index.ts:1979-1981`, `:2006`; `src/workflow/protocol.ts:1099`.
21. Line 513, `ask-en`/`ask-zh` prompt text: the `draft.en.md`/`draft.zh.md` file, resolved as the step prompt. Read: `workflows/teamai-import-from-mr/draft.en.md` (head); `src/workflow/cache.ts:1247`.
22. Line 525, `--mode` values: unknown values pass through and run both `comment` and `write` steps. Read: `src/ci/extract-mr.ts:391`, `:409`; `workflows/teamai-ci-extract-mr.yaml:34`, `:45`.

## Still open

Doc 19
- Line 212, local driver output lines: `runLocalDriver` (`src/workflow/drivers/local/local-driver.ts:491`) only wraps `withDriverLock`. The lines are logged at many sites (e.g. `:151`, `:165`, `:1728`); not enumerated.
- Line 288, benchmark gates: gate conditions resolved (`workflows/teamai-benchmark.yaml:51-78`). How `benchmark report` sets `unchecked`, `unmeasured`, `regression` (`src/benchmark/report.ts`) not traced.
- Line 295, `benchmark plan` frozen plan: cache path resolved; where the plan from `freezeSuite` (`src/benchmark/start.ts:85-89`) is stored not traced.
- Line 311, `benchmark plan` writes: same open item as line 295.
- Line 454, `session migrate` flow: not traced beyond the cited lines in `src/session-flow/session-migrate-cmd.ts`.
- Line 460, `session migrate` adapter paths: searched `session-migrate-cmd.ts` (capability check `:159`, `saveSession` `:573`) and `migrate.ts` (`writeSession` only in a comment `:176`). The adapter write was not located.

Doc 20
- Line 271, maintenance step verbs: registrations and delegation read (`src/index.ts:2396-2441`); `DraftLearningUpdates` bodies in `src/maintenance/` not traced.
- Line 286, promote verbs: `promote-publish` and the mark path read in part; `PromoteLearning.mark` and the `promote-category` body not traced.
- Line 377, import-local step verbs: registrations and signatures read (`src/import-local.ts:171-280`); bodies not traced.
- Line 381, iwiki step verbs: registrations and `ImportFromIwiki.fetch`/`publish` call sites read (`src/import-iwiki.ts:97`, `:167`); `write-sections` and method bodies not traced.
- Line 391, `--from-iwiki`: dispatch read (`src/import.ts:219-231`); `ImportFromIwiki.start` in `src/import-iwiki.ts` not traced.
- Line 458, codebase enrich verbs: registrations and calls read (`src/index.ts:2112-2154`); bodies in `src/enrich-with-ai.ts` not traced.
- Line 464, deep-enrich AI prompts, reply parsing, G-doc builders, `writeQualityReports`: not opened in this pass.
- Line 501, individual `--branch` checks and `patchManagedSection`: not opened in this pass.
- Line 561, Not verified item 1 (scope note): remains true until the items above are resolved.

## Note for maintainers (not a marker)

Doc 20 line 525: a CI run with an unknown `--mode` value (for example `foo`) passes validation (only `write` and `both` check `--team-repo`, `src/ci/extract-mr.ts:391`) and starts both the comment and the write steps of `teamai-ci-extract-mr`. This follows from reading the workflow conditions; it was not run.
