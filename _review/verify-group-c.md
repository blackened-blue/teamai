# Verification log: Group C (documents 10-13)

Code baseline: teamai-cli at 56fabd9e8e7493efc140133ed095131e6ef26f8f. Read and grep only; no repository file was changed and no teamai command was run.

Counts are distinct `path:line` citations found by a regex extractor, after removing extractor artifacts (bare line numbers attributed to the wrong file, and a path that was really a different file). Totals are approximate to within a few citations because the extractor merges repeated citations. Each WRONG-LINE or UNSUPPORTED item was checked by hand.

## Summary table

| Document | Citations checked | SUPPORTED | WRONG-LINE fixed | UNSUPPORTED fixed or removed | [not verified] before | [not verified] after |
|---|---:|---:|---:|---:|---:|---:|
| 10_Hooks_Design.md | ~97 | ~91 | 6 (9 occurrences) | 0 | 2 | 1 |
| 11_Dev_and_Verification_Design.md | ~34 | ~29 | 3 (4 occurrences) | 2 | 3 | 0 |
| 12_Dashboard_Design.md | ~65 | ~63 | 2 | 0 | 2 | 1 |
| 13_CLI_Core_Design.md | ~105 | ~102 | 2 (3 occurrences) | 1 | 5 | 2 |
| **Total** | **~301** | **~285** | **13** | **3** | **12** | **4** |

[not verified] markers still standing:
- 10_Hooks_Design.md line 204: complete uninstall ordering in `src/uninstall.ts` was not traced beyond the imports.
- 12_Dashboard_Design.md line 78: full response field lists of `src/dashboard/*.ts` were not traced.
- 13_CLI_Core_Design.md line 146: group counts were not checked against commander at runtime (this review was read-only, so the runtime check was not run).
- 13_CLI_Core_Design.md line 176: where `init` installs hooks was not located (only its reconcile removal calls were found).

## Known-issue checks

- Route count (Dashboard): 24 API routes confirmed. `src/dashboard.ts` has 17 exact `/api/*` paths (workspaces, sessions, outcomes, trends, tokens, session-sharing, member-settings, resources/rules, resources/layered, resources/skills, resources/skills/detail, resources/skills/exclusions, scorers, self-improvement, benchmarks, context, kb-summary), 4 under `/api/distribution` (GET plus POST `/preview`, `/roles`, `/projects`), and 3 under `/api/workflows` (`''`, `/run`, `/respond`). The API table has 24 rows, and the non-API routes (`/`, `/events`, `/kb-report`) are not counted.
- Port option (Dashboard): `-p, --port` is defined at `src/index.ts:1453` (default `String(3721)`), the default constant is `src/types.ts:2467`, and it is parsed at `src/index.ts:1456`. The document cites these correctly.
- Command count (CLI): 164 `.command(` registrations in `src/index.ts` confirmed. Walking each statement chain gives 44 on the root program (23 leaves and 21 group heads) and 120 nested. There are 10 hidden registrations. Every group count in the document (skill, members, roles, projects, tags, source, script, env, workflow, self-improvement, benchmark, score, hooks, mcp, webhook, models, session, recall, maintenance, import, codebase, ci) matches. The document's 44/120 split is correct. One error was fixed: `enable` and `disable` were listed as root commands, but they are `recall` subcommands (`src/index.ts:1628`, `:1637`).
- Hook handler table (Hooks): 44 rows confirmed, and the per-event counts (session-start 11, instructions 2, session-end 4, stop 8, subagent-start 2, subagent-stop 1, post-tool-use 6, prompt-submit 6, post-checkout 2, post-merge 1, post-rewrite 1) match `src/hook-handlers.ts`.
- Stale comment (Hooks): `SUBAGENT_STOP_TOOLS` exists only as a comment at `src/hook-handlers.ts:1411`. It is not a symbol in `src/`, `scripts/`, `packages/` or `oxlint-plugin-teamai/`. The document does not copy the claim.
- Identifier check: all 301 backticked camelCase or snake_case identifiers in the four documents were grepped in `src/`, `scripts/`, `oxlint-plugin-teamai/` and `packages/`. All were found. None of the function names needed fixing.

