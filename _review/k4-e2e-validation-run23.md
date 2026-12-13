# K4 Step 4 E2E validation, run 23

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Code paths below are relative to the repository root `teamai-cli/`. Answers were drawn from knowledge base documents only, then checked with Grep and Read (read only).

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 (component responsibility) | 17 (sec. 9.3), 19 (roles set), 34 (role-assignments.ts), 38 (distribution) | No code module names who may edit `manifest/members.yaml`; the team's merge-request review does, and `teamai roles set` refuses when `roleAssignment` is set. | `src/roles-cmd.ts:277-281` (refusal), `:197-201` (notice text); `src/dashboard/distribution.ts:25-29` and `:208` (`assertRolesEditable`); `src/role-assignments.ts:13` | CORRECT |
| 2 | Type 1 (component responsibility) | 08 (config table), 14 (retention), 35 (retention.ts), 24 (index) | `parseRetention` in `retention.ts` parses the value; `resolveRetention` (`retention.ts:58`) orders the levels: scope config, `~/.teamai/config.yaml`, team `teamai.yaml`, default. | `src/workflow/retention.ts:19-27` (parse), `:58-59` (delegates to `resolveKeptSetting`); the level order is set in `src/workflow/kept-setting.ts:25-29`, with the machine file skipped for user scope (`:27`). The `retention.ts:4-5` comment states the same order. | PARTIAL: the level order is decided in `kept-setting.ts`, not `retention.ts`. The KB's attribution to `retention.ts` is imprecise, and the user-scope case is omitted. |
| 3 | Type 1 (component responsibility) | 10 (hooks), 18 (hook-dispatch), 21 (module index), 32 (claude-hook-host) | `claudeHookRunsInAnotherHost` in `claude-hook-host.ts` decides the skip. The KB names no module that writes the standalone Copilot hook files. | Skip: `src/claude-hook-host.ts:265`, called at `src/hook-dispatch-cli.ts:494`. Copilot writer, not named in the KB: `src/hooks.ts:2621` (`reconcileCopilotFormat`) | PARTIAL: the first half is correct; the second half is missing from the KB. |
| 4 | Type 2 (call relationships) | 39 (session-flow, scoring.ts section) | `sessionOf` takes the platform from `--source`, then the current session, then the single platform holding captures; otherwise it probes installed platforms and returns `source_required`. | `src/session-flow/scoring.ts:50-69` (`sessionOf`), order at `:56-68` | CORRECT |
| 5 | Type 2 (call relationships) | 18 (remove command, prompts) | `teamai remove` asks `Are you sure? [y/N]` unless `--force`; `askConfirmation` returns false without a TTY; `isInteractive` checks TTY, `CI` and `TEAMAI_NONINTERACTIVE`. | `src/remove.ts:287-291`; `src/utils/prompt.ts:27-31` (`isInteractive`), `:178-184` (`askConfirmation`) | CORRECT |
| 6 | Type 2 (call relationships) | 08 (config and timeout rows), 35 (limits.ts) | The KB names `limits.ts` deadline functions (`ownDeadline`, `runDeadline`) but does not state how the file timeout, `--timeout` and the step timeout combine. | Combination rule, not in the KB: `src/workflow/limits.ts:35-36` (step timeout and file timeout, shorter wins), `:158` (`run.definition.timeout` and `run.timeout`, shorter wins) | NOT_IN_KB |
| 7 | Type 3 (allowed or refused) | 02 (scorer variables), 15 (sec. 7) | A team replacement of `teamai-adoption` may read only `doc.id`, `doc.path` and `doc.file`; a file reading anything else is refused by the scorer sync and not cached. | `src/default-scorers.ts:25` (`VARIABLES`), `:113-127` (`problems`, refuses unoffered reads); `src/scorers/cache.ts:344-347` (`result.invalid`, `continue`) | CORRECT |
| 8 | Type 3 (allowed or refused) | 33 (pushCore), 17 (push refusals) | A failed pull sets `teamRepoStale`, and later reads use the previous pull's data. The KB does not list which push kinds are refused. | Flag set: `src/push.ts:1897`. Refusal set, not in the KB: `src/push.ts:894-900` refuses only new, unflagged placements at the shared root unless `--role` is given | NOT_IN_KB |
| 9 | Type 4 (where data is written) | 42 (tool-copilot), 34 (read-gates) | Teamai writes `~/.copilot/hooks/teamai.json` in user scope; project `.github/hooks/teamai.json` is only read in a trusted folder; Copilot `config.json` is not managed (read for folder trust only). | `packages/tool-copilot/src/definitions.ts:37` (user write), `:39-40` (project reads, `copilot-folder-trust`); `src/locate.ts:425-427` (`workspaceHooksOf` needs the `files` channel, which Copilot hooks do not use, so no project write); `src/locate.ts:926` (`config.json` read as trust store) | CORRECT. The KB infers the `config.json` point from a read-side mention only; no write path was found. |
| 10 | Type 4 (where data is written) | 19 (session push, archive layout), 09 | `session push --scrub` files the session under `sessions/repos/<encoded identity>/<author>/`; a directory outside git goes to `sessions/_unattributed/`. | `src/session-flow/sync.ts:810-817` (`repoDir`), `:974` (author folder); `src/session-flow/session-cmd.ts:375` (`--scrub`) | CORRECT. Minor omission: the author folder also applies under `_unattributed` (`sync.ts:974`). |
| 11 | Type 5 (error reporting) | 17 (sec. 7.2 skill get) | `skill get <name>` prints `Skill not found: <name>` and an `Available:` list on stderr, exit 1. | `src/skill-content.ts:464-468` (`notFound`, `process.exitCode = 1`); stdout only at `:578` | CORRECT |
| 12 | Type 6 (knowledge boundary) | None (README "Explicitly not covered": internals of AI coding tools) | The KB does not cover Copilot CLI's internal hook ordering or deduplication; it is outside the knowledge base. | Not verified against code (boundary question) | BOUNDARY_OK |

