# 65 Deep Branches, Round 21
<!-- search-anchor: Deep Branches, Round 21, src/bootstrap.ts, src/workflow/parse.ts, src/pull.ts, src/benchmark/trial.ts, src/hooks-cmd.ts, src/codebase-cmd.ts, src/workflow/place/clone.ts, src/benchmark/start.ts, workflows/teamai-share-session.yaml, src/resources/delivered-copies.ts, dryRun, readFileSafe, describeMembersFile, describeMembersLink, startDeepEnrich, SelfModeMarkerSchema, parseYaml, graphDiagnostics, teamai-score, autoDetectInit, trustCodexForScope, reportCodexTrust -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: self-mode marker reader, needs-only cycle diagnostic, share-session score hop, Codex trust dry-run guard, kept-copy dry-run output, benchmark evidence, startDeepEnrich line |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f, read-only. Paths are relative to the teamai-cli repo root unless marked `knowledge/`. Every `file:line` below was Read unless the text says "grep only". Items not traced say what search was made.

## 1. readSelfModeMarker return values

**Rule.** The function returns a marker object only when `.teamai/teamai.yaml` passes `SelfModeMarkerSchema`, which requires `mode` to be the literal `'self'` (src/bootstrap.ts:37-38). Every other case returns null.

**Returns.**
- `null` when the file is absent or empty: `readFileSafe` gives no content, so `if (!content) return null;` (src/bootstrap.ts:52).
- `null` on a YAML parse error: `parseYaml` throws inside the `try` (src/bootstrap.ts:55), the `catch` swallows it (src/bootstrap.ts:60-62), and the function reaches `return null` (src/bootstrap.ts:64).
- `null` for a non-self checkout (file present, `mode` not `self`, or YAML that is not an object): `safeParse(...).data` is undefined, so `if (marker)` (src/bootstrap.ts:57) is false and the function reaches `return null` (src/bootstrap.ts:64). No message is logged.
- `{ repo, provider }` when the schema passes (src/bootstrap.ts:58). `repo` and `provider` use `.catch(undefined)` (src/bootstrap.ts:39-40), so a non-string value becomes undefined and does not invalidate the marker.

**Result.** A parse error and a non-self checkout return the same `null`, so the caller cannot tell them apart. The doc comment at src/bootstrap.ts:44-46 ("Returns null otherwise") matches this.

**Not verified.** `readFileSafe` (`src/utils/fs.ts:198-204`) returns null on any read error. Its caller at `src/bootstrap.ts:92` gets null and returns `skip` (`:94`).

## 2. needs-only cycle diagnostic (graphDiagnostics)

**Rule.** `graphDiagnostics` works only on the `needs` lists. Its edges are `step.needs` (src/workflow/parse.ts:2222, 2239); no other field creates an edge.

**Two checks.**
- Unknown need: a `needs` entry that names no step produces `step "<id>" needs "<need>", which is not a step in this workflow`, located at the step (src/workflow/parse.ts:2222-2225).
- Cycle: a depth-first search over the `needs` edges (src/workflow/parse.ts:2231-2248). A need still `open` on the current path is a back edge, and the cycle is the path slice starting at that need (src/workflow/parse.ts:2240). A need that names no step is skipped by the search (`byId.has(need)`, src/workflow/parse.ts:2241).

**Message and location.** Each back edge yields one cycle entry (src/workflow/parse.ts:2240), reported at its earliest-declared step (order map at src/workflow/parse.ts:2230; sort at 2250-2253). The cycle is rotated to start at that step (src/workflow/parse.ts:2254). The message is `step "<id>" is in a needs cycle: a -> b -> a` (src/workflow/parse.ts:2258).

**When it fires.** On every parse. The call at src/workflow/parse.ts:1154 is outside the deferred `checks` queue (the queue is built at src/workflow/parse.ts:1150-1151 and run at 1153 only when `checks` is falsy). A step whose `needs` includes its own id gives the one-step cycle `a -> a`, derived from src/workflow/parse.ts:2240 and 2258.

**Not verified.** How `graph` and `GraphNode.needs` are built: only an explicit `needs:` list is pushed into the graph (`src/workflow/parse.ts:521-523`), so the claim that only explicit `needs:` values feed the graph rests on the usage at src/workflow/parse.ts:2222 and 2239.

