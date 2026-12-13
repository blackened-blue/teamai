# Verification log: group B (documents 06 to 09)

Code baseline: teamai-cli commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (read only; no repository writes, no CLI runs).
Scope: 06_Codebase_Knowledge_Design.md, 07_Resource_Sync_Design.md, 08_Workflow_Engine_Design.md, 09_Sessions_and_Scoring_Design.md in /Users/blackened-blue/Desktop/codespaces/knowledge/.

Method: every full `path:line` and `path:line-range` citation was resolved against the file at that line (script output, then read in context). Shorthand `:NNN` citations were resolved by hand against the file named earlier in the same row or paragraph. Every named function was grepped for existence. Each [not verified] marker was searched for evidence. The legend sentence in each document's header is not a marker and is not counted.

## Summary table

| Document | Citations checked (full path:line) | SUPPORTED | WRONG-LINE fixed | UNSUPPORTED fixed or removed | [not verified] before | [not verified] after |
|---|---|---|---|---|---|---|
| 06_Codebase_Knowledge_Design.md | 89 (plus shorthand refs checked by hand) | 87 | 2 | 0 citations; 2 claim texts corrected | 2 | 0 |
| 07_Resource_Sync_Design.md | 110 (plus shorthand refs) | 108 | 2 | 0 citations; 1 claim (git fetch location) fixed by re-pointing its two citations | 1 | 0 |
| 08_Workflow_Engine_Design.md | 102 (plus shorthand refs) | 100 | 1 | 1 citation re-pointed | 3 | 2 |
| 09_Sessions_and_Scoring_Design.md | 101 (plus shorthand refs) | 97 | 2 | 2 citations re-pointed; 1 claim clause removed | 4 | 1 |
| Total | 402 | 392 | 7 | 3 citations, 4 claim texts | 10 | 3 |

Remaining [not verified] markers (kept, no evidence found):
- 08, Flow A step 7: "Step internals between steps 4 and 5 [not verified: the driver loop body was not traced end to end]". The leasing call is at src/workflow/drivers/local/local-driver.ts:1336, but the loop body was not traced.
- 08, Skill driver row: internals of skill-driver.ts, skill-runner.ts and tick.ts were not traced (files exist).
- 09, Configuration row `scoring.sessions`: no default found. The nearby comment at src/scorers/settings.ts:214-217 documents the removed TEAMAI_UPVOTE_JUDGE env mapping, not a default, so it does not support the row.

## Changes (old and new text, one line each)

### 06_Codebase_Knowledge_Design.md