## Changes (old -> new, one line each)

### 10_Hooks_Design.md

1. Line 17, Data flow: `each HookHandler.execute() (src/hook-dispatch.ts:38-44)` -> `(src/hook-dispatch.ts:38-47)`; `execute` is declared at line 47.
2. Line 19, Scheduled tasks: `[not verified] for src/hooks.ts, which was grepped for setInterval only in the hook-named files` -> `grep for setInterval in src/hook*.ts, src/hooks.ts, src/resources/hooks.ts and src/builtin-hooks.ts finds nothing`.
3. Line 88, BR-03: `(src/hook-dispatch-cli.ts:484-485; fast path src/hook-fast-path.ts:101-103)` -> `(src/hook-dispatch-cli.ts:484-486; fast path src/hook-fast-path.ts:101-104)`; the launcher check is at 486 and the env read at 101-104.
4. Line 93, BR-08: `(src/hook-dispatch.ts:44)` -> `(src/hook-dispatch.ts:47)`; line 44 is a doc comment.
5. Line 159, TypeScript interfaces: `(src/hook-dispatch.ts:38-44)` -> `(src/hook-dispatch.ts:38-47)`.
6. Line 233, Troubleshooting 3: `(src/hook-dispatch-cli.ts:484-485; src/hook-fast-path.ts:101-103)` -> `(src/hook-dispatch-cli.ts:484-486; src/hook-fast-path.ts:101-104)`.
7. Line 235, Troubleshooting 5: `(src/hook-fast-path.ts:91, matcher check)` -> `(src/hook-fast-path.ts:107, matcher check)`; line 91 is the function signature, and the TodoWrite check is at 107.
8. Line 236, Troubleshooting 6: `(src/hook-handlers.ts:1476-1479)` -> `(src/hook-handlers.ts:1480-1482)`; 1476-1479 is the no-config filter, and the gitOnly/HTTP filter is at 1480-1482.

### 11_Dev_and_Verification_Design.md

9. Line 75, Data model: `runId at world.ts:362-364` -> `runId at world.ts:363`; the runId is generated at 363, and 362 is the Windows guard.
10. Line 79, Data model: `[not verified] home, project and tmp layout: worldFiles() (world.ts:132) and worldTmpDir() (world.ts:240) were not read in full` -> `home, pkg, install, project and logs are made under the world directory (scripts/verify/world.ts:410); the tmp dir is /tmp/teamai-verify-<runId>, named by worldTmpDir() (world.ts:240, :366), outside the world directory`.
11. Line 81, Data model: `Ledger files are kept by cleanup; their path is [not verified].` -> `Ledger files are kept by cleanup (scripts/verify/verify.ts:76); their path is <world dir>/LEDGER-<n>.md (scripts/verify/ledger.ts:824).`
12. Architecture table, check-docs row: `check-docs.ts:11`, `:14` (`--write`) -> `check-docs.ts:11`, `:20` (`--write`); line 14 only declares the flag variable.
13. Architecture table, vitest.e2e/windows row: `vitest.windows.config.ts:4-6` -> `vitest.windows.config.ts:3-7`; the WINDOWS_TESTS import is at 3 and its use at 7.
14. BR-09: `vitest.windows.config.ts:4-6` -> `vitest.windows.config.ts:3-7`.
15. CF-03, Test env scrub (UNSUPPORTED, corrected): `CLAUDE_CONFIG_DIR, CODEX_HOME, CURSOR_DATA_DIR, CURSOR_CONFIG_DIR, TEAMAI_* set to seeded-by-vitest-config` -> `CLAUDE_CONFIG_DIR, CODEX_HOME, CURSOR_DATA_DIR, CURSOR_CONFIG_DIR set to seeded-by-vitest-config; TEAMAI_WORKFLOW_ATTEMPT, TEAMAI_LAUNCHED_BY likewise` (TEAMAI_MODE is `unattended`, not seeded).
16. CF-03 anchor: `vitest.config.ts:18` -> `vitest.config.ts:15`, `:18`.
17. Troubleshooting 8 (UNSUPPORTED, corrected): `Anchor and search-anchor comments are checked by scripts/doc-checks/anchors.ts ... [not verified] the exact anchor rules` -> `A Markdown #fragment link to a .md file must match a heading or an explicit id in that file; scripts/doc-checks/anchors.ts:141-146 reports the rest`. The module does not read search-anchor comments.