## 3. share-session to teamai-score hop

**Rule.** The step `score` in workflows/teamai-share-session.yaml runs only when at least one scorer is named.

**Step.**
- `id: score` (workflows/teamai-share-session.yaml:13) with `needs: []` (line 14), so it has no ordering dependency on the `publish` step (lines 8-12).
- `if: length(inputs.scorers) > 0` (line 15).
- `workflow: teamai-score` (line 16). This is a `workflow:` step that runs the teamai-score workflow, not a command.
- `with` (line 17): `subject` = `session:{{ inputs.source }}:{{ inputs.session }}`; `scorers` = `{{ inputs.scorers }}`; `label` = `""`; `batch` = `false`; `demand` = `{{ inputs.demand }}`.
- `timeout: 30m` (line 20) and `continue_on_failure: true` (line 21). A failed score does not fail the share run.
- Comment at lines 18-19: a judge no driver here can take holds the step for the timeout; the session stays published, and `--drain` restarts the lapse as a teamai-score run of its own.

**Not verified.** The inputs `teamai-score` takes are in `workflows/teamai-score.yaml` (`subject`, `scorers`, `label`, `batch`, `demand`, `files`); the `session:` subject form is `session:<source>:<sessionId>` (the comment at `:9`).

## 4. Dry-run guard on Codex trust (hooksInject)

**Condition.** `if (!options.dryRun)` at src/hooks-cmd.ts:161 wraps two calls:
- `trustCodexForScope(teamConfig, localConfig, { force: true })` (src/hooks-cmd.ts:162).
- `reportCodexTrust(codexTrust, 'all')` (src/hooks-cmd.ts:164), also gated by `!options.silent`.

The guard is in the `finally` of the try at src/hooks-cmd.ts:153-159, so it runs after a successful reconcile and after a throwing one. The comment at src/hooks-cmd.ts:160 says Git-hook installation can fail after the Codex hooks were written.

**Dry run.** Both the Codex trust write and its report are skipped. The reconcile still runs with `dryRun` (src/hooks-cmd.ts:157), and `autoDetectInit` receives `dryRun` (src/hooks-cmd.ts:148).

**After the guard.** If the reconcile is not ok, or left hooks unwritten, the handler sets `process.exitCode = 1` and returns (src/hooks-cmd.ts:169-173). This check comes before the dry-run message, so a dry run with unwritten hooks exits 1 and prints no `[dry-run]` line. Otherwise a dry run logs `[dry-run] Would inject hooks into configured AI tool settings.` and returns (src/hooks-cmd.ts:175-178). A real run logs the success line (src/hooks-cmd.ts:181).

**Not verified.** `trustCodexForScope` (`src/hooks.ts:4999-5003`) takes no `dryRun` option, so it does not check one itself. The guard skips the call, so it does not reach this path. The other caller, src/bootstrap.ts:326 with `reportCodexTrust` at src/bootstrap.ts:328, runs in a `finally` with no guard around it (`src/bootstrap.ts:324-328`).

## 5. Dry-run output for kept copies

**Messages.**
- `[<scope>] [dry-run] Would keep <dest>: you changed it since teamai delivered it.` (src/pull.ts:616), for a `keep` verdict.
- `[<scope>] [dry-run] Would keep <dest>: <notTeamaisReason(relativePath)>.` (src/pull.ts:618), for a `member` verdict.

**Function.** `reportWouldKeep` (src/pull.ts:599-607; doc at src/pull.ts:594-598). For each item and delivery target it calls `judgeCopy` (src/pull.ts:612-613) and logs the verdict.

**Call sites.**
- src/pull.ts:2602 (rules). This is inside the `if (options.dryRun)` block at src/pull.ts:2597-2603, read.
- src/pull.ts:2842 (skills and agents) and src/pull.ts:2848 (other types). The lines 2838-2849 were read. The items above are printed under a dry-run branch (`src/pull.ts:2826-2833`).

**Member docs.** `[<scope>] [dry-run] Would keep <destination>/<file>: <notTeamaisReason('docs/<file>')>.` (src/pull.ts:2716), inside `if (options.dryRun)` (src/pull.ts:2711).