## Statistics

- CORRECT: 7/12
- PARTIAL: 2/12 (Q2, Q3)
- INCORRECT: 0/12
- NOT_IN_KB: 2/12 (Q6, Q8)
- BOUNDARY_OK: 1/1 (Q12)
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (CORRECT 7 + BOUNDARY_OK 1) / 12 = 8/12 = 66.7%

## Knowledge base gaps (general)

1. **Level-order attribution conflict.** Documents 08 and 14 say `retention.ts` decides the order of config levels. The code places that order in `kept-setting.ts:25-29`, which document 35 and the document 24 index describe correctly. Documents 08 and 14 should name `kept-setting.ts`, and the user-scope case should be stated.
2. **Copilot hook writer not named.** Documents 10, 18 and 42 describe the Copilot hook paths and the claim logic, but no document names the function that writes the standalone Copilot hook files. Document 18 also cites `hook-dispatch-cli.ts:495` for the skip check, which is at line 494.
3. **Timeout combination absent.** Documents 08 and 35 list the deadline functions and the `timeout` header key but do not state the rule that the shortest applicable limit wins, across the file timeout, `--timeout`, and the step timeout (`limits.ts:35-36`, `:158`).
4. **Push refusal set absent.** Documents 17 and 33 record `teamRepoStale` and the failed refresh, but do not state which pushes are refused while the team repo is stale. The code refuses only new, unflagged placements at the shared root (`push.ts:894-900`).
5. **Archive folder for non-git sessions.** Document 19 gives `sessions/_unattributed/` without the author folder that `sync.ts:974` also applies there.
6. **Read-side inference.** Document 34 mentions Copilot `config.json` only as a read. Whether teamai ever writes it is implied, not stated.