### 12_Dashboard_Design.md

18. Tech stack, WRONG-LINE: `SkillExclusionRequestSchema at src/dashboard.ts:42` -> `src/dashboard.ts:43`; line 42 is its doc comment.
19. Tech stack, WRONG-LINE: `(src/dashboard-html.ts:7, "no CDN, framework, or build-time asset copying")` -> `(src/dashboard-html.ts:6, ...)`; the quoted comment is on line 6.
20. API-14, [not verified]: `handleWorkflows (route '') [not verified: the run-list function at :332-348 was not traced; listReportedRuns ...]` -> `handleWorkflows (route '') -> listLocalRuns (dashboard/workflow-runs.ts:364), reportedHistory (dashboard.ts:294), judgingHealth (dashboard/judging-health.ts:116); the reported path refreshes through listReportedRuns (:278-280)`.

### 13_CLI_Core_Design.md

21. Command groups table, root direct row (UNSUPPORTED, corrected): `contribute (:1599), enable/disable (:1628, :1637), review [id] (:2159)` -> `contribute (:1599), review [id] (:2159)`; `enable` and `disable` are `recall` subcommands (`recallCmd` chain at `src/index.ts:1628`, `:1637`).
22. Group intro, [not verified]: `The group heads and counts are approximate until checked against commander at runtime [not verified].` -> `Re-checked by walking each statement chain in src/index.ts: every .command( belongs to exactly one head.`
23. Line 88, Other modules: `(src/session-flow/register-gate.ts:9-16, ...)` -> `(src/session-flow/register-gate.ts:6-8, ...)`; the gate function is at lines 2-8.
24. Mutual exclusion, [not verified]: `[not verified] for locking across two concurrent teamai processes; the migration module src/migrate.ts was not read.` -> `Concurrent migrations contend on acquireLock (src/migrate.ts:440), then the queue lock (:450).`
25. Flow D step 1, WRONG-LINE: `the action calls workflowStart (src/workflow-commands.ts:505, called at :897)` -> `... called at src/index.ts:897)`; line 897 of workflow-commands.ts is a different statement.
26. Flow C step 3, [not verified] partly resolved: `... [not verified] the clone function it calls and the hook installation from init; the map's trace was not re-read.` -> `... the clone is provider.cloneRepo (src/init.ts:2466). [not verified] where init installs hooks; its reconcileHooks calls (:391, :436) remove them.`
27. Flow D step 4, [not verified]: `[not verified] the link from startDriven to withPassScoring; the map traced it by grep only.` -> `startDriven reaches it through driveHere (src/workflow-commands.ts:748).`
28. Troubleshooting 3, WRONG-LINE: `(src/session-flow/register-gate.ts:9-16, src/index.ts:1413-1416)` -> `(src/session-flow/register-gate.ts:6-8, src/index.ts:1413-1416)`.

## Items reviewed and left unchanged

- Hooks, IF-02 claim that `instructions` is requested by Pi, OMP and Hermes: supported by the comment at `src/hook-handlers.ts:1370`.
- Hooks, IF-05 claim that subagent-start is Codex-only: supported by the comment at `src/hook-handlers.ts:1403`.
- Hooks, `src/hook-handlers.ts:1411` stale comment: left as written, since the document already marks it as stale.
- Dev, `oxlint-plugin-teamai` rule counts: 44 explicit rules in the plugin registry (`index.js:58-104`), 18 anti-slop rules, 62 `teamai/*` keys in `.oxlintrc.json`, consistent with the document.
- Dev, 1,319 test files and 6,299 lines in `scripts/verify/*.ts`: both confirmed.
- Dashboard, 34 files and 7,929 lines in `src/dashboard/*.ts`: confirmed.
- CLI, 216 top-level `src/*.ts` modules: confirmed.