**src/resources/.** No `Would keep` string exists there (grep of `src/resources/` returned none). The wording in that folder is `Kept ...` with no dry-run prefix: src/resources/delivered-copies.ts:325 (`describeMembersFile`) and src/resources/delivered-copies.ts:334 (`describeMembersLink`). `pull` does not call `describeMembersFile` or `describeMembersLink` directly; the non-test callers are `src/mcp-reconcile.ts:169` and `src/source.ts:1139`.

## 6. Benchmark evidence storage and removal

**Search.** `grep -rn -i evidence src/benchmark/` gives only the import and the call of `judgedFacts` (src/benchmark/trial.ts:23, 278). No benchmark code writes an `evidence` directory. The `evidence/code/<project>` paths in the codebase files are unrelated to benchmarks.

**What is written.**
- Check-file commit: `commitFiles` (src/benchmark/trial.ts:66) runs `git init --bare` in the cache (src/benchmark/trial.ts:80), writes the commit, then pins it with `update-ref refs/benchmark/<sha> <sha>` (src/benchmark/trial.ts:100). The comment at src/benchmark/trial.ts:63-64 says the ref keeps it from gc.
- Cache path: `commitCacheOf` gives `<data home>/benchmarks/objects/<first 16 hex chars of sha256(repo)>.git` (src/workflow/place/clone.ts:131-133). Benchmark callers are src/benchmark/start.ts:262 and src/benchmark/start.ts:632, and src/benchmark/trial.ts:189.
- Task-commit fetch into `refs/benchmark/<commit>`: src/workflow/place/clone.ts:147.
- Label record: src/benchmark/trial.ts:277-278 builds a `ScoreLabel` from `judgedFacts(run, subject)`. It is persisted by `LabelStore.append` at `src/benchmark/trial.ts:282`, with the outbox flag set unless the step keeps its labels local.

**Removal.**
- Temp index directory `teamai-check-files-*`: created at src/benchmark/trial.ts:68 and removed in `finally` at src/benchmark/trial.ts:103-104, on every exit path.
- Temp `--try` cache `teamai-try-commits-*`: created at src/benchmark/start.ts:689 and removed in `finally` at src/benchmark/start.ts:707-709, unconditionally.
- Persistent commit cache and `refs/benchmark/*`: no removal call names `refs/benchmark` in `src/benchmark/` (grep). `refs/benchmark` appears only at src/benchmark/trial.ts:100 and src/workflow/place/clone.ts:147, with no `update-ref -d` on it. The doc comment at src/workflow/place/clone.ts:129-130 says the cache is "Safe to delete only while no run of `repo` is open." The clone sweep (`src/workflow/place/clone.ts:397`) is called from `src/workflow/protocol.ts:748` and `src/workflow/drivers/local/local-driver.ts:1026`. Whether it removes this cache is in the part of the function not read here, so that is an open question.
- Suite-cache files, which are not evidence: src/benchmark/suite-cache.ts:328 returns early on `dryRun`, then src/benchmark/suite-cache.ts:337-340 removes each cached `<name>.json` whose name is not in `settled`.

## 7. startDeepEnrich citation

**Confirmed line.** `startDeepEnrich` is defined at src/codebase-cmd.ts:49 (read at lines 45-70). The other hits are the call at src/codebase-cmd.ts:242, the import at src/index.ts:2251 and the call at src/index.ts:2255 (grep only), and the tests at src/__tests__/codebase-deep-enrich.test.ts:13 and :599 (grep only).

**Line 114.** src/codebase-cmd.ts:114 is `codebaseCmd` (read), not `startDeepEnrich`.

**Correction made.** knowledge/21_Module_Index_Root_A.md:51 cited `src/codebase-cmd.ts:114` for a row that names startDeepEnrich. It now reads `src/codebase-cmd.ts:49 (startDeepEnrich), src/codebase-cmd.ts:114 (codebaseCmd)`, so the codebaseCmd citation stays correct.

**Other knowledge citations.** knowledge/32_Module_Detail_Root_A.md cites startDeepEnrich at lines 49, 242, 394-398 and 630, none at :114, and was not changed. Three review records quote the old :114 citation as a historical finding: knowledge/_review/k4-e2e-validation-run39.md (lines 10 and 32) and knowledge/_review/k4-e2e-validation-run35.md (line 11). They were left unchanged because they record the drift.