1. Old: `Workflow inputs (`workflows/teamai-import-from-repo/WORKFLOW.yaml:11-19`)` | New: `... WORKFLOW.yaml:11-17`) ` (inputs end at line 17; line 19 is the first step id).
2. Old: `finish steps (`WORKFLOW.yaml:26-97`).` | New: `finish steps (`WORKFLOW.yaml:30-92`).` (per-item steps; line 97 is the top-level finish step).
3. Old: `walks the tree and returns `CodeCollectedFile[]`.` | New: `walks the tree and returns `{ manifest, files: CodeCollectedFile[], totalCandidates }`.` (collectCode at code-collector.ts:103 returns an object).
4. Old: `zod, every field optional and caught): `version`, `headSha`, `project`, `repoUrl`, `repoIdentity`, `sourceSubdir`.` | New: `zod, every field optional; a wrong type reads as absent, except `project`): ... `sourceSubdir`, `localRootHash`, `branch`, `lastScan`, `files`, `ingestedMrs`.` (schema at code-collector.ts:44-56; project is z.unknown and is not caught).
5. Old: `| None in the scanned files (...) [not verified: `src/codebase-freshness.ts` not read]. |` | New: `| None in the scanned files (...), nor in `src/codebase-freshness.ts` (grep finds no timer or schedule call). |`
6. Old: `use regex-based extractors [not verified: the individual extractors were not read].` | New: `use regex-based extractors (`src/wiki-engine/code-knowledge/extractors/java.ts:9`, `rust.ts:9`, `scala.ts:36`, `config.ts:13` for TOML, `config.ts:45` for SQL).`

### 07_Resource_Sync_Design.md

7. Old: `git CLI for team repo fetch (`src/pull.ts:156`)` | New: `git CLI for team repo fetch (`src/team-ref.ts:109`)` (pull.ts:156 is a doc comment; the fetch call is at team-ref.ts:109 inside transitionTeamRepo).
8. Old: `and `git` runs the fetch (`src/pull.ts:156`).` | New: `and `git` runs the fetch (`src/team-ref.ts:109`, called from `src/pull.ts:253`).`
9. Old: `- No metrics or alerts are emitted by these modules [not verified: checked by a grep ... returned no hits in these modules].` | New: `- No metrics or alerts are emitted by these modules (grep for `metric` and `telemetry` in the pull, resources and workflow paths returns no hits).` (grep re-run: no hits.)

### 08_Workflow_Engine_Design.md

10. Old: `Default resources `workflows/`, `drivers/`, `runtimes/`, `sandboxes/` (`src/default-workflows.ts:30`)` | New: `... (`src/folder-markers.ts:16`)` (default-workflows.ts:30 is the `teamai-` name prefix constant and does not list these directories; folder-markers.ts:16 lists them).
11. Old: `zod schemas (`src/workflow/runtimes/protocol.ts:46-47`)` | New: `zod schemas (`src/workflow/runtimes/protocol.ts:40-42`)` (46-47 is the error-message text; 40-42 is the safeParse).
12. Old: `- No metrics export is found in `src/workflow/` [not verified: grep ... returned no hits in the workflow path].` | New: `- No metrics export is found in `src/workflow/` (grep for `metric` and `telemetry` returns no hits).`

### 09_Sessions_and_Scoring_Design.md

13. Old: `| `sessions.publish` | [not verified default] | ... | `src/index.ts:883` |` | New: `| `sessions.publish` | `ask` attended, `auto` unattended | ... | `src/session-flow/session-policy.ts:125` |` (index.ts:883 is the workflow start help text; publishDefaults is at session-policy.ts:125).
14. Old: `| Try runs | `workflows/teamai-score.yaml:20`, `:22` |` (store row) | New: `| Try runs | `workflows/teamai-score.yaml:20-21`, `:25` |` (line 22 is the control comment; the store default is at line 25).
15. Old: `| Try runs | `workflows/teamai-score.yaml:23` |` (control row) | New: `| Try runs | `workflows/teamai-score.yaml:22-23`, `:25` |` (the control default is at line 25).
16. Old: `Label store and mark state are per data home [not verified: lock mechanics in `src/scorers/label-store.ts` were not traced];` | New: `Label store and mark state are per data home (label writes hold `scores/labels.lock`, `src/scorers/label-store.ts:117-121`);`
17. Old: `exits 1 only when a judgment, a publish or a run failed (`src/index.ts:1064`).` | New: `exits 1 only when a judgment or a publish failed (`src/score-drain.ts:472-473`).` (hasFailed checks judgment and publish only; index.ts:1064 is option text.)
18. Old: `- No separate metrics export is found in these modules [not verified: grep ... except the copilot shutdown token format].` | New: `- No separate metrics export is found in these modules (grep for `metric` and `telemetry` in `src/session-flow` and `src/scorers` returns no hits).`

## Other checks

- Function and name existence (grep): all named functions exist, including importCmd, ImportFromRepo, runShortcut, extractToStaging, publishStaging, localCheckoutSlug, collectCode, extractCodeFacts, extractForLanguage, publishTeamwikiViaMR, autoPushTeamRepo, autoPushViaMR, refreshTeamwikiIndexes, lockTeamwiki, assertTeamwikiWritable, ImportLearnings.startRules, pull, pullForScope, refreshTeamRepo, getHandler, getAllHandlers, survey, pick, cleanupTombstonedResources, resetWarnOnce, resolveDesiredSkills, resolveDesiredRules, runLocalDriver, withDriverLock, leaseNext, reconcileRun, runPromptStep, launchToolFor, stdioStepRuntime, startDriven, resolveDefaultDriver, drainHere, startScore, startTry, driveByDefault, backgroundScopes, SessionCaptures, scrubSession, textScrubber, LabelStore, readTokenUsage, planBenchmark. No name was changed because none was missing.
- Known issue (base.ts:172): none of documents 06 to 09 repeats the old claim that base.ts:172 writes into tool homes. Document 07 states the correct fact (tombstone in the team clone, `src/resources/base.ts:165-172`) in two places, and both are corrections.
- Known issue (hook-handlers.ts comments): no comment text from hook-handlers.ts was copied into the documents.
- Not changed, verified: document 06 lists `--dry-run` under `import`. It is a global option (src/global-options.ts:7) read at src/import.ts:254. Left as written.
- Language: no Chinese characters in documents 06 to 09 after the edits (grep for CJK ranges: no hits).
- Not checked: src/workflow/runtimes/*.yaml defaults beyond the lines cited; the pull() second parameter name in document 07.
- Out of scope, not edited: /Users/blackened-blue/Desktop/codespaces/knowledge/_review/k1-architecture-map.md still says tool homes are written via `src/resources/base.ts:172` at line 145. Line 278 and line 304 of the same map already carry the correction. The map needs its own fix.
