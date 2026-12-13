# Module Detail: Scorers, Resources and Utils
<!-- search-anchor: Module Detail: Scorers, Resources and Utils, src/score-commands.ts, src/pull.ts, src/push.ts, src/resources/rule-format.ts, src/uninstall.ts, src/resources/desired.ts, src/resources/agents.ts, src/status.ts, src/contribute.ts, src/score-verbs.ts, scanLocalForPush, CheckoutRefusedError, removeDelivered, pullItem, teamai-context, TEAMAI_INIT_PUSH_TIMEOUT_MS, scoringUnavailable, isDelivered, dryRun, reportHeldAgents, pushItem, removeItem -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for scorers, resources and utils. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Detail reference for the files in [28_Module_Index_Session_Scorers_Resources_Utils.md](./28_Module_Index_Session_Scorers_Resources_Utils.md). The index gives each file's role. This page gives the internal detail the index lacks: data paths, config constants, invalid-input and failure paths, state, and callers.

**Scope:** the 143 non-test `.ts` files under `src/scorers/` (44), `src/resources/` with all subfolders (41), and `src/utils/` with all subfolders (58). `*.test.ts` and `__tests__/` are excluded. Session-flow and pkg are covered by another page.

**Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Line numbers refer to this commit.

**How to read the citations**

- A bullet cites `:N` or `:N-M` for the file in its section heading. Full paths are used where a bullet names another file.
- The lines in each section were read in the source with the Read tool, `sed` or `awk` (the same line text) unless the bullet says otherwise. Caller citations were confirmed from a grep line that prints the matched import or call; they were not opened with `Read`.
- Where a search was narrow, the bullet says what was searched.
- Some files were read only at their export lines and header comments. Their sections say so.
- Behaviour in comments is quoted as a comment (for example "doc comment `:12-17`"), not as a verified fact, unless the code at the cited line shows it.

**Contents**

- [Scorers (44 files)](#scorers-44-files)
- [Resources (41 files)](#resources-41-files)
- [Utils (58 files)](#utils-58-files)

---

## Scorers (44 files)

Paths are relative to the repository root `teamai-cli/`.

### src/scorers/adoption.ts

- Question name prefix `teamai:adoption:` and name = prefix + first 12 hex of SHA-256 of the doc key: `src/scorers/adoption.ts:24`, `:29-35`.
- Rubric file the pin records: `scorers/<name with : replaced by ->.md` (`:87`); the recalled doc is pinned as evidence `recalled/<hash>.md` (`:84`, `:89`).
- Doc text is cut at `MAX_DOC_CHARS` = 1,200 with a `…[truncated]` suffix: `:27`, `:62`.
- Refusal when the named question is not a doc the session recalled: `{ ok: false, why }` at `:120-124`. A doc that fails the root check (`isUnderRoot`, `:60`) returns undefined (`:60`), so no question is built.
- Rubric read through `defaultScorerRubric(config, 'teamai-adoption')`: `:96`.
- Exports `adoptionScorerName` (`:34`) and `adoptionQuestions` (`:106`).
- Callers: `src/scorers/generated-questions.ts:17` imports `adoptionQuestions`; `src/session-flow/session-work.ts:23` reaches it through `GeneratedQuestions` (`src/scorers/generated-questions.ts:65`).

### src/scorers/attempts-upgrade.ts

- Reads the judge attempts an older teamai left under `<scoresDir>/attempts/` (`:68`). Entry directories must match `s[0-9a-f]{13}` (`:79`), attempt files `a[0-9a-f]{8}.json` (`:80`), and each entry may hold `request.json` (`:86`).
- `readJson` returns undefined when the file does not parse or the schema fails, including a thrown error (`:49-57`). Invalid files are skipped, not reported.
- Labels are read through `LabelStore.local(config)` and counted as model labels per key (`:91-92`).
- `LEASES_LAPSING = 4`: the fourth lapse fails an entry (`:21-22`).
- Export `carriedMarks(config, now)` (`:130-132`) returns one `{ key, mark }` per entry. Marks are written once to `marks-carried.jsonl` by `src/scorers/marks.ts:202-212`.
- Callers: `src/scorers/marks.ts:13` (import) and `:208` (call).

### src/scorers/batch.ts

- `batchesScorers` takes the first defined of step, workflow, team, else false (`:13-14`). Precedence is documented at `:9-12`.
- `judgeCallKey` returns `"<name>\n"` (an own call) when batching is off with no family, or when `isAlone` (`:39-40`). Otherwise the key is the canonical JSON of model, tool, require and stages (`:41`).
- `verdictsOf` returns `{ ok: false, message }` when the answer has no label for a scorer (`:85`) or the label is not one of the scorer's labels (`:89`). Both messages end "The lease stays open." (`:85`, `:89`).
- Callers: `src/benchmark/estimate.ts:7` (import `judgeCallKey`, used at `:40`); `src/scorers/score-plan.ts:18` (import `batchesScorers, judgeCallKey`).

### src/scorers/cache.ts

- Cache directory: in self mode `<dataHome>/workspaces/<workspace id>/scorers/cache`; otherwise `<dataHome>/scorers/cache` (`:66-75`). The comment at `:69` gives the reason: self mode shares one data home across checkouts.
- Cache file per scorer `<cacheDir>/<name>.json` (`:77-79`). Team override of a default scorer is `<dataHome>/scorers/defaults/<name>.json` (the sibling of the cache folder, `src/scorers/cache.ts:82-84`); in self mode it is under `<dataHome>/workspaces/<id>/scorers/defaults/` (`:66-75`). Default scorers are not written to the cache folder.
- `defaultScorerRubric` (`:90-104`) returns the team override only when it parses and `DefaultScorers.problems` is empty (`:102`); otherwise the shipped rubric at `scorers/<name>.md` (`:104`).
- `readCache` returns null for a missing or invalid entry (`:107-119`).
- `loadCachedScorer` returns null for a name outside the token pattern (`:123`), a missing entry (`:124`), or a file that no longer parses to the same name (`:127`).
- Constant `SCORING_FILE = 'scoring.yaml'` (`:62`); `NOT_A_SCORER` is the diagnostic text (`:64`).
- Callers: `src/benchmark/suite-cache.ts:19` (import `SyncScorerOptions`), `:38` (`syncTeamDefinitions` takes it); `src/scorers/adoption.ts:96` calls `defaultScorerRubric`.

### src/scorers/check-run.ts

- `runCheckAt` (`:67-91`) copies `process.env` into the runner (`:72`), makes a scratch clone at `<scratch>/r` (`:76-77`), and removes the scratch root in `finally` (`:88-89`).
- Protected paths are restored by `restoreProtected` (`:103-`); each temp dir is `teamai-protect-*` (`:108`) and is removed in its `finally` (`:172`). The doc comment (`:93-102`) states the restore is undefined once done, and that a path into a submodule is refused.
- `writeAdded` makes a temp dir `teamai-add-*` (`:234`) and uses its own `GIT_INDEX_FILE` (`:235`).
- Callers: `src/benchmark/trial.ts:19` (import `restoreProtected, writeAdded`), `:192` (calls `restoreProtected`); `src/benchmark/start.ts:41` (import `runCheckAt`); `src/scorers/scoring-stages.ts:10`.

### src/scorers/check.ts

- `CHECK_CAUSES` lists the six causes (`:16`); `CHECK_RESULTS` lists `passed`, `failed`, `could_not_run` (`:29`).
- `SHELL_SIGNAL_BASE = 128` and `MAX_SIGNAL = 64` (`:113`, `:116`).
- `checkVerdict(exit, platform)` (`:125-149`): exit 0 passes (`:128`); exit 127, or 9009 on win32, is `not_found` (`:130`); 126 is `not_executable` (`:132`); on non-win32 exits 129 to 192 are `signal` (`:134-136`); any other exit is `failed` (`:138`). Signal, timeout and spawn failure map to `could_not_run` (`:139-144`).
- Callers: `src/benchmark/result.ts:21` (import `CHECK_CAUSES`, `CheckOutputSchema`); `src/benchmark/result.ts:568` (`failedCheckCause`).

### src/scorers/definition.ts

- `isScorerFile(value)` is true when the value contains `/` or ends in `.md` (`:17-18`); otherwise it is a scorer name.
- `STAGES = ['check', 'ci', 'protected']` (`:35`).
- Labels must be 2 to 20 entries, enforced by a zod `min`/`max` with message `LABEL_COUNT` (`:32`, `:54`).
- Tool names must match `TOKEN` (`:14`, `:64`).
- `parseScorer(relativePath, content)` (`:124`) returns `{ ok: false, diagnostics }` when the name is not a token (`:129`) or ends in `.md` (`:131`); the folder form takes its name from the parent directory (`:127`).
- Callers: `src/score-commands.ts:3` (import `isScorerFile`); `src/scorers/pin.ts:2` and `src/scorers/pin.ts:35` use `parseScorer`.

### src/scorers/engine-hooks.ts

- This module is the only door from `src/workflow/` into scoring (header comment, `:5`). It re-exports `scoringUnavailable` (`:20`), the `ScoredLabels` type (`:22`) and `stageEvidence` (`:24`).
- `verifiedScorers(config, names, run?)` (`:71-76`): without a run it reads the cache (`verifiedAmong`); with a run it reads the team pin of that run through `RunScorers.of`, and uses no pins if that read fails (`:73-75`).
- `removeStagedEvidence` removes the evidence of each subject through `removeSubjectEvidence(scoresDir(config), subjects)` (`:79-80`).
- Callers: `src/workflow/engine.ts:33` (import `outdatedBenchmarkPlan`); `src/workflow/protocol.ts:9` (imports `decideCheckReport`, `prepareCheckPlace`, `scoringUnavailable`, `startedByPasses`, `verifiedScorers`); `src/workflow/drivers/skill/tick.ts:6` (imports `scoredLabels`); `src/workflow-commands.ts:6` (imports `startedByPasses`).

### src/scorers/evidence-dir.ts

- File names: `group.json` (`:32`), `answer.schema.json` (`:33`), `reply.schema.json` (`:34`).
- `writeJson` writes pretty JSON with a trailing newline (`:137-139`).
- `readRecord(file, schema)` (`:142-150`) returns undefined when the file is missing (`readFileIfExists` null) or when it does not parse, and `schema.safeParse(...).data` is undefined when the schema fails.
- `writeRecords` creates the dir and writes `group.json` (`:153-155`).
- Export `EvidenceDir` (`:249`) holds the group reads; `rubricsOf` (`:77`) returns undefined when a scorer does not parse.
- Callers: `src/score-verbs.ts:9` (import `EvidenceDir`, `GroupRecord`); `src/scorers/score-labels.ts:19` (import `readRecord`); `src/scorers/try-scorer.ts:13`.

### src/scorers/evidence.ts

- Gap codes `EVIDENCE_GAPS` (`:10-13`): `no_recorded_range`, `no_checkout`, `commit_missing`, `transcript_not_found`, `subagents_unread`, `subagent_boundary_unknown`, `children_unattributed`, `files_omitted`, `skills_unknown`.
- Size limits: `EVIDENCE_MAX_CHARS` 200,000 (`:18`), `SESSION_MAX_CHARS` 80,000 (`:21`), `SUBAGENT_MAX_CHARS` 20,000 (`:22`), `TOOL_CALL_MAX_CHARS` 2,000 (`:25`).
- `READY = '.ready'` (`:27`) and the untrusted-evidence fence `<<<TEAMAI_UNTRUSTED_EVIDENCE>>>` (`:28`).
- Attempt dir `<scoresDir>/evidence/<attempt>` (`:30-31`). Subject dir `<scoresDir>/evidence/subjects/s<13 hex>` where the hex is SHA-256 of the canonical subject (`:38-39`).
- `removeSubjectEvidence` removes the named subject dirs (`:43-50`).
- `writeEvidence(dir, fill)` (`:139-153`): fills `<dir>.tmp-<pid>-<random>`, removes `dir`, renames the temp dir into place, then writes `.ready` last (`:152`). On an error it removes the temp dir and rethrows (`:147-149`).
- `isEvidenceReady` tests for `.ready` (`:131-133`). `sweepEvidence` removes entries whose name before `.tmp-` is in the set (`:156-162`).
- Callers: `src/session-flow/session-work.ts:16` (imports `EVIDENCE_MAX_CHARS`, `TOOL_CALL_MAX_CHARS`, `writeEvidence` and others).

### src/scorers/failure-links.ts

- `read(config)` (`:68-75`) builds `taskOf` from `tasksBySource` (`:56-66`) and `learningsOf` from `learningsBySession` (`:32-53`).
- `learningsBySession` reads each learning file with `matter()` inside a try, skipping the file on error (`:36-43`), and keys by canonical JSON of the frontmatter `session` (`:45-48`). The learning id is the relative path without `.md` (`:49`).
- Callers: `src/digest-failures.ts:9` (import `FailureLinks`, `LinkedLearning`); `:31` calls `FailureLinks.read(config)`.

### src/scorers/folder.ts

- `SCORER_MARKER` comes from `FOLDER_MARKERS.scorers.marker` (`:18`). Variable `TEAMAI_SCORER_DIR` (`:21`) and placeholder `${TEAMAI_SCORER_DIR}` (`:23`).
- `FolderPathSchema` rejects empty, `.`, `..` and backslash segments (`:26`).
- `read(dir)` (`:39-48`) delegates to `WorkflowFolder.read` and returns `invalid` when `SCORER.md` is missing (`:45`).
- `marks(relativePath)` is true when the basename is `SCORER.md` and the parent is not `scorers` (`:71-73`).
- `dirIn` puts a scorer's files at `<evidenceDir>/scorers/<name>` (`:61-63`). `render` replaces the placeholder with the directory using forward slashes (`:66-68`).
- `write(dir, files)` makes each parent dir and writes each file (`:76-82`).
- Callers: `src/push.ts:36` (import `SCORER_MARKER`); `src/push.ts:774` (`holdsMarker`).

### src/scorers/generated-questions.ts

- `QuestionFamily` (`:45-57`): `prefix` `teamai:<family>:` (`:46`), `questions`, `questionOf` (`:54`), optional `written` (`:56`).
- `FAMILIES = [routingQuestions, adoptionQuestions]` (`:59`). `familyOf(name)` matches by prefix (`:61-63`).
- `GeneratedQuestions.isGenerated` (`:65-69`) tells a question from a team scorer.
- Callers: `src/session-flow/session-work.ts:23` (import `GeneratedQuestions`, `QuestionSession`, `QuestionSwitches`); `src/scorers/skill-routing.ts:16` (type import).

### src/scorers/home.ts

- `scoresDir` = `<dataHome>/scores` (`:6-8`).
- `scoresLocked(config, name, change)` (`:14-32`): lock file `<scores>/<name>.lock` (`:15`); up to 40 attempts (`:10`) with 25 ms waits (`:11`, `:19-23`), about one second. Returns `{ status: 'busy' }` when none succeeds (`:25`). The lock is released in `finally` (`:29-31`).
- `scoringUnavailable` (`:38-45`) returns a message for a project install whose data home is still the legacy `<project>/.teamai` (`:40-42`), which would hold judge evidence inside the repo. It returns undefined otherwise (`:39`).
- Callers: `src/doctor.ts:8` and `src/score-drain.ts:11` (import `scoringUnavailable`); `src/doctor-scorers.ts:7`.

### src/scorers/isolation.ts

- `scorerIsolationSource(scorer, relativePath)` returns `<relativePath> isolation` (`:8-10`).
- `levelOf` maps unknown values to `verified` (`:26-28`).
- `requiredIsolation(settings)` (`:30-39`): level is `verified` when any setting asks for it or an unknown value (`:31-32`); otherwise `best-effort`. `setBy` lists the sources at that level (`:36`); `unknown` lists unrecognised values (`:37`).
- `unknownIsolationText` (`:42-44`) explains an unknown value counts as `verified`.
- Callers: `src/scorers/judges-here.ts:7` (imports `requiredIsolation`, `scorerIsolationSource`); `:13-14` builds the requirement for one scorer.

### src/scorers/judge-model.ts

- `ON_NO_MODEL` (`:14-18`): `local` and `switched` fall back to the tool default; `unmapped` and `unresolved` have no fallback.
- `NO_EFFORT` = `{codebuddy}` (`:28`): CodeBuddy judges pass no effort.
- `chooseJudgeModel(aliases, scorer, tools)` (`:39-75`): with no model, the first tool judges by its default (`:48`). A tool with no agent format is recorded as unmapped (`:52-54`). A resolved model is returned with its effort (`:59-62`). A fallback policy returns the tool default with a `note` (`:68-70`). An unresolved model returns `{ ok: false, code: 'judge_model_unavailable' }` (`:72-74`).
- Callers: `src/doctor-scorers.ts:6` (import), `:72` (call); `src/benchmark/start.ts:27`.

### src/scorers/judges-here.ts

- `verifiedScorers(config, names, pinned?)` (`:21-32`): returns the settings error when `scopeScoring` fails (`:24`); reads pins from `pinned` or `pinScorers` (`:25`); keeps each scorer whose required isolation is `verified` (`:27-31`).
- `judgeUnavailable(config, scorers)` (`:39-`) returns the install message first when scoring is off (`:40-42`).
- Callers: `src/benchmark/start.ts:26` (import), `:291` (`judgeUnavailable`); `src/scorers/engine-hooks.ts:16` (aliased import `verifiedAmong`).

### src/scorers/judging-workflows.ts

- Workflow names: `teamai-score` (`:7`), `teamai-finished-sessions` (`:10`), `teamai-try-scorer` (`:13`). The exported list `JUDGING_WORKFLOWS` is used by `score-override.ts` (`:254`).
- Callers: `src/default-workflows.ts:7` (imports `SCORE_WORKFLOW`); `src/score-commands.ts:17` (imports `SCORE_WORKFLOW`, `TRY_SCORER_WORKFLOW`).

### src/scorers/label-store.ts

- Layout (file header, `:2-5`): `<dataHome>/scores/labels.jsonl`, reasoning at `reasoning/<labelVersion>.md`, outbox `pending/<labelId>.json`, and published `scores/<member>/<YYYY-MM>.jsonl` on teamai-reports. Reasoning stays local.
- Path helpers: `labelsFile` (`:17-19`), `pendingDir` (`:21-23`), `reasoningPath` (`:25-27`). `publishedPath` uses the first 7 characters of `scoredAt` (`:38-40`).
- `appendOne` (`:135-145`): writes reasoning when given (`:139`), the outbox entry when `outbox` (`:141`), then appends to `labels.jsonl` (`:142`). Its comment (`:131-134`) says a failure before the outbox write records no label.
- `clearSent` (`:151-166`) runs under the labels lock (`:154`); it appends an unappended label (`:163`) and removes its pending file (`:164`), skipping one whose `scoredAt` no longer matches (`:161`).
- `locked` wraps `scoresLocked(config, 'labels', ...)` (`:120-122`).
- `shareFailedLabelHint` (`:33-35`) builds the teamai contribute hint for a failed label.
- Callers: `src/scorers/score-answer.ts:12` (import), `:164-167`; `src/score-commands.ts:11`; `src/score-drain.ts:20`; `src/session-flow/session-work.ts:19`.

### src/scorers/label.ts

- `RunSubjectSchema` requires non-empty `runId` and `step` and a positive integer `pass` (`:14`). `SessionSubjectSchema` requires `platform` and `sessionId` (`:18`).
- `DECIDERS = ['check', 'ci', 'protected', 'judge']` (`:87`). `JUDGE_FAILURES` lists six codes (`:95`).
- `parseScoreLabel(value)` (`:147-151`) returns undefined when the schema fails. `parseScoreLabels(text)` (`:154-`) skips lines that do not parse, such as a line a crash cut short (`:153`).
- Callers: `src/score-drain.ts:19` (type import); `src/benchmark/suite.ts:22` (imports `RunSubjectSchema`, `SessionSubjectSchema`).

### src/scorers/marks.ts

- Header (`:2-5`): `<dataHome>/scores/marks.jsonl`, appended only under `scores/marks.lock`; the newest line per key is the mark; a torn last line is skipped.
- Constants: `MARK_LAPSES = 4` (`:19`); `MARK_WINDOW_MS` = 14 days (`:22`); `DEMANDS = ['auto', 'named']` (`:24`).
- Files: `marksFile` (`:122-124`), `carriedFile` = `marks-carried.jsonl` (`:127-129`).
- `readCarried` (`:202-212`) returns the carried file if present; if the scores dir is missing it returns undefined (`:207`); otherwise it writes the carried file once from `carriedMarks` (`:208-209`).
- `readLedger` (`:215-233`) merges carried and marks lines, keeps the newest per key (`:222-224`), collects launches (`:226`), and sets `torn` when the file does not end in a newline (`:232`).
- `append` (`:237-241`) creates the dir and appends; a torn file gets a leading newline first (`:240`).
- `scoresLocked(config, 'marks', ...)` is used at `:389` and `:443`.
- Callers: `src/doctor-scorers.ts:8` (import `Marks`); `src/score-verbs.ts:10` (import `DEMANDS`); `src/scorers/score-labels.ts:290` (`Marks.close`); `src/scorers/attempts-upgrade.ts:15` (type import).

### src/scorers/named-subject.ts

- `refused(code, message)` returns `{ ok: false, code, message }` (`:27-31`). This is the refusal shape used for a named subject that cannot start a run.
- Export `NamedSubject` (`:34`) with `ofPass` and `ofSession` (`:221`).
- Callers: `src/score-commands.ts:4` (import `NamedSubject`, `NamedPass`); `src/scorers/try-scorer.ts:16` (import `NamedSubject`).

### src/scorers/pass-scoring.ts

- Header (`:2-6`): one root `teamai-score` run per settled pass; start keys are created exclusively under `<dataHome>/scores/started/<run>/`; keys of a run that ended more than 14 days ago are removed.
- `startKey` (`:100-104`): `scores/started/<runId>/<first 32 hex of SHA-256 of the run subject>`.
- `claimed(file)` (`:107-118`) uses `writeFile` with flag `wx` (`:111`). `EEXIST` returns false (`:115`); any other error is rethrown (`:116`).
- `startedRun(file)` (`:121-131`) returns the run id a start recorded, or undefined.
- `startable` (`:137-142`) drops passes whose step has `scorers.start` set to `workflow` (`:141`).
- `isPastScoring(run, now)` (`:145-147`): the run is not running and its `updatedAt` plus 14 days is not after now.
- `prune` (`:150-162`) skips key dirs touched in the last 14 days (`:157`) and removes the rest when the run is missing or past scoring (`:160`).
- Callers: `src/workflow-commands.ts:8` (import `PassScoring`); `src/scorers/engine-hooks.ts:17` and `:22` (`PassScoring`, `ScoredLabels`).

### src/scorers/pin.ts

- `PinnedScorerSchema` (`:9-26`): `sourceHash` (`:10`); `relativePath` optional because older runs have none (`:12-13`); `content` (`:14`); `files` for a scorer folder (`:16`); `generated: true` (`:18`); `variables` (`:20`); `evidence` keyed by `<dir>/<file>` with no `..` (`:25`).
- `pinnedDefinition(name, pin)` (`:32-38`): a generated pin is parsed as `scorers/correctness.md` (`:34`); otherwise the name's `:` becomes `-` (`:34`). Returns undefined when `parseScorer` fails (`:37`).
- Callers: `src/benchmark/start.ts:16` (import), `:102` (call).

### src/scorers/results.ts

- Constants: `DIMENSIONS_OFFERED` (`:54`); `FAILING_PAGE = 25` (`:138`); `FAILING_MAX = 1000` (`:141`); `SCORER_WINDOWS = [7, 30, 90, 180]` days (`:291`); `DAY_MS` (`:288`).
- Pure counting: the statistics are computed from the labels passed in. The file imports no filesystem module and has no `await`, so it reads no state.
- Callers: `src/dashboard/scorers.ts:20` (imports `DIMENSIONS_OFFERED`, `FAILING_MAX`, `SCORER_WINDOWS`, `ScorerResults`); `src/dashboard/self-improvement.ts:19`.

### src/scorers/run-judging.ts

- `RunJudging.of(config, runs, now)` (`:170-175`) builds the scored passes of each run and the mark keys per scorer and subject, for the judging view.
- Callers: `src/dashboard/judging-health.ts:9` (import `RunJudging`, `Unlabelled`); `src/dashboard/workflow-runs.ts:24` (imports `RunJudging`, `PassJudging`).

### src/scorers/run-scorers.ts

- `generatedOf` (`:85-92`): for each name containing `:`, reads its generated file and pins it with `generated: true` (`:91`); a missing file leaves the name out (`:92`).
- `writeGenerated` (`:137-139`) writes each generated scorer through `writeFileAtomic`.
- `RunScorers.of` is the team-pin reader used by `engine-hooks.ts:73`.
- Callers: `src/benchmark/start.ts:15` (import `RunScorers`); `src/scorers/score-plan.ts:24`; `src/scorers/pass-scoring.ts:24`.

### src/scorers/sampling.ts

- `isSampled(scorer, subject, rate)` (`:10-12`) hashes `{ scorer, ...subject }` through `isKeySampled`.
- `isKeySampled(key, rate)` (`:15-22`): rate 0 or below never samples (`:16`); 100 or above always does (`:18`); otherwise the first 4 bytes of SHA-256 of the canonical JSON, mod 10,000, must be below `rate * 100` (`:19-21`).
- Callers: `src/scorers/score-plan.ts:25` (import), `:241`, `:285`.

### src/scorers/score-answer.ts

- `NOT_PLANNED` (`:37`) and the `OPEN` state set (`:39`): `pending`, `waiting`, `leased`, `running`.
- The answer prints the reasoning path and, for a failed label, `shareFailedLabelHint` (`:164-167`). A human label prints `by hand. No judge ran.` (`:158-159`).
- Callers: `src/score-commands.ts:5` (import `ScoreAnswer`).

### src/scorers/score-attempt.ts

- `leasedAttempt(env, current)` (`:65-81`) refuses with a reason in each case: the env names no attempt (`:69`); the run is not on this machine (`:72`); `$TEAMAI_RUN_DIR` is not the run's scratch dir (`:75`); no step of the run is leased to that attempt (`:78`).
- On success the attempt dir is `path.join(runDir, marked.attempt)` (`:80`).
- Callers: `src/score-verbs.ts:11` (import `ScoreAttempt`); `:73` (`ScoreAttempt.read`).

### src/scorers/score-labels.ts

- `LABEL_CODES = [...JUDGE_FAILURES, 'ci_pending']` (`:78`).
- `EntrySchema` (`:81-85`) has two kinds: `labelled` and `failed`, the latter with an optional `usage` (`:84`).
- `LABELS = 'labels.json'` (`:94`); an empty string stands for a missing field (`:97`).
- The write step writes `<dir>/labels.json` (`:349`) and returns one row per scorer (`:351`).
- On `score close` a held mark whose `Marks.close` answers busy returns `refused('busy', ...)` (`:290`). After closing, the evidence of settled subjects is removed (`:293`).
- Callers: `src/benchmark/verdicts.ts:13` (imports `LABEL_CODES`, `ScoreLabels`).

### src/scorers/score-override.ts

- `ScoreOverrideCode` (`:16`) lists eight codes, one per part of the contract that pull refuses.
- `KEPT` (`:21-29`) names the steps a team file must keep: `plan`, `score.evidence`, `score.judge`, `score.label`, `score.write`, `score.publish`, `score.settle`.
- `PUBLISH = 'teamai score publish'` (`:31`) and `PUBLISH_IF = 'inputs.store'` (`:34`) keep a try-only run from publishing.
- `CONFINED_TO_OUTPUT` (`:79`) is the allowed step-output reference pattern.
- A step that runs a judging workflow and also lists scorers is refused with `judging_scored` (`:254-256`).
- Export `ScoreOverride` (`:260`).
- Callers: `src/default-workflows.ts:8` (import `ScoreOverride`, `ScoreOverrideCode`); `:129` (`CONTRACTS` map).

### src/scorers/score-plan.ts

- `PLANNED_PINS = 'pins.json'` (`:96`). `PlannedPinsSchema` (`:99-107`) returns `{}` for text that does not parse (`:104-105`) and catches a bad record (`:107`).
- `writePlannedPins` (`:110-114`) writes the pins of the candidates whose names have an open mark key.
- `planDir` (`:117-121`) is the sibling `plan` attempt dir of the instance.
- `plannedSessionPins` (`:127-135`): planned pins override cached pins (`:134`, `{ ...cached, ...planned }`).
- `refused(code, message)` (`:137-139`) is this module's refusal shape.
- Exports `markFacts` (`:168`), `planGroups` (`:358`).
- Callers: `src/session-share.ts:14` and `src/session-flow/finished-sessions.ts:15` (import `markFacts`); `src/score-verbs.ts:14` (imports `planGroups`).

### src/scorers/score-stage.ts

- `CHECK_TIMEOUT_MS` = 30 minutes (`:19`). A check that times out is `could_not_run` with cause `timeout` (`src/scorers/check.ts:141-142`).
- `StageRecordSchema` (`:22-27`) has four kinds: `decided`, `judge`, `unrunnable`, `pending`.
- Record file `stage-<stage>.json` (`:35`). CI verdict cache `<attempt parent>/ci/<head>.json` (`:40`). CI wait record `scores/ci-pending/<head>` (`:48`).
- `cachedCi` (`:50-60`) reads the cache, else computes the verdict and writes it (`:57`).
- `pastWait` (`:63-70`) keeps the first time this machine saw CI pending (`:65`), writes `{ since, until }` (`:67`), and returns true once `until` is not after now (`:69`).
- `ScoreStage.run` (`:94-141`): unparseable rubrics refuse with `evidence_unreadable` (`:98`); a stage no rubric takes returns undecided (`:101`); the check's deadline is the wall clock plus `CHECK_TIMEOUT_MS` (`:115`); a pending CI past its wait becomes `judge` (`:124`); the record is written to `stage-<stage>.json` (`:138`).
- Callers: `src/score-verbs.ts:16` (import `ScoreStage`); `src/scorers/score-subjects.ts:25`; `src/scorers/score-labels.ts:28` (`StageRecord`).

### src/scorers/score-subjects.ts

- `listedKeys` (`:98-105`) returns no keys when the subject's evidence is not ready (`:99`), the run is missing (`:100-102`), or the run is older than 14 days (`:102`); otherwise it lists the step's scorers (`:104`).
- `lapsed(config, now)` (`:165-`) removes evidence of settled passes (`:168`) and of expired unmarked passes (`:182`).
- Callers: `src/score-verbs.ts:15`; `src/session-flow/finished-sessions.ts:16`; `src/scorers/score-labels.ts:29`.

### src/scorers/scoring-evidence.ts

- `GitIn` (`:154`) and `timeLeft` (`:157-163`): a git call gets the time left before `expiresAt`, and throws `The run deadline passed before the evidence was collected.` once none is left (`:161`).
- An unsafe tracked path throws `Unsafe tracked path` (`:198`).
- `stageEvidence` (`:342-360`): returns undefined when the step lists no scorers (`:345`); removes the subject's dir when settling (`:348`); on failure logs a warning (`:352`) and removes the dir (`:357`).
- `evidenceHash(dir)` (`:366-370`) is `sha256:` of the fenced evidence file.
- `buildEvidence` (`:384-`): for a clone-branch step, an evidence dir that is not ready returns `evidence_empty` (`:388`).
- Callers: `src/scorers/score-plan.ts:27` (import `isDelivered`); `src/workflow/` reaches `stageEvidence` through `engine-hooks.ts:24`.

### src/scorers/scoring-stages.ts

- `StageVerdict` (`:21`) and `CiVerdict` (`:27`) add a `pending` kind for CI.
- `ciStage` (`:48-62`): no delivered commit leaves it to the judge (`:51`); pending CI returns `pending` (`:57`); a failed CI returns `decided` by `ci` (`:61`); anything else returns `judge` (`:59`). An unanswered CI read logs a warning (`:55`).
- `protectedStage` (`:73-77`) decides only when the pass failure code is `protected_path` (`:74`).
- `checkStage` (`:83`) runs the check in a fresh clone of the delivered commit, per the doc comment (`:79-82`).
- Callers: `src/scorers/score-stage.ts:16` (imports `checkStage`, `ciStage`, `passOf`, `protectedStage`, `CiVerdict`).

### src/scorers/settings.ts

- Header (`:2-21`) lists the keys: `batch`, `isolation`, `sessions`, `skill_routing`, `recall_adoption`, `daily_limit`. It states a file that does not parse fails the load, and an unknown key is dropped with a problem.
- `SCORING_KEYS` (`:37`) is the accepted key list.
- `parseScoringFile(relativePath, text)` (`:55-133`): YAML error returns `{ ok: false, reason }` (`:63`); a non-mapping returns `{ ok: false, reason }` (`:71`); an empty document is `ok` with no problems (`:66`).
- `SESSION_DAILY_LIMIT = 10` (`:136`).
- Session policy resolution (`:186-192`) and daily limit (`:194-211`): a `daily_limit` that is not a whole number is ignored with a problem (`:183`, `:185`); a limit of 0 turns both policies off (`:208-211`).
- `UPVOTE_JUDGE_ALIAS = 'TEAMAI_UPVOTE_JUDGE'` (`:218`); `isUpvoteJudgeAlias` reads `process.env` (`:220-222`).
- Callers: `src/review-branch.ts:76` (import), `:1490` (call `parseScoringFile`).

### src/scorers/skill-evidence.ts

- `skillsEvidence(captures, used, mask)` (`:26-44`) returns gap `skills_unknown` when no capture recorded skills (`:33`); otherwise it masks each description (`:38`) and returns `available` and `used`.
- `availableTeamSkills(captures)` (`:49-`) returns undefined when no capture has `teamSkillInfo` (`:50`), as captures before the change that added it (doc comment `:46-48`).
- Callers: `src/session-flow/session-work.ts:24` (imports `skillsEvidence`, `SkillsEvidence`); `src/scorers/skill-routing.ts:17` (imports `availableTeamSkills`).

### src/scorers/skill-routing.ts

- `ROUTING_PREFIX = 'teamai:routing:'` (`:19`). `isRoutingScorer` (`:22-24`).
- `routingScorerName` (`:27-29`) gives `teamai:routing:<skill>` or `teamai:routing:<namespace>:<skill>`.
- `parseRoutingScorer` (`:32-40`) accepts at most two non-empty parts (`:36`).
- `routingSkillOf` (`:45-47`) never names a skill whose namespace is unknown (`namespaceUnknown`), since that could judge another skill of the same name (doc comment `:43-44`).
- `routingScorers(config, skills)` (`:62-69`) builds one question per skill with a known namespace (`:63`), using the `teamai-routing` rubric (`:66`).
- `routingQuestionOf` (`:88-`) gives the refusal reasons through `unroutedWhy` (`:72-82`).
- Callers: `src/benchmark/table.ts:7` (import `ROUTING_PREFIX`, `routingScorerName`); `:314` (prefix check).

### src/scorers/subject.ts

- `Subject` is `run`, `session`, or `team-session` (`:14-17`). The text form is matched by `PARTS` (`:20`): kind, a part up to the first `:`, then the rest. A run's step and pass are parsed by `STEP_PASS` (`:23`), where pass is a positive integer (`:25-29`).
- `Subject.parse(text)` (`:47-`) returns `{ ok: false, code: 'subject_invalid' }` for text that does not parse (`:48`).
- Callers: `src/score-commands.ts:6` (import `Subject`); `:122` (type).

### src/scorers/team-sync.ts

- `formatUnknownScorer(unknown)` only formats a message (src/scorers/team-sync.ts:19). The message names the file, the step, suite or task, and the missing `scorers/<name>.md`. A step runs without the scorer, while a suite or task does not start without it.

- `syncScorersThenWorkflows(config, options)` (`:120-`) syncs scorers first, then workflows (`:121-122`). Its valid set is the scorers it cached (`:123`). A workflow step naming an unknown scorer is logged as a warning (`:125-129`). Per the doc comment (`:117-118`), nothing here fails the caller.
- `formatUnknownScorer` (`:19`).
- Callers: `src/doctor-scorers.ts:16` (import `formatUnknownScorer`), `:111`; `src/review-branch.ts:74`.

### src/scorers/tried-file.ts

- `refused(code, message)` (`:12-14`).
- `readTried` (`:25-35`): a plain scorer file that cannot be read gives `scorer_not_found` (`:29`); a scorer folder that is not valid gives `scorer_invalid` (`:34`).
- `fileOf(value)` (`:38-43`) refuses a file that is not `.md` or is a `README.md` with `scorer_invalid` (`:43`).
- Callers: `src/scorers/score-plan.ts` and `src/scorers/try-scorer.ts` name this module in their imports (grep matched the module path; the import line itself was not captured).

### src/scorers/try-scorer.ts

- `CONTROL_WARNING` (`:48`) is printed when a rubric passes a control session where the agent did nothing; it never fails the run.
- Export `TryScorer` (`:199`) with `prepare` and `report`.
- Callers: `src/score-commands.ts:8` (import `TryScorer`, `TryInputs`); `src/score-verbs.ts:19`.

**Not traced in this section**

- `scorerSourceHash` (`:38-44`) is a SHA-256 over the rubric text, then each folder support file in path order, with a NUL separator before each path and each file body (`:39-43`). An edit to a rubric or to a file beside it changes the hash.
- `syncScorerDefinitions` (`:291-...`) writes two kinds of file, and neither write happens under dry run. A team file that replaces a default scorer is written as `overridePath` JSON with `relativePath`, `sourceHash`, `content` and `validatedAt` (`:350`). Any other valid scorer is cached when its source differs from the last entry or its team revision changed (`:377-382`). The cache write is `writeJsonAtomic` to `cachePath` (`:383-391`). `teamRevision` is set when the source holds at that revision (`:374-378`), and left out otherwise.
- `src/scorers/cache.ts` ranges read in the completion pass (`:1-35`, `:126-339`, `:392-414`). The file is now read in full.
  - `SyncScorerOptions` (`:20-24`): `everyNamespace` is allowed only with `dryRun` (for `review --branch`, doc `:22`). `SyncScorerResult` (`:26-32`) holds `cached`, `invalid` and `verified`.
  - `anyScorerChecks` (`:134-140`) is true when a named scorer with a valid cache entry has `check`. `cachedScorerNames` (`:143-149`) lists the `.json` entries of `cacheDir` that load, sorted. A missing dir gives `[]` (`:144`).
  - `pinScorers` (`:155-173`) skips generated names that contain `:` (`:160`) and names without a valid cache entry (`:161-163`). A pin keeps `sourceHash`, `relativePath` and `content`, and `teamRevision` (`:166`) and `files` (`:168`) when cached.
  - `scorerEntries` (`:176-186`) returns `[]` for a missing dir, a symlink, a non-directory or a read error. It sorts entries by name (`:180-182`).
  - `scorerCandidates` (`:192-219`) walks `scorers/` and one namespace level. `README.md` and `scoring.yaml` are skipped (`:198`). A directory holding the `SCORER.md` marker is a folder candidate (`:202-203`). A `.md` file is a file candidate (`:204-205`). A top-level directory that is not a safe namespace is a diagnostic (`:206-209`). Anything else is `NOT_A_SCORER` (`:210-211`). A directory inside a namespace is not walked (`:206`, `:210`).
  - `scorerNamespaces` (`:230-245`): with no dirs it returns empty lists (`:231`). When namespace resolution throws, no dir is active (`:232-234`). When it returns `null`, every dir is active (`:236`). Otherwise `active` is the manifest's scorer namespaces, and `shared` is every dir that is not a namespace dir (`:237-244`).
  - `readScorer` (`:248-258`): an unreadable file gives `could not be read`. An invalid folder gives `<dir>/ is not a valid scorer folder: <problem>` (`:255-257`).
  - `scorerSources` (`:261-266`): a file gives one source. A folder gives `SCORER.md` and each support file, marked `readsCrlfAsLf` (`:262-265`).
  - `dropUnsettled` (`:268-282`) removes each cache `.json` whose stem is not in the settled set. Its caller runs it only when not a dry run (`:395-396`).
  - `syncScorerDefinitions` (`:291-414`), the parts not listed above:
    - Candidates of a shared namespace move to the root (`:295`, `:301`). With `everyNamespace`, every namespace is active and none is shared (`:295`).
    - Candidates are grouped by name, or by source under `everyNamespace` (`:299-303`). `resolveNamespacedItems` returns a conflict when a name is shared twice or sits in two active namespaces (`:306-316`). Both candidates are dropped, and the diagnostic says so (`:310-315`). A conflict makes the call return that one conflict and no items (`src/namespace-resolver.ts:195-197`), and a namespace candidate whose directory is not declared is skipped (`src/namespace-resolver.ts:162-167`).
    - Each file goes through `readScorer`. A failure is added to `invalid` and the loop continues (`:328-333`).
    - Outside a dry run, override files of default scorers with no team file are removed (`:395-398`).
    - `invalid` is sorted by file (`:401`), and each diagnostic is logged as a warning (`:404`). The summary logs `Would cache N scorer(s)` under a dry run (`:407-408`), or `Synced N scorer(s)` when files were written (`:409-411`). It returns the result (`:413`).
- `src/scorers/results.ts` statistics: only the constants and exports were read.
- `src/scorers/run-judging.ts` (read in full, `:1-208`). Read only: nothing here opens or closes a mark (header `:2-3`).
  - `Unlabelled` (`:27-34`) has seven kinds. `startedWhy` (`:46-62`) maps an open, waiting, lapsed or failed mark to `judging`, `waiting_ci`, `lapsed` or `failed`. `unlabelledOf` (`:65-73`) returns nothing for a labelled mark. For an unmarked or expired mark it returns `not_sampled` when the scorer is not sampled, else `queued` or `expired` (`:70-72`).
  - `samplingOf` (`:76-81`) takes the sampling rate from the team pin, which is 0 without one. A step with `scorers.sampling: all` samples every pass (`:80`). `scoreRunsBySubject` (`:84-95`) keys root score runs of `SCORE_WORKFLOW` by their `subject` input, oldest first (`:87-92`).
  - `addUnlabelled` (`:107-122`) adds an unlabelled entry for each scorer that has a state and no label. It collects a failed judge call's usage (`state.usage`) for each failed mark whose code is not `check_could_not_run` (`:115`). `expiresAt` is `updatedAt` plus `MARK_WINDOW_MS` (`:127`).
  - `withPins` (`:152-168`) reads the team pin (`RunScorers.of`) only when a scorer is unmarked or expired (`:153-159`). On a failed read it keeps the passes and uses no pins (`:161`). Otherwise it keeps the scorers the pin names (`:163-167`).
  - `RunJudging.of` (`:172-194`) reads the labels of the runs, the mark states and the run list in parallel (`:177-181`). `RunJudging.total` (`:197-207`) adds each failed judge call's tokens to the stored scoring total (`:200-204`).
- `src/scorers/score-subjects.ts` (read in full, `:1-202`). Its header (`:2-5`) names the verbs `--run`, `--calibration` and `--lapsed`.
  - `callerPrefix` (`:30-38`) returns the step path of the calling attempt's leased step, without its last segment, when the calling attempt is in this run. `isWithin` (`:41-43`) matches a step or a step inside it.
  - `isLeftToLapsed` (`:54-56`) takes a pass that has ended or that `PassScoring.started` marks as started by teamai-score.
  - `unplannedOf` (`:63-88`) reads the pins only once a pass has an unmarked scorer (`:68-80`). A scorer is listed when it is sampled (`:82`). `expiredUnmarked` (`:91-95`) lists the passes of runs older than 14 days that `live` does not hold.
  - `listedKeys` (`:98-105`) returns nothing when the staged evidence is not ready (`:99`), the run cannot be found (`:100-101`), or the run is older than 14 days (`:102`).
  - `ScoreSubjects.settled` (`:116-122`) drops passes that still await a listed scorer with an unmarked state. `ofRun` (`:128-141`) lists the passes of `start: workflow` steps, filtered to a step and the steps inside it when `step` is given. `calibration` (`:147-156`) returns `planOfRun` failures as refusals and otherwise `calibrationSubjects`.
  - `lapsed` (`:165-201`) first removes the evidence of settled closed passes (`:166-168`), then the evidence of expired unmarked passes (`:182`). It then adds the unplanned passes (`:177-179`), and the restartable marks (`:184-198`). A `waiting` CI mark is skipped while `isCiWaitOver` is false (`:191`). A session scorer that its pins no longer hold is skipped (`:195`). The result is sorted by subject (`:200`).
## Resources (41 files)

Resource handlers and converters. Team-repo paths are relative to the team repo root; install paths are per scope (see `src/resources/delivered-folders.ts`).

### src/resources/agent-folders.ts

- `deliver` throws when the agent folder is not deliverable: `src/resources/agent-folders.ts:53-56` (message ends "is not delivered", advises keeping only regular files).
- User-scope agent folders get a one-time warning for tools whose reach is `copy` when there is no worktree root: `:58-63`, through `warnOnce`.
- `prune` returns early when `<delivered root>/agents` holds no directory: `:83`. It keeps folders named by the copies of tools (`namedBy`, `:84`) and the kept agents (`:85`).
- Export `AgentFolders` (`:139`) with `isFolder`, `pathOf`, `render`, `origin`, `deliver`, `prune`, `namedBy`, `isDelivered`.
- Callers: `src/pull.ts:1565` (dynamic import); `src/resources/agents.ts:7` (import).

### src/resources/agent-format.ts

- `AgentFileExtension` = `.agent.md`, `.md`, `.toml`, `.json` (`:18`); `AGENT_FILE_EXTENSIONS` (`:26`) lists them. Scanners and deleters use the list so a removal clears a name on every tool (`:20-25`).
- `agentStemFromFilename` strips the first matching extension and returns null otherwise (`:32-38`).
- `agentFileExtensionForTool` (`:40-53`): copilot writes `.agent.md` (`:42-43`); codex, codex-internal and tcodex write `.toml` (`:44-47`); kiro writes `.json` (`:48-49`); every other tool writes `.md` (`:51`).
- `parseAgentYaml(content, filename)` (`:145-`) returns `{ ok: false, reason }` for a YAML parse error (`:151`), a non-mapping (`:158`), and a missing or blank `name` (`:164`), `description` (`:167`) or `instructions` (`:170`). A non-string `model` is refused with a message to remove it (`:176`) [this line was grepped, not Read].
- Callers: `src/review-branch.ts:48` (imports `parseAgentYaml`, `ToolName`); `src/pull.ts:47` (imports `AGENT_FILE_EXTENSIONS`).

### src/resources/agents.ts

- **Canonical content source for pull:** the new format is `team-repo/agents/<name>.yaml`, rendered per tool on pull (src/resources/agents.ts:99).

- Importers (grep of `agents.js`, non-test): eight files, including `src/pull.ts:30` (`removedAgentOrigin`, `reportHeldAgents`, `updateJoycodeAgentIndex`), `src/push.ts`, `src/builtin-agents.ts`, `src/uninstall.ts`, `src/doctor-agent-models.ts` and `src/doctor-delivery.ts`.

- `ownedAgentDirectories(localConfig, active)` (`:112-121`): returns undefined when `active` is null (`:116`); otherwise the declared directories among the team's `agents/` namespaces (`:118-120`).
- Self mode reads the project's active copy from `<projectRoot>/.teamai/agents` (`:335-336`); only `.yaml` and `.md` files count (`:343-346`).
- Exports include `AgentsHandler` (`:201`), `selectAgentsForDirectory` (`:144`), `resolveAgentsForDirectory` (`:182`).
- Callers: `src/builtin-agents.ts:82` (calls `ownedAgentDirectories`); `src/resources/desired.ts:26` (imports `ownedAgentDirectories`, `resolveAgentsForDirectory`).
- **Writes** (`:1032-1045`): a render is written after `ensureDir` (`:1032`) with `writeFile(dest, render.content)` (`:1043`). For a rendered spec, same-stem sibling files with other extensions are removed first (`removeStaleAgentSiblings`, `:1039-1041`). A legacy `.md` keeps its siblings, since they are the member's (`:1034-1038`). After each write the JoyCode index is updated (`:1045`). A merged YAML spec is written to `<teamDir>/<name>.yaml` (`:888-891`).
- **Removal guard** (`:1220-1240`): a link is never deleted (`:1224`). A root copy that `ownsAgentCopy` does not own is kept with a warning (`:1227-1230`). Any other copy is removed through `removeDelivered` (`:1234`), then its JoyCode entry is removed (`:1236`).
- **`ownsAgentCopy`** (`:2492-2500`) is false for a link (`:2495`). It is true for a built-in name or a file in `previous` (`:2497`). Otherwise it checks `isTeamaiCopy` against `removedAgentOrigin` (`:2499`). Callers: `src/uninstall.ts:1454`, `src/resources/agents.ts:1228`.
- **`agentOrigin`** (`:2423-2472`) lists the renders that prove a copy is teamai's: the spec with aliases resolved (`:2447`), the spec as written (`:2454`), and, for tools in `PRE_830_EXTRAS_TOOL` (`:2411-2413`), the base tool's render (`:2456-2460`). A built-in name adds `builtin` and a `shipped` render (`:2464-2468`).
- **`removedAgentOrigin`** (`:2475-2482`): a tool teamai renders no agents for gets the team agent's own bytes verbatim (`:2479`).
- **`renderWithModel`** (`:2527-2543`) replaces the spec's model only for an alias (`:2528`). The recorded model holds step, model, effort, source and, when replaced, the alias (`:2530-2538`). `sameAgentModel` (`:2564-2566`) compares step, model, effort and source, not the alias name.
- **`findTeamAgentFiles`** (`:2096-2112`) lists `<stem>.yaml` and `<stem>.md` in the root and each namespace directory (`:2099-2108`), recording the namespace when there is one (`:2106`). `listTeamAgentDirs` (`:1988`) returns the root and one namespace level, skipping unsafe segments (doc `:1982-1987`).
- **Holds** (`:1725-1737`, `reportHeldAgents` `:1784-1788`): a load failure holds only the tools it affects. `everyTool` is true when every targeted tool is held (`:1730`). `reportHeldAgents` drains `ledger.held` and counts the agents held for every tool (`:1785-1788`). A copy of a recorded model that the current render no longer names is listed as held while it exists (`:1637-1638`).
- **`updateJoycodeAgentIndex`** (`:1881-1976`) does nothing for a null sidecar (`:1886`). A sidecar that is not JSON, or whose `agents` is not an array, is kept with a warning and not written (`:1895-1903`). It removes only the TeamAI entry for `agentId` and keeps member entries (`:1919-1921`). A member entry for the same file wins (`:1925-1931`). A `remove` that leaves no entries and no member metadata deletes the file, through `removeDelivered` when a ledger is given (`:1939-1946`). An `upsert` takes `source` (`global` or `project`) from the scope (`:1959`), and `whenToUse` and `model` from the frontmatter (`:1967`, `:1969`). It sorts by `contentPath` (`:1973`) and writes the JSON (`:1974`).
- `copyRootField` (`:2118-2141`) throws `Unhandled agent field` for a field outside the known list (`:2139`). That is a compile-time guard.
- **Read in the completion pass, `:201-660`** (the `AgentsHandler` class head and `scanLocalForPush`):
  - `removedStems` (`:220-274`) returns the tombstones and adds a stem when its tombstone is `<namespace>/<stem>`, that namespace is delivered here, and no delivered agent is named it (`:236-241`, `:264-270`). It reads the placement records through `loadStateForScope` (`:226`).
  - `scanLocalForPush` (`:283-...`) reads `lastPullRev`, `lastInheritedPullRev`, `lastPullByWorkspace` and `pendingPushes` from the state (`:303-304`). `checkoutBases` takes the revisions from `resolveCheckoutBases` in `pull.js` (`:310-313`). An agent awaiting review in a pull request counts as placed (`:318-320`). A stem removed from the team logs a `[agents]` warning and is skipped as a new agent (`:322-330`).
  - Self mode reads canonical files directly from `<projectRoot>/.teamai/agents` (`:335-338`). A file whose tombstone is set is skipped (`:349`). A file in a retired root stem is skipped (`:351-354`). A root file whose record names a placement is pushed to that recorded path (`:368-384`). A copy that equals an older team version is refused with a `skipReason` (`:392-400`). An unchanged file is skipped (`:404`). Otherwise the item is `modified` when the base exists, else `new`, and `legacy` marks `.md` (`:406-413`).
  - Reverse parsing (`:432-506`): `installOf` and `builtinAgentsReplacedByTeam` (`:432-433`), the pull's recorded model and delivered hashes (`:434`, `:437`), and `resolveResourceNamespaces` (`:438`). A tool excluded by `isAgentExcluded` is skipped (`:461`). Built-in names count only when a team agent replaced them on record (`:477-480`), and a built-in copy matching the shipped render is skipped (`:482-485`). A copy pull delivered from a folder is skipped (`:493`). The remaining files are grouped by stem and tool (`:494-504`).
  - Candidate resolution (`:517-600`): the team sources come from `findTeamAgentFiles` (`:521`). Active sources are those in an owned directory (`:539-541`). The first non-empty group of active-namespace, recorded-namespace or root sources is used when namespaces are active (`:550-552`). Without namespaces, active sources are used, else recorded ones (`:550-551`). More than one candidate becomes an `Ambiguous agent` item with a `skipReason` (`:556-561`). A requested namespace that already holds the stem, and was never delivered here, becomes a `cannot be placed` item (`:574-582`). A stem that exists only in inactive namespaces, with no destination, becomes `needsDestination` (`:587-593`).
  - Canonical YAML (`:604-617`): a file that fails `parseAgentYaml` becomes an item with the skip reason `cannot read or parse canonical agent YAML` (`:608-612`). Unknown fields from the local file are kept (`:617`).
  - Per tool (`:622-645`): a tool the spec does not target is dropped (`:625-627`). A file equal to the current render, to the recorded-model render, or to its delivered hash is dropped (`:640-644`). An unresolvable model stops the item with `its model cannot be resolved` (`:647-653`).
- **Read in the completion pass, `:661-2707`** (the rest of `scanLocalForPush`, `pushItem`, `pullItem`, `removeItem`, the redeploy and cleanup passes, and the merge helpers):
  - Change test (`:661-682`): a new stem is a change (`:661-662`). For an existing team copy, each tool copy is compared with `agentContentEqual` (`:667`). A comparison error logs a warning and counts as a change (`:667-673`). That warning text is Chinese (`:669`), which breaks the English-only CLI output rule.
  - Recorded placement (`:686-695`): when the source is the recorded namespace and the team file has moved on since this checkout's bases (`recordedAgentMovedOn`, `:689`), the item is skipped with `staleRecordedAgentReason` (`:690-693`).
  - Representative source (`:699-710`): the tool copy with the highest mtime (`getFileMtime`).
  - Reverse parse (`:713-738`): each tool copy goes through `reverseByTool`. A read or parse failure sets a skip reason only for a canonical spec (`:723`, `:732`). Zero usable edits gives `could not reverse-parse any tool's agent file` (`:737-738`).
  - Merge (`:739-782`): a canonical spec merges through `mergeCanonicalEdits` (`:742-743`). Otherwise `mergeReverseResults` (`:744`). A conflict becomes the skip reason, joined with the drift notes (`:746-751`). Drift alone, with an unchanged spec, becomes a held item (`:753-763`). Otherwise the item is `modified` or `new`, with `mergedSpec`, `modelDrift` and `namespace` (`:766-782`). A failed merge falls back to a raw `.md` item (`:787-797`).
  - `scanTeamForPull` (`:813-861`): returns nothing without an `agents/` directory (`:816`). It reads `.yaml` and legacy `.md` files (`:824-826`) from the root and each namespace (`:841-843`). Agent folders become `folder: true` items with `AGENT.md` as the source (`:846-858`).
  - `pushItem` (`:869-921`): a skip reason is logged as `[agents] Skipped` and nothing is written (`:872-875`). The destination must stay under `agents/` (`:881-885`). A merged spec is written as `<name>.yaml` (`:887-895`). A direct copy keeps its source extension (`:901-907`). A superseded file is removed after its path is checked (`:911-918`).
  - `pullItem` (`:929-1063`): an unreadable source marks the ledger failed and warns (`:933-939`). A YAML parse failure logs `[agents] Skipped` and marks the ledger failed (`:948-956`). A model hold goes to the ledger, or is reported directly without one (`:961-972`). Legacy alias and Muse drop warnings are emitted once (`:974-998`). Rejected tools are logged and added to `toolsMissingAgents` (`:1002-1005`). When a folder delivery fails, the installed copies are kept and the ledger records failure (`:1007-1020`). Each tool write is preceded by `keepsEditedCopy` (`:1027-1030`) and `removeStaleAgentSiblings` for rendered specs only (`:1039-1041`), then `writeFile` (`:1043`), the JoyCode index update (`:1045`), the delivered hash and model record (`:1047-1049`), and the report (`:1052`). A write failure logs `Failed to sync agent` and is listed in `failed` and `toolsMissingAgents` (`:1054-1058`). `reportHeldCopies` reports held copies that still match the previous delivery (`:1062`, `:1070-1084`).
  - `publishedNameFor` (`:1097-1107`) returns the `<ns>/<stem>` published name only when the placement record's file still exists in the team repo (`:1104`).
  - `removeItem` (`:1118-1258`): it finds team files (`:1128`) and folders (`:1131-1132`), and removes them (`:1139-1143`). It writes a tombstone for the name given (`:1150`), and adds the bare stem only when the placement record matches (`:1156-1164`). In self mode it removes the canonical sources in `<projectRoot>/.teamai/agents` (`:1171-1196`). Tool copies are removed only when `ownsAgentCopy` says so, except links, which are never removed (`:1224`, `:1227-1231`). Other copies that are not tracked are removed with `removeDelivered` and their JoyCode entry is updated (`:1233-1237`). Folders are removed unless a copy directory names them (`:1245-1253`), and the record is saved (`:1255`).
  - `agentsToRedeploy` (`:1281-1319`): YAML agents only (`:1291`). A copy is redeployed when it is missing, when its recorded model differs, or when it is delivered and outdated (`:1299-1302`). An edited copy is kept rather than redeployed (`:1306`). An agent with no redeploys gets its holds queued (`:1315`).
  - `queueModelHolds` (`:1322-1331`) and `queueHolds` (`:1333-1347`) queue model holds for `pull --dry-run` and for pull.
  - `cleanupInactiveNamespaces` (`:1361-1446`): a conflicting resolution stops the pass (`:1382`). Built-in names are never inactive (`:1386-1388`). An unparsable replacement keeps the root agent it would replace (`:1393-1397`). A copy is removed only when it equals the expected or recorded render (`:1434`). Otherwise it logs `Kept agent` (`:1435`). Removal goes through `keepsTrackedCopy` and `removeDelivered` (`:1439-1440`), and the JoyCode index is updated (`:1442`).
  - `removeNowFolderCopies` (`:1456-1490`) returns when there is no previous ledger (`:1464`). A copy with a record that still matches is removed (`:1475`, `:1481`). A changed copy is kept with a warning (`:1476`). The folder note is shown once (`:1482`).
  - `resolveRenders` (`:1501-1526`) skips a spec rejected by `agentRejection` (`:1514`). Each destination is the tool directory plus the name and render extension (`:1522`), with its `agentOrigin` (`:1519`).
  - `agentToolDirs` (`:1537-1561`) lists tools with an agent format and a writable location. A tool that is not installed logs once (`:1552`).
  - `deliveryTargets` (`:1563-1570`) and `recordedDeliveryTargets` (`:1577-1587`) return the render targets, the second with recorded models. `rejectedTools` (`:1593-1607`) lists tools that reject a spec. `deliveryDestinations` (`:1617-1642`) returns `{ok:false}` for an unreadable or unparsable spec (`:1624`, `:1629`). Otherwise it returns the delivered paths plus the recorded paths that still exist (`:1634-1641`).
  - Helpers: `parsedSpec` (`:1644-1652`) and `parsesAsAgent` (`:1655-1661`). `renderedForTool` (`:1670-1699`) renders a legacy `.md` verbatim, for tools with `legacyAgentMd` only (`:1683-1687`). An unparsable or untargeted spec gives null (`:1691-1693`). A recorded model uses `renderWithModel` (`:1695`), else `renderResolved` (`:1696-1698`).
  - `modelHolds` (`:1706-1739`) groups targeted tools by unresolved reason (`:1713-1722`). A load failure gives one hold, with `tools` set only when not every tool is held (`:1730-1738`).
  - `heldForTool` (`:1742-1750`) is true when a targeted tool cannot resolve the model.
  - `aliasesForPull` (`:1766-1776`) caches the aliases per ledger in a `WeakMap` (`:1764`).
  - `reportHeldAgents` (`:1784-1789`) drains `ledger.held` and returns the number of agents held for every tool (`:1788`). `reportHeld` (`:1802-1820`) groups holds by tool set and reason, in English (`:1816-1818`).
  - JoyCode helpers (`:1829-1878`): the entry id is `teamai-` plus 8 hex characters of the SHA-1 of the content path (`:1829-1831`). `joycodeIndexVersion` falls back to `1.0.0` (`:1866-1868`). Paths in the index use forward slashes (`:1871-1873`).
  - `listTeamAgentDirs` (`:1988-1998`) returns the root and each namespace directory that is safe and not an agent folder. `listTeamAgentFolders` (`:2004-2017`) returns the agent folders at each level. `nowFolderFiles` (`:2026-2048`) returns, for each root folder, the stems and the note.
  - `recordedAgentMovedOn` (`:2064-2083`) reads the file at each base revision (`:2070-2074`), and at the add revision when a base is missing (`:2076-2080`). It returns true when any baseline differs from the current file (`:2082`).
  - `staleRecordedAgentReason` (`:2085-2089`) tells the member to run `teamai pull --force`, which the `pull` command defines (`src/index.ts:272`).
  - `mergeCanonicalEdits` (`:2173-2333`): a model alias is kept out of the deltas (`:2180`, `:2243-2281`). A differing proposal for the same field is a conflict (`:2190-2191`). Extras are compared per format (`:2305-2316`). Removing an inherited extras key is a conflict (`:2300-2302`). A Trae clash is a conflict (`:2326-2330`).
  - `modelDrift` (`:2339-2378`) builds the drift text. For a switched step it names `teamai models restore --agent` (`:2361-2362`).
  - `renderResolved` (`:2507-2520`), `withoutExtrasEffort` (`:2550-2558`) and `KEEPS_SPEC_MODEL` (`:2561`, the `extras` and `literal` steps) are the rendering helpers.
  - `deliveredAndOutdated` (`:2569-2573`): true when the copy's hash equals the delivered hash and its content differs from the render. `recordAgentModel` (`:2579-2592`) writes or clears a tool's record.
  - `warnAliasGone` (`:2599-2624`) warns when a removed alias now reaches tools as a literal model name. `warnLegacyAlias` (`:2630-2642`) warns when a legacy `.md` carries an alias.
  - `removeStaleAgentSiblings` (`:2649-2671`) removes a same-stem file in another format only when `judgeRemoval` marks it as teamai's. An edited one is kept with a warning (`:2657-2659`). A file that is not teamai's gets `describeMembersDirLeft` (`:2662-2664`).
  - `isLegacyAgent` (`:2680-2682`) is true for a `.md` source or an item marked `legacy`. `agentContentEqual` (`:2689-2706`) compares bytes for a `.md` or unknown format. For YAML it renders the team spec for the tool and compares it with the local bytes (`:2705`).
- **Coverage:** `src/resources/agents.ts` is read from `:201` to `:2707`, except the trivial lines `:2113-2117` and `:2141-2142`. Lines `:1-200` (imports, `AgentResourceItem` at `:56`, and the module-level selectors at `:112-199`) are read only where cited above, so `:1-111` and `:145-181` and `:183-200` are not read in this pass.

### src/resources/agy-plugin.ts

- Constants: manifest `plugin.json` (`:12`), teamai plugin name `teamai` (`:13`), servers file `mcp_config.json` (`:16`).
- `ensureAgyPluginManifest(mcpFile)` (`:19-24`) writes `{ name: 'teamai' }` beside the servers file unless a manifest already exists (`:22`).
- `removeAgyPluginManifest(mcpFile)` (`:31-`) acts only when the servers file is `mcp_config.json` in a `teamai` directory (`:35`); a manifest that is not teamai's is kept (doc `:26-29`).
- Callers: `src/mcp-reconcile.ts:95` (import); `:4109` (`ensureAgyPluginManifest`, Antigravity project scope); `:4686` (`removeAgyPluginManifest`).

### src/resources/agy-rule.ts

- `teamRuleToAgyRule` (`:21-29`): with `paths`, the front matter is `trigger: model_decision` and a description naming the globs (`:24-25`); without, `trigger: always_on` (`:26`).
- `AGY_RULE_FORMAT` (`:32-40`): extension `.md` (`:33`); previous render `verbatimRule` (`:39`).
- Callers: `src/resources/rule-format.ts:25` (imports `AGY_RULE_FORMAT`).

### src/resources/base.ts

- `TOMBSTONE_FILE = '.removed'` (`:12`).
- `ResourceHandler` is the abstract base (`:36`); `scanLocalForPush` is abstract (`:43-47`).
- `isToolInstalled(toolPath, baseDir?, rootSegment?)` (`:140-145`) checks that the tool's root exists under home or the given base; it does not create anything.
- `readTombstones` reads `<repo>/<type>/.removed` (`:151-160`) and returns an empty set when it is missing (`:155`).
- `addTombstone` (`:165-173`) adds the name, sorts, and writes the file.
- Callers: `src/resources/skills.ts:5` (imports `ResourceHandler`, `ScanForPushOptions`); `src/resources/agents.ts:9` (imports `PlacementRecords`, `ScanForPushOptions`).

### src/resources/codebuddy-rule.ts

- `teamRuleToCodebuddyRule` (`:18-26`): with `paths`, `alwaysApply: false` and a block list of quoted globs (`:21-22`); without, `alwaysApply: true` (`:23`). Doc comment `:12-17` explains the line-based parser.
- `CODEBUDDY_RULE_FORMAT` (`:29-36`): extension `.md` (`:30`); scope fields `alwaysApply`, `paths` (`:34`).
- Callers: `src/resources/rule-format.ts:26` (imports `CODEBUDDY_RULE_FORMAT`).

### src/resources/copilot-instructions.ts

- `ALL_FILES_GLOB = '**'` (`:5`).
- `teamRuleToCopilotInstructions` (`:12-21`): `applyTo` is the team's `paths` joined, or `**` when there are none (`:18`).
- `mergeCopilotBodyIntoTeamMd` (`:28-43`) replaces only the body and keeps the team's front matter; the doc comment (`:23-27`) says `applyTo` must never replace `paths`.
- `COPILOT_INSTRUCTIONS_FORMAT` (`:55-61`): extension `.instructions.md` (`:56`); scope field `applyTo` (`:60`).
- Callers: `src/resources/rule-format.ts:66` (table entry `copilot-instructions`).

### src/resources/cursor-mdc.ts

- `teamRuleToCursorMdc` (`:73-75`) renders the front matter from the team rule's data.
- `globs` is written with `JSON.stringify` so a glob starting with `*` does not become a YAML alias (`:60-63`).
- `CURSOR_MDC_FORMAT` (`:78-84`): extension `.mdc` (`:79`); scope fields `globs`, `alwaysApply` (`:83`).
- Callers: `src/resources/joycode-rule.ts:1` (import); `src/resources/rule-format.ts:28` (imports `CURSOR_MDC_FORMAT`).

### src/resources/delivered-copies.ts

- `CONTRIBUTORS` and `SKILL.md` names (`:47-48`). `CONTRIBUTORS` is not a change for push (`:46`).
- `classifyCopy(files)` (`:56-63`): no file on disk means `write` (`:57`); a copy is kept only when a file has a recorded hash that differs from both disk and the next write (`:58`, `:60`). `teamChanged` is set when the team's next content differs from the record (`:62`).
- `CopyVerdict` (`:40-44`): `write`, `keep` (with `teamChanged`), `member` for a file with no provable record.
- `DeliveryLedger` (`:66-99`) is the per-pull record: `previous`, `hashes`, `kept`, `members`, `otherRecords` (`:80`), `agentModels`, `held`, `failed`, `toolsMissingSkills`, `toolsMissingRules`, and more. `otherRecords` never makes a file teamai's (doc `:74-79`).
- Callers: `src/builtin-agents.ts:10` (imports `contentHash`, `forgetDelivered`, `keepsTrackedCopy`, `DeliveredHashes`, `DeliveryLedger`); `src/skill-use.ts:24`.

### src/resources/delivered-folders.ts

- `PATH_VARIABLES` maps folder type to variable: `TEAMAI_HOOK_DIR`, `TEAMAI_RULE_DIR`, `TEAMAI_AGENT_DIR`, `TEAMAI_MCP_DIR` (`:44-49`).
- `DELIVERED_DIR = 'delivered'` (`:52`).
- `root(localConfig, type)` (`:55-59`) returns the worktree's delivered dir when there is one, except that a hook folder outside self mode goes to the data home (`:58`).
- `worktreeRoot` (`:62-66`): self mode uses `<repo>/delivered` (`:63`); a project scope uses its checkout (`:65`); otherwise null.
- `checkoutRoot(checkout)` = `<checkout>/.teamai/delivered` (`:69-71`).
- `pathOf(localConfig, ref)` (`:74-76`) = `<root>/<type>/[<namespace>/]<name>`.
- Writes use the executable bit: mode `0o755` or `0o644` (`:254`). Leftover versions are removed (`:270`).
- Callers: `src/resources/rule-folders.ts:11` (imports `DeliveredFolders`, `DeliveredFolderRef`, `FolderDelivery`); `src/resources/agent-folders.ts:8`.

### src/resources/desired.ts

- `buildRolePullContext(localConfig)` (`:47-`) is the role context for the resource layer. Its callers include pull, doctor and the dashboard, plus `instruction-targets`, `builtin-agents`, `tags`, `benchmark/team-without` and the dashboard resource modules (`src/resources/desired.ts`, `src/resources/rules.ts`, `src/dashboard/*`). Recall and contribute do not call it.
- It lists `skills/` and each namespace directory of it (`:62-65`); it checks for `docs`, `rules` and `skills` in the team repo (`:599-604`).
- Callers: `src/builtin-agents.ts:71` (call); `src/instruction-targets.ts:173` (dynamic import).

### src/resources/docs.ts

- `resolveDocsDestination(teamConfig, localConfig)` (`:24-34`): in a project scope, a `~/` path is taken under the project root (`:27-28`); other paths are expanded and resolved against the base directory (`:31-33`).
- Docs search whitelist: owner `delivered` (`:45`) and the line `!/docs/**` (`:46`). The file is `<projectRoot>/.teamai/.ignore` (`:73`) and the mirror is `<root>/.teamai/docs` (`:72`).
- `keepDocsSearchWhitelist` (`:68-93`) writes the block only when the feature is enabled, the install is not self mode, and the docs destination is the mirror (`:77-79`). A failure is described rather than thrown (`:88-90`).
- `editDocsSearchWhitelist` (`:118-148`) leaves a git-tracked file as committed (`:137`), and throws `another teamai command held it past the wait` when the lock times out (`:143-144`).
- `removeDocsSearchWhitelist` (`:100-108`) is the uninstall path.
- Callers: `src/uninstall.ts:72` (import `resolveDocsDestination`), `:1916`; `src/pull.ts:33` (imports `keepDocsSearchWhitelist`, among others).

### src/resources/env-key.ts

- `ENV_KEY_RE = /^[A-Za-z_][A-Za-z0-9_]*$/` (`:10`). The comment (`:5-8`) says the write side rejects exactly what the read side skips.
- `envTable` (`:17-23`) builds a null-prototype record so `__proto__` cannot hit the prototype setter (doc `:13-16`).
- Callers: `src/env-commands.ts:6` (imports `ENV_KEY_RE`, `envName`, `envValue`); `:87` (rejects a key that fails `ENV_KEY_RE`).

### src/resources/env-loader.ts

- `envLoaderPath()` = `<teamai home>/env-loader.sh` (`:29-31`); `envExecBashEnvPath()` = `<teamai home>/env-exec-bash-env.sh` (`:34-36`).
- `writeEnvExecBashEnv` writes the script only when it differs from what is on disk (`:114`).
- Env scopes directory `<teamai home>/env-scopes` (`:128`).
- A project path with a tab or newline throws, since it cannot be registered (`:184`).
- Pending marker `teamai-env-pending` is written (`:267`) and removed (`:273`) around env routing [the enclosing function was not Read].
- Callers: `src/uninstall.ts:1892` (dynamic import), `:1898` (`envLoaderPath()`).

### src/resources/env.ts

- `parseEnvYamlDocument` path: a YAML parse error returns `{ ok: false, reason }` (`:88`); a file without variables returns `declares no variables` (`:93`); success returns entries and unknown keys (`:98`) (`:78-99`, the env YAML reader).
- `SOURCES_ENV_SH` regex (`:334`) detects a shell profile that sources `env.sh`.
- The user `env.sh` is `<teamai home for user>/env.sh` (`:345`).
- `readEnvBackup(localConfig)` (`src/resources/env.ts:250`) reads the env backup that the last pull wrote, at `getEnvBackupPath` (`src/types.ts:3990`). The backup is a JSON object, or the older form with one `KEY=value` per line. It returns an empty table before a pull or when the file is missing, and throws when the file cannot be read or starts as JSON and does not parse. `unknownEnvVariableKeys` (`:60`) is also exported.
- Callers: `src/env-resolution.ts:15` (imports `envEntryReader`, `parseEnvFileKept`, `readEnvBackup`, `EnvVariable`).

### src/resources/folder-files.ts

- `FolderFile` (`:6-10`): path, executable bit, bytes. `FolderFileProblem` (`:13-16`): `symlink` or `unreadable`.
- `read(dir)` (`:28-50`): hidden entries are skipped (`:42`); a symlink makes the folder invalid (`:48`), so nothing outside it is read (doc `:25-26`). A missing entry is `unreadable` (`:47`).
- Export `FolderFiles` (`:82`) with `read`, `describe`, `text`.
- Callers: `src/resources/rule-folders.ts:12` (imports `FolderFile`); `src/builtin-rules.ts:13` (imports `FolderFiles`, `FolderFile`).

### src/resources/hooks.ts

- `HooksYamlSchema` (`:58`); `teamHooksYamlPath(repoPath)` = `<repo>/hooks/hooks.yaml` (`:81-83`).
- `parseHooksFile` (`:91-103`): a missing top-level key (`:96`) or a parse error (`:102`) returns `{ ok: false, reason: "<path> does not parse: ..." }`.
- `deliverHookFolders` (`:536-542`) syncs hook folders with `prune: false` (`:540`) and saves the delivery record (`:541`).
- `pruneHookFolders` (`:549-556`) keeps folders named by installed entries (`:552`) and prunes the rest (`:554`).
- `HooksHandler` (`:565`) is the handler; per its comment (`:558-563`), the injection runs in `pull.ts`, so `pullItem` is a no-op.
- Callers: `src/status.ts:28` (imports `readDefaultHookReplacements`, `resolveTeamHookEntries`); `src/hooks-cmd.ts:7`; `src/doctor.ts:47`.

### src/resources/index.ts

- `handlers` (`:25-33`) maps each resource type to its handler: `claudemd`, `learnings`, `wiki`, `workflows`, `prompts`, `scorers`, `benchmarks` among them.
- `getHandler(type)` (`:36-38`) returns the typed handler; `getAllHandlers()` (`:40-42`) lists all.
- Callers: `src/push.ts:21` (imports `getHandler`); `src/resources/index.ts` itself is the registry.

### src/resources/inherited-folders.ts

- Export `InheritedFolders` (`:75`) with `merge`, `inheritanceOf`, `describe`, `strayMessage`. `merge` (`:42`) takes the team files and teamai's files: a team file whose language family teamai's folder lacks is a stray and is left out, unless the team also replaces the marker; each other team file replaces teamai's files of its family; the result is sorted by path. `inheritanceOf` (`:58`) returns null when every file is the team's. `describe` prints the own and inherited counts, and `strayMessage` gives the message pull prints.
- Callers: `src/status.ts:29` (imports `InheritedFolders`, `FolderFileLayer`, `Inheritance`); `src/builtin-rules.ts:14`; `src/resources/hooks.ts:19`.

### src/resources/joycode-rule.ts

- `teamRuleToJoycodeRule` (`:24-32`): globs unquoted with `alwaysApply: false` (`:28`), otherwise `alwaysApply: true` (`:29`). Brace globs are expanded (`:25`).
- `joycodeQuotedGlobsWarning(file, rawCopy)` (`:39-46`) returns a warning when the copy keeps quoted `globs`, since JoyCode matches the quotes.
- `JOYCODE_RULE_FORMAT` (`:49-57`): extension `.mdc` (`:50`); `previousRenders` includes the Cursor render (`:56`).
- Callers: `src/resources/rules.ts:14` (imports `joycodeQuotedGlobsWarning`); `:1993` (call).

### src/resources/kiro-steering.ts

- `teamRuleToKiroSteering` (`:20-28`): `inclusion: fileMatch` with a `fileMatchPattern` list when paths exist (`:23-24`); `inclusion: always` otherwise (`:25`). A namespaced rule is written flat (doc `:16-18`).
- `KIRO_STEERING_FORMAT` (`:31-36`): extension `.md` (`:32`).
- Callers: `src/resources/rule-format.ts:30` (imports `KIRO_STEERING_FORMAT`).

### src/resources/layered-entries.ts

- `parseMarker(content, markerPath, schema)` (`:64-83`) returns the fields and the unknown keys, or `{ ok: false, reason }` with `does not parse` for a schema or parse failure (`:74`, `:81`).
- `LayeredEntries` export (`:285`) with `resolve`, `readPlace`.
- Callers: `src/review-branch.ts:52` (imports `LayeredEntries`, `LayeredEntryType`); `src/resources/mcp.ts:15` (imports `parseMarker`, `readMarkerFolder`).

### src/resources/marketplace.ts

- `MARKETPLACE_PATH = '.codebuddy-plugin/marketplace.json'` (`:21`); `SKILL_MD` (`:22`).
- `refreshMarketplace(repoPath)` (`:80-83`) returns false and does nothing when the file is missing.
- Only entries with `strict: false` are auto-managed (`:18`, doc `:70-71`). The description comes from each `SKILL.md` front matter (`:55-67`).
- Callers: `src/push.ts:1036-1037` (dynamic import and call).

### src/resources/mcp-format.ts

- `DSH_SERVER_NAME_RE = /^[A-Za-z0-9_-]{1,32}$/` (`:29`).
- `COPILOT_ALL_TOOLS = '*'` (`:43`).
- Placeholder patterns: `BEARER_PLACEHOLDER_RE` (`:144`), `WHOLE_PLACEHOLDER_RE` (`:147`), `PLACEHOLDER_RE` for `${VAR}` (`:184`).
- `DSH_MCP_PLUGIN = '@deepseek-ai/dsh-mcp-client'` (`:26`) is the plugin identity. `dshMcpPatchId` (`:32`) returns `teamai-mcp-<server name>`. `renderDsh` (`:453`) builds the entry: the plugin name, that id, and a config with the command, args and env for a stdio server, or the url and headers for a remote one, plus `toolCallTimeoutMs` when the server sets a timeout (`:470`).
- Callers: `src/mcp-reconcile.ts:44` (imports `DSH_MCP_PLUGIN`); `:984` (compares a patch item's `name`).

### src/resources/mcp.ts

- `McpYamlSchema` (`:53`).
- `parseTeamMcpServers(content)` (`:94-98`) returns null when the file does not parse, and the server list otherwise (`:97`).
- `readTeamMcpFile` (`:101-110`) returns `{ ok: false, reason }` with `does not parse` for a bad file (`:107`), and null when the file is absent (`:109`).
- `TEAM_MCP` layout reads `mcp.yaml` (`:158-160`).
- Callers: `src/status.ts:26` (imports `TEAM_MCP_ENTRIES`, `teamMcpDef`); `src/mcp-reconcile.ts:48` (imports `parseTeamMcpServers`, among others); `src/env-advisories.ts:10`.

### src/resources/omp-rule.ts

- `teamRuleToOmpRule` (`:20-32`): with `paths`, `description` (from the first heading or a neutral line, `:39-50`) and a `globs` list (`:26-27`); otherwise `alwaysApply: true` (`:29`).
- `OMP_RULE_FORMAT` (`:53-`): extension `.md` (`:54`). Oh My Pi reads `.omp/rules` only in the session's start directory (doc `:16-18`).
- Callers: `src/resources/rule-format.ts:31` (imports `OMP_RULE_FORMAT`).

### src/resources/opencode-config.ts

- `opencodeProjectConfig` path is `<projectRoot>/.opencode/opencode.json` (`:53`).
- `opencodeContextReference(contextFile, scope, projectRoot)` (`:286-295`): user scope writes the config beside the context file (`:288`); project scope writes the project config with a path relative to the project (`:291-294`).
- `opencodeV1ClaudeFile(home)` = `<home>/.claude/CLAUDE.md` (`:302-304`), the file OpenCode V1 loads when its own user `AGENTS.md` is absent (doc `:297-301`).
- Callers: 7 non-test files import the module (file-level match), among them `doctor-delivery.ts`, `instruction-targets.ts`, `local-agent.ts`.

### src/resources/places.ts

- `RECORDED = ['skills', 'rules', 'blocks', 'agents']` (`:28`), the resource kinds whose tool locations are recorded.
- `placesOf(install, host)` (`:51`) reads where each tool took each resource; `recordPlaces` (`:204`) writes it at the last full pull.
- Callers: `src/pull.ts:45` (imports `placesOf`, `placesRecordOf`, `placesUnmoved`, `recordPlaces`, `PlacesRecord`, `SessionToolHomes`).

### src/resources/qoder-rule.ts

- `teamRuleToQoderRule` (`:23`) takes the team rule's `paths` (a list, or a comma-separated string), expands braces and drops duplicates (`src/resources/team-rule.ts:126`, `:147`). With globs it writes `trigger: glob` and `glob: <list>`; with none, `trigger: always_on`. The body is the team rule's body with outer whitespace trimmed (`src/resources/team-rule.ts:96-98`).
- `QODER_RULE_FORMAT` (`:34`): extension `.md` (`:35`).
- Callers: `src/resources/rule-format.ts:32` (imports `QODER_RULE_FORMAT`); the table entry `qoder` is at `src/resources/rule-format.ts:68` (verified by Read).

### src/resources/skills.ts

- Importers (grep of `skills.js`, non-test): seventeen files, including `src/push.ts`, `src/status.ts`, `src/source.ts` (`:28`), `src/builtin-skills.ts`, `src/uninstall.ts`, `src/local-agent.ts`, `src/skill-cmd.ts`, `src/review-branch.ts`, `src/agent-skills.ts`, `src/utils/pre-push-sync.ts`, `src/pull.ts` and `src/dashboard/improvement.ts`.

- Constants: `CONTRIBUTORS` (`:38`), `SKILL.md` (`:39`), and `CODEX_TOOL = 'codex'` (`:40`).
- `readsCodexSharedSkills(tool)` (`:43-45`) is true when the base tool is `codex`, so a Codex build reads the shared `.agents/skills` directory.
- `mayDeleteSkillCopy(localConfig, skillDir)` (`:48-53`) allows a delete only when the skills directory guard allows it (`:49`). Otherwise it warns and returns false (`:50-52`), using `describeOutsideSkillLink` (`:55-57`), which says the skills directory is a link that leaves this checkout.
- `holdsTeamSkillCopy(sharedDir, repoPath, previous)` (`:99-109`) lists the team's skill names (`:100`) and returns true when a shared-directory copy of one is recorded in the ledger or is teamai's copy (`:106`).
- `resolveSkillDestination` (`:155-163`) decides Codex's copy destination: the shared `.agents/skills/<name>` only when a copy there is teamai's, else the tool's own directory (doc `:150-154`).
- Codex conflict handling (`:250-269`): when Codex's own copy is moved to the shared directory, a different copy yields a warning that names both paths (`:267-268`). The removal branch is guarded by `keepsTrackedCopy` and `mayDeleteSkillCopy` (`:269`).
- `skillOrigin(repoPath, name)` (`:290-294`) returns the copy-origin record for a skill, with `SKILL.md` and the single-file form `<name>.md` as alternatives (`:293`).
- `ensureSkillFrontmatter(skillDir, skillName)` (`:316-325`) leaves a malformed frontmatter unchanged and warns (`:324-325`).
- `readTeamSkillIndex(repoPath, scopedNamespaces)` (`:920-927`) builds the index of team skills, keyed by name, for a push scope.
- `SkillsHandler` (`:1105-1106`) has `type = 'skills'`. `scanLocalForPush` (`:1116-1119`) reads the team skill index, and the delivered skill sources through a dynamic import of `desired.js` (`:1121`). Tombstones are read at `:1124`. Ambiguous names are quarantined (`:1127`).
- **`readTeamSkills`** (`:428-479`) surveys the `skills` layout in the legacy namespace form (`:429`). It keeps every folder definition, and a file definition only when `TeamSkillSource.isDescribed` accepts it (`:435`, file-form skills only). Two definitions with the same place are both reported as invalid and neither is delivered (`:446-454`). Folders under `skills/<namespace>/` that are not skills are listed as `notSkills` (`:465-476`). Returns `{ skills, notSkills, diagnostics }` (`:478`).
- **`scanTeamRepoNamespaces`** (`:491-493`) returns the distinct namespaces of the skills `readTeamSkills` found.
- **`resolveSkillNamespaces`** (`:511-523`) returns `[]` with no primary role (`:512`). A missing roles manifest falls back to the role ids (`:520`). A manifest that exists but does not parse is rethrown (`:523`), per the doc comment at `:505-510`.
- **No-role skill skip (`sharedFirst`):** with no role, `sharedFirst` (`src/resources/desired.ts:307`, called at `:415`) keeps one skill per name: the root copy, else the namespaces in name order. Each namespaced copy it drops goes into `shadowed`. Pull prints one warning per dropped copy through `describeShadowedSkill` (`src/pull.ts:899-909`, printed at `:2770`). The warning names the roles that would receive the dropped copy. If no role receives it, it says so and asks for a rename in the team repo.
- **`readPushIgnoredSkills`** (`:495-503`) reads `getPushignorePath()` and returns its trimmed non-blank lines as a set. A missing file gives an empty set (`:498`).
- **`ensureSkillFrontmatter`** (`:316-334`) returns `false` for a missing or empty `SKILL.md` (`:318-320`). A malformed frontmatter is left unchanged with a warning (`:324-327`). Otherwise the repaired file is written (`:333`).
- **`pushSkillFile`** (`:1088-1103`) reads the local `SKILL.md` and throws `<sourcePath> has no SKILL.md to push to <relativePath>.` when it is absent (`:1091`). Other files in the copy stay out, and a warning names them (`:1092-1099`). The team file is written with `withSkillFrontmatter(content, name)` (`:1101`).
- **`CONTRIBUTORS` write** (`:1412-1426`): after a copy into the team repo, `ensureSkillFrontmatter` runs (`:1412`). Then `localConfig.username` is appended to `CONTRIBUTORS` when it is missing, and the file is rewritten (`:1422-1424`).
- **Read in the completion pass, `:1-880`:**
  - Imports (`:1-35`) bring in the team-skill source (`:7`), the frontmatter helpers (`:30`), the delivered-copy judgements (`:31-35`), and the roles and projects manifests (`:21-27`).
  - `readsCodexSharedSkills` (`:43-45`) is true for a Codex build. `mayDeleteSkillCopy` (`:48-53`) refuses a delete that would go through a link that leaves the checkout, with `describeOutsideSkillLink` (`:55-57`).
  - `codexSkillConflictLine` (`:69-75`) is the message when Codex sees the member's `.agents/skills/<name>` and the team's copy. `sharedSkillsDelivered` (`:82-91`) is true when another tool writes into the shared directory. `holdsTeamSkillCopy` (`:99-110`) is true when the shared directory holds a team skill's copy, on record or by history.
  - `codexSkillsSplit` (`:122-147`) detects a split install: a recorded skill with a copy in the tool's own directory and none in the shared one, while the shared one holds a team copy. It returns true only when one of those skills is still delivered (`:146`).
  - `resolveSkillDestination` (`:155-203`): for Codex, the shared `.agents/skills/<name>` is used when it is absent (`:169`), or when its copy is teamai's (`:171`). Otherwise the configured directory is used, and a conflict is warned with `codexSkillConflictLine` when a source is given (`:173`). With a source, an identical duplicate in the configured directory is removed (`:189-193`). A link there is named and kept (`:187-188`). Different copies log `Codex skill conflict` (`:195`).
  - `skillTargetsFor` (`:230-280`) returns a resolver. Non-Codex tools get `<skillsDir>/<name>` (`:250`). For Codex, the shared destination is used when another tool delivers there, or a team copy is already there, and the shared copy is teamai's (`:261`). An earlier configured copy is removed when history proves it teamai's and it is not kept (`:264-272`).
  - `skillOrigin` (`:290-294`) names the proof of a team skill's copy: the `skills/**/<name>` directory, its `<name>.md` alternative, and the frontmatter render.
  - `appendFrontmatterFields` (`:297-305`) adds fields before the closing delimiter, keeping the existing text.
  - `ensureSkillFrontmatter` (`:316-337`) returns false for an empty `SKILL.md` (`:320`), or when its frontmatter is malformed, with a warning (`:324-327`). A repaired file is written (`:333`).
  - `withSkillFrontmatter` (`:344-372`) builds the frontmatter from the name and the first heading or line, when it is missing (`:348-352`). Missing `name` or `description` fields are appended (`:363-371`). Invalid frontmatter is returned unchanged (`:355`).
  - `extractDescriptionFromContent` (`:378-400`) uses the first heading, else the first line over 10 characters, cut to 80 characters (`:393-395`), else `<name> skill` (`:399`).
  - `TeamSkill` and `TeamSkillsRead` (`:403-420`) are the shapes. `readTeamSkills` (`:428-479`) reads the team repo through `Resources.survey` in the legacy namespace form (`:429`). A file-form definition is kept only when `TeamSkillSource.isDescribed` accepts it (`:435`); a folder is not checked there, and folder handling comes from the marker rule (`src/resources/resolver.ts:18`). Two definitions at one place are both reported invalid (`:446-454`). Folders in a namespace without a skill are listed as `notSkills` (`:469-476`).
  - `teamSkillItem` (`:482-488`) and `scanTeamRepoNamespaces` (`:491-493`) are the item and namespace helpers.
  - `readPushIgnoredSkills` (`:495-503`) reads the pushignore file lines, which are trimmed and non-blank (`:501`).
  - `resolveSkillNamespaces` (`:511-539`): with no primary role it returns none (`:512`). A missing roles manifest falls back to the role ids (`:523-525`). A manifest that exists but does not parse is rethrown (`:523`). A manifest that does not list the role falls back to the role ids (`:534-537`).
  - `resolvePushSkillNamespaces` (`:553-572`) takes the union of each delivered member's namespaces. It returns null when any member gets every namespace (`:564`). `resolveOwnPushSkillNamespaces` (`:574-597`) returns the role namespaces when there are no projects (`:578-581`), or null when no roles are set and every namespace is delivered (`:579`). Otherwise it adds the active project namespaces (`:584-596`). An unknown project falls back to the role half (`:591-593`).
  - `recordedOrigin` (`:606-612`) returns the one team copy whose history holds the recorded version, or undefined when there are zero or several (`:611`). `matchingRecordedOrigins` (`:623-637`) matches each copy through `isRecordedFromTeamSkill`. The exact line-ending match is tried first, then the normalized one (`:618-620`).
  - `createSkillPushItem` (`:655-695`) returns undefined and warns when a delivered copy has no proven origin, or is new (`:670-675`). The relative path is `skills/<ns>/<name>` or `skills/<name>`, with `.md` for a file skill (`:677-681`).
  - `warnUnprovenOrigin` (`:702-714`) and `warnOutOfScope` (`:721-727`) are the two skip messages. The second points to `teamai projects set` and `teamai roles set`.
  - `scanSkillsRecursively` (`:737-784`) finds `SKILL.md` directories. Hidden entries and `*-workspace` entries are skipped (`:755`). A shallow skill wins over a deeper one with the same name (`:766-768`).
  - `otherVersionFiles` (`:791-802`) lists the files of the other team copies of the same skill name.
  - `removeLeftoverVersionFiles` (`:816-849`) removes a file left in the install when it matches the recorded hash or another team version (`:831-832`). A file with no record and differing content is kept with a warning (`:835-840`).
  - `isPastSkillVersion` (`:859-880`) is true when each differing team file is an older version of its team file. A team file missing locally counts as a past version only when the active branch never added it (`:868-873`).
  - `CopyDestination` (`:888-905`) lists the outcomes of a push destination: `team` (proven or not), `openPr`, `new`, `unproven`, `shared`, `ambiguous`, `outOfScope` and `ambiguousOpenPr`. `TeamSkillIndex` (`:908-917`) holds the team skills by name, the active ones, all copies, legacy copies and blocked copies.
  - `readTeamSkillIndex` (`:920-997`): with namespaces, root skills are always kept (`:937-942`). An owned namespace skill replaces the root skill's destination, and the first namespace keeps a name (`:961-973`). Namespace skills outside the owned directories are kept as blocked copies (`:977-984`). In legacy mode every copy is kept and the root wins (`:987-993`).
  - `resolveDestination` (`:1014-1082`) decides in order: a delivery record that proves an origin (`:1031-1035`); several copies delivered by a workspace (`:1040-1051`); an unproven record (`:1053`); an open pull request's destination (`:1056-1071`), where several open PRs with no `role` match give `ambiguousOpenPr` (`:1062-1067`); legacy copies that are ambiguous (`:1075`); the team's active skill (`:1078`); and finally blocked copies, which are `outOfScope`, else `new` (`:1079-1081`).
  - `pushSkillFile` (`:1088-1103`) writes the `SKILL.md` of a file-kept skill and warns about the other files that stay out (`:1094-1099`). It throws when `SKILL.md` is missing (`:1091`).
  - `SkillsHandler.scanLocalForPush` (`:1116-1375`): the team index is read with `resolvePushSkillNamespaces` (`:1119`). A failure to read source ownership skips the whole push with a warning (`:1135-1138`). Each tool's skills are scanned recursively (`:1161`). A copy is skipped when it is tombstoned, push-ignored, a CLI-owned name, generated by a workflow (`generatedSkillAt`, `:1170`), quarantined, or owned by another source (`:1172-1183`). An unedited copy is skipped (`:1188`). A `unproven` or `ambiguous` destination warns (`:1195-1210`). An `outOfScope` copy warns, unless it is the requested path (`:1212-1215`). An `ambiguousOpenPr` copy is held with a `skipReason` (`:1217-1229`). A copy holding a member's link is refused for an existing skill (`:1234-1241`). A `new` copy becomes a candidate keyed by name (`:1243-1260`). A `shared` copy with diverged teams warns (`:1264-1270`). Each destination becomes a candidate keyed by `destination:<dir>` (`:1276-1350`), and the newest copy wins (`:1317`). Proven origins stay proven (`:1323-1325`).
  - `scanTeamForPull` (`:1378-1380`) returns the team skills as items. `pushItem` (`:1385-1412`) asserts the destination is under `skills/` (`:1388-1392`), and writes a file skill through `pushSkillFile` (`:1394`). A folder skill is copied with links skipped and warned (`:1396-1398`). Team files the source no longer has are removed, except `CONTRIBUTORS` (`:1402-1406`). Then `ensureSkillFrontmatter` runs (`:1412`) and the local user is added to `CONTRIBUTORS` (`:1414-1426`).
  - `resolveTargets` (`:1440-1489`): each tool's writable skills directory is checked against the skills guard (`:1461-1462`). A blocked directory is reported (`:1464-1474`). `ownsShared` is passed to `skillTargetsFor` (`:1476-1479`). A moved Codex copy forgets its old record (`:1483`).
  - `pullItem` (`:1502-1561`): a member's link at the destination is kept (`:1514-1520`). Blocking entries of another type are kept, and the rest is delivered (`:1523-1538`). Leftover versions are removed (`:1537`) and the frontmatter repaired (`:1538`). The record is written (`:1540`), with the delivered files reported (`:1543`). A `NotRegularFileError` on a team entry logs a persisted warning that nothing of the skill was copied (`:1548-1552`). Other failures log `Failed to sync skill` (`:1554`).
  - `removeItem` (`:1566-1674`): the skill's folder and `<name>.md` are the team sources (`:1575`). Each tool's copy is removed only when it is teamai's: by record, by the team's current version, or by history (`:1606-1619`). A built-in's name removes only the team's files (`:1611-1613`). Partly owned directories keep the member's files (`:1622-1633`). Team sources are removed (`:1638-1642`), a tombstone is written (`:1645`), and the record is saved (`:1671`).
  - `readContributors` (`:1679-1686`) reads the `CONTRIBUTORS` file, which is trimmed and non-blank.
- **Coverage:** `src/resources/skills.ts` is now read from `:1` to `:1687`. The helper ranges are described above. Lines `:1-35` are imports, read as listed.
- Callers: `src/source.ts:28` (imports `CODEX_TOOL`, `readsCodexSharedSkills`, `resolveSkillDestination`, `skillOrigin`, `skillTargetsFor`); `src/source.ts:1167` (calls `readsCodexSharedSkills`).

### src/resources/repo-resource.ts

- `placedCopy` (`:44-`): throws when git cannot read the author's copy or the placed copy (`:61-63`), and when the team's placed file changed after the author placed it (`:67-71`), so a push would overwrite that change.
- `scanRepoResourceForPush` (`:116`) checks each scorer folder marker (`:100`).
- The overwrite refusal for a scorer file that exists on the team repo but was never pushed (`:106-107`).
- Callers: `src/status.ts:32` (imports `listRepoFilesRecursive`); `:161` (uses it on `scorers/`).

### src/resources/resolver.ts

- `RESOURCE_LAYOUTS` (`:120-143`) gives each type its `dir`, `marker` and `fileName` rule. `workflows` inherits (`:121`); `hooks` has a name rule of lower-case letters, digits and hyphens (`:122`); `mcp` has a name rule (`:123`); `scorers` takes `.md` files except `README.md` (`:126`).
- Export `Resources` (`:685`) with `list`, `resolve`, `survey`, `pick`, `layer`, `walk`, `inherited`.
- Callers: `src/status.ts:31` (imports `markerFolderOf`, `RESOURCE_LAYOUTS`); `src/push.ts:35` (imports `folderPlacesOf`); `src/default-workflows.ts:6`; `src/uninstall.ts:75`.

### src/resources/rule-folders.ts

- `RESOURCE_MARKER` = `RESOURCE_LAYOUTS.rules.marker` (`:24`).
- `deliveredNames(localConfig)` (`:160-173`) walks `<delivered root>/rules` for directories that hold the marker, recursively for namespaces (`:169-170`).
- Export `RuleFolders` (`:241`).
- Callers: `src/builtin-rules.ts:15`; `src/uninstall.ts:74`; `src/resources/rules.ts:7`; `src/dashboard/layered-resources.ts:25`.

### src/resources/rule-format.ts

- `RULE_FORMATS` (`:63-`) is the per-tool table; entries include `cursor-mdc`, `joycode`, `copilot-instructions`, `kiro-steering`, `qoder`, `trae`, `codebuddy`, `omp` (`:64-71`).
- `ruleFileExtensionForTool(tool)` (`:189-191`) returns the format's extension or `.md`.
- `usesMdcRules(tool)` (`:194-196`) and `usesCopilotInstructions(tool)` (`:199-201`) check the extension.
- `RULE_FILE_EXTENSIONS = ['.instructions.md', '.mdc', '.md']` (`:357`).
- Callers: 19 non-test files import the module (file-level match), among them `builtin-rules.ts`, `doctor-delivery.ts`, `hook-handlers.ts`.

### src/resources/rules.ts

- Importers (grep of `rules.js`, non-test): fourteen files, including `src/pull.ts:31` (`ruleOrigin`, `rulesReceivingTools`), `src/status.ts`, `src/doctor.ts`, `src/init.ts`, `src/uninstall.ts`, `src/hook-handlers.ts`, `src/local-agent.ts`, `src/review-branch.ts`, `src/utils/pre-push-sync.ts` and `src/doctor-delivery.ts`.

- `RulesHandler` (`:70`) is the handler. Team rule directory `<repo>/rules` (`:80`).
- `readTeamRules(repoPath)` (`:1691`) and `rulesReceivingTools` (`:1762`) are exports.
- A rule source that cannot be read throws `Cannot read rule source` (`:300`, `:488`).
- Legacy rule copies are named by `stem` and `ext` (`:391`, `:519`).
- Callers: 14 non-test files import the module (file-level match), among them `cursor-user-rules.ts`, `dashboard/layered-resources.ts`, `doctor-delivery.ts`.
- **Team rule reader** `readTeamRules` (`:1691-1743`): walks the `rules` layout (`:1692`). Two rules with one name are both reported as problems and neither is delivered (`:1701-1703`). A rule named `teamai-context` is never delivered, and a folder of that name is a problem (`:1710-1713`). A `teamai-*` folder is a problem, except the recall rule folder (`:1720-1726`). A folder with a link or an unreadable file is a problem (`:1730-1734`). Its file variants are noted (`:1738`). Returns `{ rules, problems, folderNotes }` (`:1742`).
- **Writes:** a team rule's destination gets the merged body from `format.mergeBodyIntoTeam(raw, <current dest>)` (`:303`). A rule copy is written with `writeFile(dest, content)` (`:508`) unless the member owns the file, which is kept with a warning (`:493-498`), or a link is found with no ledger (`:502-505`). Edited copies are kept (`:507`), and the other `writeFile` sites are at `:602`, `:629`, `:1318`.
- **Unreadable source:** `readFileSafe` returning `null` throws `Cannot read rule source` at `:300` and `:488`. Each throw is written so an unreadable source never becomes an empty team rule (`:298-299`, `:486-487`). The `:488` throw is caught by the per-tool `try` (`:485`, `:559`), which logs `Failed to sync rule ... to <tool>` (`:559`).
- **`rulesReceivingTools`** (`:1762-1768`): a run-time channel counts when every gate is met (`:1766`). Other channels count when `writable(location)` is not null (`:1766`). An empty list means no rules surface is open for the rules.
- **`reclaimReservedRuleCopies`** (`:802-852`) handles the old `teamai-context` file of a tool. A link, a missing file, or a file that holds instruction blocks is skipped (`:822`). A copy counts as delivered when the ledger recorded its hash or a current render matches (`:823-829`). A tracked instruction file is emptied with `writeFile(file, '')` (`:842`). Any other delivered copy is removed through `removeDelivered` (`:849`). A tracked copy elsewhere is left alone (`:839`).
- **`ruleOrigin`** (`:1919-1926`) proves a copy with the tool's delivered renders. `ownsRuleCopy` (`:1946-1956`) is false for a link (`:1949`), true for a `previous` entry (`:1951`) or a built-in name (`:1953`), and otherwise uses `isTeamaiCopy` (`:1955`).
- **`isLegacyLayoutCopy`** (`:1966-...`) covers `.md` copies in a directory that reads only its own extension. Other files are kept silently (doc `:1959-1964`).
- **`teamRulesContext`** (`:2114-2120`) returns `Team rules (from teamai):` followed by the inlined rule text, or `null` when there is none (`:2119`).
- **Read in the completion pass, `:1-483`:**
  - Imports (`:1-49`) bring in the delivered-copy helpers (`:24-28`), the rule-format helpers (`:29-45`), `locate` and `writable` (`:48`), and `deliversEveryNamespace` (`:20`).
  - `LegacyRuleCopies` (`:52-62`) and `FlatCopy` (`:65-68`) are the shapes of older copies.
  - `scanLocalForPush` (`:79-273`): rule folders (`:84-85`) and their files are not rules. Tombstones are read (`:97`). A placed rule under `rules/<ns>/` maps back through the placement record, not the basename (`:107`, `:186-189`). Each tool's rules directory is scanned (`:129-249`). An excluded tool is skipped (`:139`). Names come from `teamRuleNameForFile` (`:156`). A tombstoned name, an `EXCLUDED_RULE_NAMES` name and a rule-folder copy are skipped (`:160-167`). A file inside a rule folder's path is skipped with a `warnOnce` (`:170-173`). A flat name with no delivery record is the member's own file and is skipped (`:178`). Native formats compare the body only (`:199-201`). A self-mode copy equal to an older team version is skipped with a warning (`:211-219`). Otherwise it becomes a `modified` candidate with the newest mtime (`:222-227`), or, when the team has no such file, a `new` candidate. A `new` candidate is skipped for a tool with its own format or a shared rules directory (`:233`). Candidates become items, with `namespace` taken from `rules/<ns>/` (`:252-270`).
  - `scanTeamForPull` (`:275-277`) returns `readTeamRules`. `pushItem` (`:279-310`) asserts the destination is under `rules/` (`:282-286`). A native-format source pushes only its markdown body, merged into the team file (`:296-303`). An unreadable source throws `Cannot read rule source` (`:298-301`). Other sources are copied (`:305`).
  - `ruleFormatOfSource` (`:317-329`) picks the deepest tool rules directory that contains the source.
  - `deliveryTargets` (`:339-418`): a folder's text is rendered with `RuleFolders.text` (`:350`). `localNameFor` gives the local name (`:352`). Each tool is skipped when excluded (`:359`), has no location (`:362`) or is not writable (`:364-367`, debug log). A flat-format tool gets a stem from `ruleStemsForTool`, and a name clash skips the target with a warning (`:373-388`). A target that shares the destination and content with another is merged into `sharedWith` (`:397-402`). `supersedes` and `movedFrom` are set when the name changed (`:411`, `:413`).
  - `receivedRuleNames` (`:425-430`) and `receivedRuleStems` (`:436-440`) resolve the rules this member receives through `resolveDesiredRules`.
  - `localNameFor` (`:451-473`): a basename equal to the name, or `teamai-context` (`TEAMAI_CONTEXT_RULE_NAME`), keeps the namespaced name (`:456`). A rule placed by this machine at the root keeps the bare name, unless the team's shared-root rule of that name exists and every namespace is delivered (`:462-472`).
  - `pullItem` (`:478-`) iterates the delivery targets (`:481`).
  - `pullItem` writes (`:484-564`): an unreadable source throws `Cannot read rule source` (`:486-489`). A `movedFrom` copy that the member wrote is kept with a warning that asks for `teamai pull --force` (`:493-498`). With no ledger, a link at the destination is kept with `describeMembersLink` (`:502-505`). A copy the member edited is kept, and the tool goes to `toolsMissingRules` (`:507-515`). Otherwise the file is written and its hash recorded (`:508-511`). The legacy `.md` copy of an older layout is removed when it is a teamai copy (`:519-524`). A superseded namespaced copy for a flat tool is removed only when its hash matches the record or the render, and kept with a warning when the member edited it (`:531-543`). A non-flat superseded copy is removed if it is on record or is a teamai copy, else named (`:544-553`). A failure logs `Failed to sync rule` and is listed in `failed` (`:557-561`).
  - `rerenderOutdatedCopies` (`:577-638`) rewrites each delivered copy that still holds the recorded bytes. A moved copy is written at its new path, and the old one is reclaimed (`:600-607`). With no record, a copy is rewritten only when it equals the team rule verbatim (`:612-618`). A copy with a record that differs from disk is kept (`:619-627`).
  - `publishedNameFor` (`:644-654`) returns the `<ns>/<stem>` name only when the placement record's file exists (`:651`).
  - `removeItem` (`:666-793`): the team rule file and any rule folder are removed (`:700-710`). Flat copies judged by `ownedFlatCopies` are removed when owned (`:712-716`), and named with a warning when edited (`:718-720`). The author's root copy of a placed rule is removed only when the placement record proves it (`:727-735`). A tombstone is written for the name given (`:744`). Each tool's rules directory is swept for the name and the bare name, skipping links (`:749-782`). A copy is kept with `describeMembersDirLeft` unless its history or render proves it (`:768-773`). Finally the rules are re-pulled with `resolveDesiredRules` and `pullAllRules` (`:787-788`), and the record is saved (`:790`).
  - `reclaimReservedRuleCopies` (`:802-852`): the old `teamai-context` copy in each tool's rules directory is skipped when it is a link, missing, or holds instruction blocks (`:822`). A copy counts as delivered when its recorded hash matches or `isDeliveredRender` matches (`:828-829`). A tracked copy at the instruction target is emptied (`:841-846`). Otherwise the copy is removed with `removeDelivered` and an `info` line is logged (`:849-850`).
  - `ownedFlatCopies` (`:854-860`) is the read-only list of flat copies, with the `edited` rule above. The rest of this range is read below.
  - `ownedFlatCopies` (`:862-885`): a flat copy is owned when the ledger's hash or the render matches (`:876-877`), and edited when the ledger holds a different hash (`:878-879`). Only deliveries with `movedFrom` count (`:873`).
  - `pullAllRules` (`:897-1170`): invalid rules and folder notes are warned once (`:906-908`). A `teamai-context` team rule is reported as not delivered (`:919-922`). Then `reclaimReservedRuleCopies` (`:924`), `reclaimLegacyRuleCopies` (`:927`), `activateOpencodeInstructions` (`:933`) and, when no rule is selected, `reclaimUnselectedTeamRules` (`:940-942`). Rule folders sync (`:947`), user rule files are written (`:950`), then each rule is pulled (`:955-957`). Placed root copies and rules of pending pushes are kept from the sweep (`:969-990`). The stale sweep (`:1003-1127`) skips excluded tools (`:1008`) and cleans only copies the ledger or the team history proves teamai's. A copy in a directory shared with the member's rules is removed only when it is unchanged since delivery, or it is a replaced root's copy that is still the rendered one (`:1030-1068`). A changed replaced copy is kept with a warning (`:1061-1065`). Otherwise `recordedUnchanged`, `judgeRemoval` and `historicalVersions` decide (`:1093-1121`). Empty directories are pruned (`:1126`). Rule folders are pruned unless a tool still holds a copy (`:1132-1152`). Legacy `TEAMAI_RULES` sections are removed from each tool's files (`:1155-1169`).
  - `removeStaleProjectSoulRules` (`:1178-1197`): in project scope, the teamai rules block in Hermes' `SOUL.md` is removed, unless a user-scope install exists (`:1182`). A failure logs a warning naming `teamai pull` (`:1193-1195`).
  - `syncUserRulesFiles` (`:1210-1291`): in project scope it runs only the Hermes cleanup and returns true (`:1217-1220`). In user scope the team rules are upserted into Hermes' `SOUL.md` (`:1231-1246`). For other inline tools, the team-rules block is injected or removed (`:1252-1288`). An unreadable config warns and marks the tool (`:1258-1263`). A write failure is warned and recorded in `toolsMissingRules` (`:1280-1287`). It returns whether every file was written (`:1290`).
  - `reclaimLegacyRuleCopies` (`:1308-1392`) rewrites an owned copy in place where the tool still reads that path, else removes it (`:1346-1355`). A missing destination is written (`:1366`). An edited copy with a record is adopted (`:1372-1381`). Kept copies produce `keptLegacyCopiesWarning` (`:1384`). The return value counts writes and removals (`:1391`).
  - `legacyRuleCopies` (`:1413-1497`) lists the copies in each `LEGACY_RULE_DIRS` entry for the scope (`:1434`). A directory is listed when a team `toolPaths` entry delivers there (`:1438-1442`), or, for a tool that copies into it, when its marker exists and the tool is not excluded. Each team rule's name and local name are checked (`:1455-1471`). A copy is `owned` when it is on record or a delivered render, else `edited` (`:1470`). Tombstoned names count only on a recorded hash (`:1475-1480`). The built-in `teamai-recall` file is counted (`:1486-1490`).
  - `activateOpencodeInstructions` (`:1507-1545`) reconciles OpenCode's `instructions` globs, unless the rules are delivered by the plugin (`:1518`). A config that cannot be updated is warned, and the retired glob is removed only after the new one is listed (`:1532-1544`).
  - `opencodeInstructionsTarget` (`:1560-1610`) returns null when OpenCode is excluded or not installed (`:1565-1571`). In project scope it uses the project's `opencode.json` (`:1577-1582`). In user scope it collects delivery directories and team directories, including those at pulled revisions (`:1589-1607`).
  - `reclaimUnselectedTeamRules` (`:1626-1661`) removes delivered copies of team rules that are no longer selected, when the render or a recorded revision proves them (`:1648`). It skips copies that need to be kept (`:1650`). It prunes empty directories afterwards (`:1660`).
  - `removeEmptyDirs` (`:1663-1680`) removes empty subdirectories, but not one that holds a non-regular entry such as a link (`:1675`).
  - `readTeamRules` (`:1691-1743`): duplicates are reported as invalid, and neither is delivered (`:1701-1703`). A `teamai-context` folder is reported as invalid and not delivered (`:1710-1713`). Drafts are excluded (`:1716`). A folder named `teamai-*` is invalid unless it is the recall rule (`:1721-1726`). A folder with unreadable files is invalid (`:1730-1734`). Language variant notes are added (`:1738`).
  - `rulesLocations` (`:1746-1752`) and `rulesReceivingTools` (`:1762-1768`) list the tools of the team's `toolPaths`. A run-time channel counts when every gate is met (`:1766`). Other channels count when `writable` is not null (`:1766`).
  - `legacyRulesSectionPaths` (`:1777-1792`) lists the files whose legacy section is stripped. The configured claudemd is kept for OpenClaw and for claudemd channels (`:1781`).
  - `rulesDirOf` (`:1795-1799`) returns the tool's own rules directory, or null (`:1798`). `inlineRulesLabelOf` (`:1802-1806`) and `inlineRulesLocationOf` (`:1814-1816`) apply to user-scope inline rules only. `unreadableConfigOf` (`:1819-1821`) returns the failed `readable-config` gate. `legacyRuleDirPath` (`:1824-1828`) resolves the legacy directory for the scope.
  - `unreadRulesDir` (`:1836-1839`) returns the legacy entry for a directory the tool does not read. `flatNameClash` (`:1846-1860`) gives the skip message for two rules that would share a flat file name, and names a root rule when one is among them (`:1851-1854`).
  - `reclaimMovedCopy` (`:1867-1885`) removes a nested copy that `movedFrom` names, only when it is unedited (`:1875-1879`). It prunes the directory (`:1883`).
  - `isUneditedNestedCopy` (`:1894-1905`) accepts a record or a delivered render (`:1902-1904`). `keptNestedCopyMessage` (`:1908-1912`) explains that the tool does not read the kept copy.
  - `ruleOrigin` (`:1919-1926`), `ownsRuleCopy` (`:1946-1956`) and `isLegacyLayoutCopy` (`:1966-1976`) prove a copy teamai's. A link is never owned (`:1949`, `:1969`). The `EXCLUDED_RULE_NAMES` built-ins are owned (`:1953`, `:1973`). `isLegacyLayoutCopy` takes the `.md` copies only (`:1959-1964`).
  - `holdsCurrentRule` (`:1932-1937`) compares a file with the team rule verbatim or with the tool's render. `isMembersOwnFile` (`:1982-1986`) is true when a file differs from the content and has no record.
  - `warnIfKeptCopyIsInert` (`:1990-1996`) warns for a JoyCode copy with quoted globs.
  - `isDeliveredRender` (`:2004-2028`) is true when the file equals a render of the team rule now or at a checkout revision. A link is never delivered (`:2012`).
  - `ruleSourceText` (`:2040-2045`) reads a file, or renders a rule folder's text for the team language (`:2042-2044`).
  - `inlinedRulesText` (`:2056-2073`) strips frontmatter and prefixes `Applies to files matching` for path-scoped rules (`:2067-2068`). `teamRulesBlock` (`:2081-2104`) removes stray marker lines from the body (`:2087-2090`) and returns null for an empty body (`:2094`). The block's markers and `DO NOT EDIT` comment are at `:2097-2098`.
  - `teamRulesContext` (`:2114-2120`) is the session-start text for a project, prefixed `Team rules (from teamai):`.
  - `ruleChannelNotes` (`:2130-2176`) returns notes for project scope only (`:2133`). It notes that Hermes, OpenClaw, ZCode and DeepSeek Harness get no project rules or lose their hook text on compaction (`:2135-2173`). Each note is conditional on the tool being installed or excluded.
- **Coverage:** `src/resources/rules.ts` is now read from `:1` to `:2176` (all lines of the file, with the cited lines already described above). The handler helpers `:1-49` are imports and `:51-68` are the shapes described above.

### src/resources/secrets.ts

- `unknownSecretDeclarationKeys` (`:44-46`) lists keys the schema does not know; a `value:` key is not allowed, per the comment (`:57-62`).
- `SECRETS_LAYOUT` (`:49-55`): `env/secrets.yaml`, label `secrets`, and a message that team secrets were not resolved.
- `secretsEntryReader.read` (`:68-`) returns `{ ok: false, reason }` for a YAML parse error (`:79`) and for a file with no top-level `secrets:` (`:85`), and for a schema mismatch (`:91`).
- Callers: `src/env-resolution.ts:17` (imports `declaredSecretKeys`, `resolveSecretDeclarations`); `src/env-listing.ts:16`; `src/mcp-reconcile.ts:53`; `src/env-commands.ts:10`.

### src/resources/team-rule.ts

- `FRONTMATTER_RE` (`:19`) matches a leading front matter block, including an optional BOM.
- `teamRuleData(raw)` (`:68-85`): parses the front matter with gray-matter, retries once with unsafe scalars quoted (`:75-81`), and returns `{}` when both fail (`:83`). The doc comment (`:60-67`) explains why the cache is disabled.
- `rulePaths(data)` (`:126-`) reads `paths` as a list or a comma-separated string.
- `verbatimRule` (`:88`) returns the team text as it is.
- Callers: every rule converter imports `teamRuleData`, `rulePaths` and `teamRuleBody`, for example `src/resources/agy-rule.ts:6-8`.

### src/resources/team-skill-source.ts

- `TeamSkillSource` (`:15`) is a string path: a folder with `SKILL.md`, or a `skills/<name>.md` file.
- `isFile` (`:17-19`) is true for a path ending in `.md`. `name` (`:22-26`) is the folder name or the file name without `.md`. `skillMd` (`:29-31`) returns the file itself or `<folder>/SKILL.md`.
- Callers: `src/team-ref.ts:2`; `src/skill-cmd.ts:5`; `src/resources/desired.ts:30`; `src/resources/skills.ts:7`.

### src/resources/trae-rule.ts

- `teamRuleToTraeRule` (`:24`) uses the same glob list. With globs it writes `globs: <list>` and `alwaysApply: false`; with none, `alwaysApply: true`. The body is the same as Qoder's.
- `TRAE_RULE_FORMAT` (`:35`): extension `.md` (`:36`).
- Callers: `src/resources/rule-format.ts:33` (imports `TRAE_RULE_FORMAT`); the table entry `trae` is at `src/resources/rule-format.ts:69` (verified by Read).

### src/resources/workflows.ts

- `WorkflowsHandler` (`:25`) extends `RepoResourceHandler` with dir `workflows` (`:27`).
- `folderOf(item)` (`:12-22`) finds a workflow folder holding `WORKFLOW.yaml` (`WORKFLOW_MARKER`, `:18`).
- `scanTeamForPull` (`:31-49`) yields one item per folder, named after it (`:45`), and one per `.yaml` file (`:39`).
- `scanLocalForPush` (`:52-59`) keeps `.yaml` files and changed folder files (`:56`).
- Callers: `src/resources/index.ts:10` (import), `:29` (`new WorkflowsHandler()`).
## Utils (58 files)

Shared helpers. Lines are from commit `56fabd9e`. Several files carry Chinese comments; they were read for purpose only and are not quoted here.

### src/utils/agent-path.ts

- `isAbsolutePath` uses `path.win32.isAbsolute`, so `/`, `\`, `C:\` and `C:/` all count (`:14-16`). `flavourOf` picks the win32 flavour for a drive or backslash path (`:19-21`).
- `resolvePath(file, base?)` (`:28-32`) normalises an absolute path in its own form and resolves a relative one against `base` in base's form.
- `pathKey` (`:40-45`) is a comparison-only key: forward slashes, `/c/` drive form as `c:/`, lowercase for drive paths (`:41-42`).
- `SELECTOR` and `RANGE_ONLY` regexes (`:52-55`) match an OMP `read` selector: line ranges, a tail, or `raw`, `conflicts`, `img`.
- Callers: `src/skill-use.ts:41` (import `resolvePath`); `:139` (call).

### src/utils/async.ts

- `withTimeout(promise, timeoutMs, message)` (`:21-`) races the promise against a timer that rejects with `message`, and clears the timer in `finally` (`:33-35`). Per the doc comment (`:14-19`), it rejects with `Error(message)` on timeout.
- Callers: `src/save-session.ts:28` (import); `:173` (call).

### src/utils/branch-worktree.ts

- Importers (grep of `branch-worktree.js`, non-test): fourteen files, including `src/projects-cmd.ts`, `src/members.ts`, `src/index.ts`, `src/team-push.ts`, `src/workflow/place/data.ts`, `src/maintenance/paths.ts`, `src/workflow/cache.ts`, `src/workflow/handoff.ts` and `src/workflow/fleet/record.ts`.

- The lock file sits beside the worktree, never inside it: `lockFilePath` = `path.join(dirname(worktreePath), spec.lockFilename)` (`:106-107`). The comment at `:105` says so.
- `openWorktree` (`:240-256`, reached through `createBranchWorktree(...).ensure`, `:1600`) refuses to create a worktree when the repository root is not a dedicated team-repo clone and the scope is not self mode: throws `Refusing to create the <branch> worktree` (`:252-255`).
- **Retirement** (`retireWhileLockedImpl`, `:488-557`, reached through `retire`, `:1613`, after `retireImpl` returns early at `:480` when the branch worktree is not enabled). An existing worktree that is not registered to this clone throws `ForeignCheckoutError` and is left alone (`:495-502`). Uncommitted changes (`:506-512`), an origin status it cannot read (`:516-522`), or diverged local and remote history (`:534-540`) each throw `CheckoutRefusedError` and leave the checkout in place. Local-only commits are pushed to `origin/<branch>` first; a failed push refuses (`:542-552`). Only then is `git worktree remove` run (`:554`).
- **Lock**: `withLockImpl` (`:560-571`) acquires the lock file and throws `CheckoutRefusedError` when another writer holds it (`:563-570`).
- **Worktree `.gitignore`** (`writeWorktreeGitignore`, `:842-850`): writes a `.gitignore` in the worktree that ignores each `WORKTREE_DIRNAMES` entry (`:844-849`), so no worktree tracks another.
- `PublishResult` and `BranchWorktreeSpec` are exports (`:47`).
- **Read in the completion pass, `:1-1615`:**
  - `BranchWorktreeSpec` (`:47-58`) holds the branch, the worktree directory name, the lock filename, the log tag and the first commit's message. `PublishResult` (`:66-70`) is `published`, `already-present`, `busy` or `failed`, and `failed` can carry `refused`. `isPublished` (`:73-75`) is true only for `published`. `isDelivered` (`:83-85`) also accepts `already-present`.
  - `gitRoot` (`:92-98`) is the business root in self mode, else the team clone. `worktreePath` (`:101-103`) and `lockFilePath` (`:106-108`) place the worktree and its lock beside each other.
  - `nothingLeftToPush` (`:122-130`) returns true only for a readable zero count of commits not on `origin` (`:124-126`). `unpushedImpl` (`:136-148`) counts subjects other than the first commit's message (`:144`). It is true on any read failure (`:146`).
  - `remoteBranchExists` (`:151-161`) returns null when the remote cannot be asked (`:159`).
  - `fetchTrackingRef` (`:178-180`) fetches with an explicit `+refs/heads/<branch>:refs/remotes/origin/<branch>` refspec, so a single-branch clone still gets the tracking ref.
  - `refusedFetch` (`:190-202`) names a filesystem refusal when git's message is not in English (`:183`, `:193`). It then probes the git directory, the shared directory, `objects` and `refs` for a refused write (`:195-201`).
  - `ensureWorktree` (`:225-231`) returns the path from `openWorktree`. `openWorktree` (`:240-363`):
    - it returns the path unchanged when the branch worktree is disabled (`:245-247`);
    - outside self mode it refuses a repo root that is not a dedicated clone (`:252-256`);
    - an existing checkout git opens is refused when it belongs to another repository (`refuseForeignCheckout`, `:263-266`), and one git cannot open is refused unless its files prove it belongs here (`refuseUnprovenCheckout`, `:271`);
    - a path that is not a worktree is removed (`:275-277`);
    - `worktree prune` runs (`:291`). In self mode old checkouts are removed first (`removeOldCheckouts`, `:296-299`);
    - a remote branch is fetched and checked out, or created with `--no-track` from `origin/<branch>` (`:305-332`);
    - an absent remote branch reuses a local one, or creates an orphan branch with a `.gitignore` and an init commit (`:337-345`), then pushes it unless `pushIfCreated` is false (`:347-359`).
  - `removeOldCheckouts` (`:380-428`) removes old checkouts only at `<checkout>/.teamai/<dirname>` or under the projects root (`:381`, `:394-397`). It takes the old lock first (`:401-403`), and `worktree remove` runs without `--force` (`:413`). A checkout that cannot be removed is refused with `CheckoutRefusedError` (`:417-423`).
  - `checkoutsOfBranch` (`:431-444`) lists the checkouts registered for the branch.
  - `registeredCheckoutImpl` (`:452-457`) returns the first registered checkout. `ownsCheckoutImpl` (`:460-468`) is true when that checkout is the managed path.
  - `dirtyImpl` (`:581-592`) is true for an owned checkout with uncommitted changes.
  - `refuseForeignCheckout` (`:600-605`) compares the common git directory of the checkout with the repo's (`:601-603`). `refuseUnprovenCheckout` (`:614-619`) compares the common directory read from files (`:615-617`).
  - `refuseCheckoutOf` (`:622-641`) throws `ForeignCheckoutError` in both cases: an owner that cannot be shown, and an owner that is another repository (`:623-640`).
  - `CheckoutRefusedError` (`:648-653`) and `ForeignCheckoutError` (`:681-683`) are the refusal types. `failureReason` (`:662-668`) returns a refusal's summary when it was warned, else the message minus git's progress lines. `failedWith` (`:671-673`) sets `refused` for a checkout refusal.
  - `checkOwnerImpl` (`:692-705`) and `gitOpensCheckout` (`:711-715`) decide whether git opens the checkout. `commonDir` (`:718-727`) and `commonDirFromFiles` (`:737-756`) read the git directory from git or from the `.git` pointer file (`:741-752`). A linked worktree without its `commondir` file gives null (`:750`).
  - `isForeignByFilesImpl` (`:764-772`) is true when the file-read common directory is null or differs (`:771`).
  - `refuse` (`:783-790`) warns each refusal once per process (`:784-787`), then throws.
  - `createOrphanWorktree` (`:796-829`) uses `worktree add --orphan` (`:803`) and falls back to a detached checkout plus `checkout --orphan` for older git (`:817-819`). It then clears the tracked and worktree files (`:809-814`, `:827`).
  - `clearWorktreeFiles` (`:832-839`) removes every entry except `.git`. `writeWorktreeGitignore` (`:842-850`) is described above.
  - `commitAndPushAt` (`:876-971`):
    - it stages only the given files (`:886`), and counts them (`:890-893`);
    - with nothing staged it returns `already-present` when nothing is unpushed (`:895-903`);
    - it commits with identity fallback (`:907`);
    - it pushes up to `MAX_PUSH_RETRIES` times (5), or `INIT_PUSH_MAX_RETRIES` (1) for init (`:912`);
    - a push that the remote refused (`!` in porcelain, `REFUSED_REF` `:855`) is retried after a fetch, a rebase and a re-applied snapshot (`:937-966`). Any other failure returns `failed` at once (`:939-942`);
    - on success it moves the tracking ref by compare-and-swap (`:928-929`).
  - `commitAndPushImpl` (`:984-1011`) takes the lock, returns `busy` when it cannot (`:994-997`), and otherwise runs `ensureWorktree` and `commitAndPushAt`.
  - `updateImpl` (`:1045-1109`) takes the lock, syncs the worktree unless it is current (`:1069`), and runs the write callback (`:1080`). It commits and pushes the change (`:1089-1091`). A `null` change returns `already-present` (`:1089-1090`). The `onDelivered` callbacks run only when the publish is delivered (`:1093-1099`).
  - `gitPathExists` (`:1111-1119`) and `rebaseInProgress` (`:1122-1124`) check git's rebase directories.
  - `restoreConflictedFiles` (`:1134-1169`) resolves stash-apply conflicts to the local copy when no rebase is running (`:1149-1151`).
  - `snapshotDirtyTree` (`:1176-1187`) uses `git stash create`, which does not store `refs/stash` (`:1178`).
  - `applyDirtySnapshot` (`:1189-1207`) applies the snapshot with `--index`, then without it (`:1193-1198`). It then resolves conflicts (`:1204`) and restages (`:1206`).
  - `restoreConflictsFromSnapshot` (`:1217-1245`) takes the snapshot's copy of each conflicted path. A removed path is removed (`:1230`). It warns, and keeps the snapshot named, when it cannot resolve (`:1236-1241`).
  - `restageSnapshotIndex` (`:1260-1334`) restages a path only when origin did not change it (`:1312-1313`), or when it merged cleanly to exactly the staged content (`:1318-1321`). Any other path stays unstaged, and a warning names it (`:1328-1333`).
  - `syncWorktree` (`:1366-1456`) fetches the tracking ref (`:1373`). A refused write returns `refused` (`:1376-1378`). A failed fetch returns `absent` or `unreachable` (`:1381`). With unpushed commits it rebases, or with none it fast-forwards (`:1417-1422`). Dirty uncommitted changes are snapshotted before a rebase and restored after (`:1398-1415`, `:1451-1453`). A rebase that conflicts drops the unpushed commits (`:1446`), unless the tree is dirty, which keeps the local copy (`:1439-1443`).
  - `refreshImpl` (`:1477-1529`) takes the lock and returns `busy` when it cannot (`:1491-1499`). It maps the sync result to `done`, `unfetched` or `failed` (`:1516-1528`). A `CheckoutRefusedError` is re-thrown (`:1507`).
  - `createBranchWorktree` (`:1595-1615`) returns the interface. Its invariants are in the doc comment at `:1584-1594`.
- **Coverage:** `src/utils/branch-worktree.ts` is read from `:1` to `:1615`. `:480-571` (the retire and lock helpers) are described in the bullets above.
- Callers: `src/utils/learnings-publish.ts:20` (imports `CheckoutRefusedError`, `failureReason`, `fetchTrackingRef`, `PublishResult`); `src/utils/data-branches.ts:13` (imports `failureReason`, `isDelivered`, `BranchWorktree`, `PublishResult`).

### src/utils/cache-index.ts

- `INDEX_FILENAME = '.cache-index.json'` (`:13`); `DEFAULT_MAX_BYTES` = 5 GB (`:14`); `DEFAULT_TARGET_RATIO = 0.8` (`:15`); `DEFAULT_STALE_DAYS = 30` (`:16`); `MAX_CONFIG_FILE_BYTES` = 10 MB, a size cap on reading the index (`:19`).
- `GcOptions` (`:63-69`) documents the defaults; `maxBytes` can be overridden by `TEAMAI_CACHE_MAX_BYTES` (`:64`) [the override read was not traced].
- `getCacheRoot()` (`:96-98`) returns `TEAMAI_CACHE_DIR` when set, else `<home>/.teamai/cache/repos`.
- **GC selection.** `gcCache` (`src/utils/cache-index.ts:303`) decides which repo directories to remove when the cache is over its cap or an entry is stale; `runGc` in `src/cache-cmd.ts:152-159` calls it.
- **Corrupt index.** `loadCacheIndex` (`src/utils/cache-index.ts:125-148`) returns an empty index for an unrecognised format (debug log `[cache-index] Unrecognized index format`) or any read or parse failure (debug log `Failed to read the index`). The load does not rewrite the file.
- Callers: 2 non-test files import the module (file-level match), among them `cache-cmd.ts`, `import-repo.ts`. `loadCacheIndex` (`:125`) and `saveCacheIndex` (`:157`) read and write `CacheIndex` (`:40`).

### src/utils/canonical-json.ts

- `canonicalJson(value)` (`:3-5`) is `JSON.stringify` of a copy with sorted object keys (`:8-14`). The oxlint comment at `:7` says narrowing its type would change persisted hashes.
- Callers: `src/self-improvement.ts:22` (import); `:93` (`canonicalJson(entry.failure.subject)`).

### src/utils/claudemd.ts

- `injectClaudeMdSection(filePath, startMarker, endMarker, block)` (`:19-`): a missing file is created with the block (`:27-30`); with both markers the span between them is replaced (`:38-40`); the doc comment (`:7-12`) gives the rest: neither marker or one marker appends the block.
- `removeClaudeMdSection` is the removal counterpart (import at the caller).
- Callers: `src/resources/rules.ts:46` (imports both); `:1162` (`removeClaudeMdSection(..., { deleteIfEmpty: true })`).

### src/utils/data-branches.ts

- Kept patches live at `<dataHome>/data-branches/<branch>/pending/*.patch` (`:21-23`), read oldest first (`:26-30`).
- `appendedLines(patch)` (`:38-`) returns undefined for binary patches or a missing final newline (`:39`), for a file with more than one hunk (`:54`), and for any removed line (`:57`). Only append-only patches can land later (doc `:34-37`).
- `appendAgain` (`:69-`) refuses a file that does not end in a newline (`:78`).
- `DataBranches` export (`:177`).
- Callers: `src/score-commands.ts:12` (import); `src/score-drain.ts:23` (import).

### src/utils/dedup.ts

- `extractKeywords(text)` (`:28-`) takes lowercase English words of two or more letters that are not stopwords (`:32-37`), plus CJK characters (`:20`, stopword list); the comment at `:23-27` describes it.
- `DATE_PREFIX_RE = /^(\d{4}-\d{2}-\d{2})/` (`:78`).
- Callers: `src/import-from-mr.ts:130` (dynamic import of `extractKeywords`, `findOverlappingLearnings`); `:141` (call).

### src/utils/defined-fields.ts

- `definedFields(fields)` (`:5-10`) deletes undefined keys in place with `Reflect.deleteProperty` and returns the same object, so key order is kept for every other field.
- Callers: `src/benchmark/history.ts:12` (import); `src/benchmark/report.ts:12` (import).

### src/utils/duration.ts

- `DURATION` regex `^(\d+)(ms|s|m|h|d)$` (`:1`) and `DURATION_UNITS` (`:2`).
- `durationMs(text)` (`:5-10`) returns milliseconds for a positive safe integer, otherwise undefined (`:9`).
- Callers: `src/session-flow/finished-sessions.ts:25` (import); `:120` (call).

### src/utils/frontmatter.ts

- `FrontmatterDateSchema` (`:6-9`) keeps an unquoted YAML date as an ISO string and catches an invalid value to `undefined`.
- `FrontmatterSplit` (`:24-33`): `data`, `valid`, `body`, `raw`.
- `FRONTMATTER_BLOCK` (`:39`) and `OPENING_FENCE` (`:42`) regexes tolerate a BOM and CRLF. Parsing is through `gray-matter` (`:1`).
- Callers: `src/contribute.ts:14` (imports `splitFrontmatter`, `stringifyFrontmatter`, `FrontmatterValue`); `src/resource-relations.ts:22`.

### src/utils/fs.ts

- `IGNORED_NAMES` = `__pycache__`, `.pyc`, `.DS_Store`, `node_modules`, `.git` (`:14-20`).
- `SYNC_NAME` regex (`:23`) matches the staged and previous folders of a pre-push sync.
- `syncFolders(dir)` (`:30-34`) returns the `staged` and `previous` names `<tag>.teamai-sync` and `<tag>.teamai-prev`, where the tag includes the process id and 6 random bytes (`:31`).
- `isIgnored(name)` (`:37-39`) is true for ignored names, `.pyc`, staging names and sync names.
- `DRAFT_SUFFIX = '.draft.md'` (`:45`): a draft from `recall maintenance --update-quality`, which pull does not deliver (doc `:42-44`).
- `WRITE_REFUSALS` = `EACCES`, `EPERM`, `EROFS` (`:65`); `WRITING_CALLS` (`:68`) lists calls that count as a write, so a refused `spawn` does not count.
- Callers: `src/resources/resolver.ts:10` (imports `isDraft`, `isIgnored`); `:633` (`isIgnored(entry.name)`).

### src/utils/git-answers.ts

- `GitAnswers.of(kind, schema)` (`:26-57`) returns `answer(key, stamp, read)`: it returns the remembered answer when the stamp matches (`:35`); it reads the kept file when the stamp matches and the schema parses (`:38-41`); otherwise it calls `read()` and keeps a non-null result (`:42-44`). A null answer is not remembered (`:51`).
- `KEPT_PER_KIND = 64` (`:60`).
- `keptFile()` (`:79-`) stores answers in `<tmpdir>/teamai-<uid>/git-answers-<version>.json` (`:88-94`). The directory must be owned by this user with no group or other bits (`:92`); otherwise nothing is kept (doc `:75-78`).
- Callers: `src/skill-use.ts:42` (import); `:395` (`GitAnswers.of('teamSkillDirs', ...)`).

### src/utils/git-discovery.ts

- `gitFindsNoRepository(dir)` (`:42-46`) returns false when `GIT_DIR`, `GIT_WORK_TREE` or `GIT_COMMON_DIR` is set (`:43`); otherwise true when no repository entry is found from `dir` (`:45`).
- Callers: `src/git-hook.ts:31` (import); `:231` (call, returning `not-a-repository`).

### src/utils/git-env.ts

- `NON_INTERACTIVE_GIT_ENV` (`:30-36`): `GIT_TERMINAL_PROMPT=0`, `GIT_ASKPASS=echo` (`:34`, so a credential is rejected at once), `GCM_INTERACTIVE=never`.
- `applyNonInteractiveGitEnv()` (`:43-49`) returns early in an interactive run (`:44`); otherwise sets each variable only when unset (`:47`).
- `GIT_REPOSITORY_ENV` (`:58-`) lists variables Git uses to name a repository; a git child teamai starts must not inherit them (doc `:51-57`).
- Callers: `src/index.ts:6` (import); `:118` (call at start-up).

### src/utils/git-ref-files.ts

- `SHA` regex accepts 40 hex, or 64 hex for SHA-256 (`:12`).
- `readFetchedDefaultFromFiles(dir)` (`:24-`) returns null when `GIT_DIR`, `GIT_COMMON_DIR` or `GIT_CEILING_DIRECTORIES` is set (`:25`), and whenever a ref cannot be read from files (`:30`, `:47`, `:49`); the caller then asks git (doc `:19-23`).
- The default branch is `origin/HEAD`, else `origin/main`, else `origin/master` (doc `:16-17`).
- Callers: `src/role-assignments.ts:8` (import); `:136` (call).

### src/utils/git.ts

- Importers (grep of `/utils/git.js`, non-test): 76 files, including `src/codebase-freshness.ts`, `src/clone.ts`, `src/mcp-git-exclude.ts`, `src/push.ts`, `src/status.ts`, `src/source.ts`, `src/dashboard-collector.ts`, `src/session-to-task.ts`, `src/init.ts`, `src/codebase-extract.ts`, `src/session-outcomes.ts` and `src/mr-hint.ts`. Files in `src/utils/` import it as `./git.js`, which this count does not include.

- `SIMPLE_GIT_SAFE_BINARY` (`:21`) validates the git binary path.
- `GIT_TERMINAL_PROMPT` `0` (`:149-150`) is part of the git environment list `GIT_ENVIRONMENT` (`:152`).
- `TEAMAI_INIT_PUSH_TIMEOUT_MS` (`:189`) overrides the block timeout; a non-numeric, negative or non-finite value falls back to the default (doc `:184-187`). The default is `gitBlockTimeoutMs`'s `return` after `:195` [the default value was not Read].
- `GitStalledError` (`:384-389`) extends `GitError`, and its message names `TEAMAI_INIT_PUSH_TIMEOUT_MS` (`:386`).
- Callers: `src/bundled-runtime.ts:265` (doc reference only); `src/utils/team-history.ts:3` (imports `createGit`, `gitBinary`, `readBlobs`).
- **Environment:** `gitBinary` takes `PATH` from `options.pathEnv` or `process.env.PATH` (`:48`). `gitBlockTimeoutMs` reads `TEAMAI_INIT_PUSH_TIMEOUT_MS` (`:189`). `createGit` and `createGitWithBlockTimeout` pass `[...GIT_ENVIRONMENT, ...Object.keys(process.env)]` as the allowed environment (`:237`, `:327`).
- **Repo anchors** (`resolveAnchors`, `:1821-1831`): a result is cached per directory in `anchorsByDir` (`:1823-1828`). A null result is not cached. `readAnchors` (`:1833-1877`) returns null when no repository is found (`:1834`) and on any thrown error (`:1874-1876`). `workspaceRoot` is the realpath of the top level (`:1844`). `repoAnchor` is the path of the first worktree-list entry (`:1845`). `mainCheckout` is null for a bare first entry (`:1847`). When the anchor is the common git directory, `mainCheckout` is `core.worktree` when set (`:1850-1854`), else the workspace root when the git directory is the common directory (`:1856-1857`), else null. A submodule clone inside a worktree maps to its original `modules/` clone when that exists (`:1863-1871`).
- **`checkoutForRepoAnchor`** (`:2031-2046`) returns null when the anchor path does not exist (`:2032`). Candidates are the anchor, its `core.worktree`, a recorded root, and the listed worktrees (`:2033-2036`). The first candidate with a `.git` whose anchor resolves back to this anchor gives `mainCheckout ?? workspaceRoot` (`:2038-2042`).
- **Read in the completion pass, `:1-640`:**
  - `gitBinary` (`:44-55`) caches the resolved absolute `git` path per `PATH` value (`:50-52`). It is re-resolved when that file is no longer executable (`:58-68`). `lookUpGit` (`:70-94`) walks `PATH` for the first `git` file and returns the bare name when an entry is relative or unsafe (`:72`, `:88`). A candidate must start by path, checked by `spawnsByPath` (`:103-107`). A native executable is recognised by its magic bytes without a spawn (`:110-132`).
  - `disableGitTerminalPrompt` (`:163-167`) sets `GIT_TERMINAL_PROMPT=0` unless the user already set it. `GIT_ENVIRONMENT` (`:152-156`) lists the variables simple-git may pass through, including author and committer name, email and date.
  - `longPathConfig` and `longPathArgs` (`:208-215`) return `core.longpaths=true` on Windows only.
  - `createGit` (`:227-244`) sets the binary, the abort signal, the long-path config, and the environment allow-list (`:232-238`). It attaches `markOutputSeen` (`:252-254`), which ends a silent command without the simple-git 50 ms wait.
  - `readBlobs` (`:261-297`) reads many blobs in one `git cat-file --batch` (`:265`). A failure returns null for every spec (`:271`). A missing or non-blob spec is null (`:285-292`). The output buffer is capped at 256 MB (`:265`).
  - `createGitWithBlockTimeout` (`:308-378`) kills a git that prints nothing for `gitBlockTimeoutMs` (`:309`, `:325`). It sets the HTTP low-speed limit (`:317-320`), and turns a timeout or abort into `GitStalledError` (`:328-334`). It ends the process tree before signalling git (`:362-376`).
  - `GitStalledError` (`:384-389`) names the command and the timeout variable `TEAMAI_INIT_PUSH_TIMEOUT_MS`. `watchChildProcesses` (`:412-419`) subscribes to child-process creation so the output handler can match the git it spawned (`:406-418`).
  - `endProcessTree` (`:430-444`) lists the process tree first (`:440`), signals the child with SIGTERM (`:442`), then signals each process still running from that list (`:443`). Windows uses `taskkill /T /F` (`:434-437`).
  - `commitSkippingHooks` (`:468-483`) commits with `--no-verify` (`:486-489`). Without `paths` the whole index is committed. With `paths`, only those paths are committed, literally (`:487`). A commit that fails is retried with a fallback identity only when `identityFallback` is set (`:476-481`). `fallbackIdentityConfig` (`:493-507`) fills only the unset `user.name` (`TeamAI`) and `user.email` (`teamai@localhost`), and returns none when git already resolves an identity (`:495-498`).
  - `isGitRepo` (`:516-522`) checks only for a `.git` entry. `initRepo` (`:528-533`) initialises and adds `origin`. `configureGitUser` (`:542-562`) sets `user.name` (the display name or the username, `:550`), and `user.email` from the given email or `<username>@<domain>` (`:553-554`).
  - `getHeadRev` (`:567-571`) returns the short head. `getRemoteUrl` (`:578-588`) and `getConfiguredRemoteUrl` (`:591-601`) return null on failure. The second reads the literal URL without `insteadOf` rewrites (`:595`).
  - `checkoutCredentials` (`:608-621`) returns the `credential.*` and `http.*` local settings, as key and value pairs, for a fresh clone of the same origin. A failed `git config` returns an empty list (`:618-619`).
  - `redactGitCredentials` (`:628-632`) removes `user:pass@` or `user@` from an http(s) URL only (`:631`).
  - `normalizeRepoUrlForCompare` (`:641-659`) turns an scp-form URL into `host/path`, strips the scheme and userinfo, drops a port and a trailing `.git`, and lowercases (`:645-658`). `remotesMatch` (`:665-667`) compares two such keys.
  - `SCHEMES` (`:669-676`) maps `ssh`, `git+ssh`, `ssh+git`, `https`, `http` and `git` to a family and default port. `repoIdentity` (`:687-711`) keeps the port unless it is the scheme default (`:710`), and keeps the path as written apart from a trailing `.git`. It returns the trimmed input when the URL does not parse (`:703-704`).
  - `hasCommits` (`:718-732`) is true when `HEAD^{commit}` resolves to a hash (`:726-728`).
  - `commitPaths` (`:744-780`) adds each existing path on its own and skips any that git refuses (`:759-766`). It commits only the staged literal paths with `commit --only` (`:777`), so the rest of the index stays staged. It returns false when nothing is staged (`:768`, `:774`).
  - `DetachedTeamRepoError` (`:782-791`) is thrown by `assertAttachedTeamRepo` (`:793-799`) when a dedicated team repo's HEAD is not on a branch (`:796-797`). Its message points to `teamai pull --team-ref`.
  - `pullRepo` (`:819-876`): a fast-forward-only pull runs first (`:825`). A stalled pull is re-thrown (`:836`). A non-dedicated checkout re-throws the original error (`:839-841`). A dedicated clone fetches the branch and resets to `origin/<branch>` (`:847`, `:872`). It logs and persists a warning with the local commits and uncommitted changes the reset discards (`:864-870`).
  - `pullRepoFastForward` (`:898-907`) runs only the fast-forward pull, with no reset (`:900`).
  - `getDefaultBranch` (`:910-944`) reads `origin/HEAD` (`:919`), then `origin/main`, then `origin/master` (`:929-937`), and falls back to `main` (`:940`). The result is cached per path for the process (`:887`, `:941`).
  - `pushRepoDirectly` (`:958-996`) stages only the existing files (`:966-972`, `:980`). It commits them when staged, or pushes unpushed commits when nothing is staged (`:983-989`). It pushes with `-u` to the current branch (`:993`). It returns false when there is nothing to push (`:975-977`, `:986-988`).
  - `hasUnpushedCommits` (`:999-1007`) is false when the count cannot be read (`:1004-1005`).
  - `pushLearningToOrigin` (`:1024-1045`) adds `learnings/<relPath>`, commits only if something is staged (`:1035-1037`), pushes, fetches, and returns true when the branch is no longer ahead of `origin` (`:1040-1044`).
  - `autoPushTeamRepo` (`:1054-`) is deprecated and wraps `pushRepoDirectly` (`:1056-1059`). A detached repo error is re-thrown (`:1058`).
  - `autoPushViaMR` (`:1084-1120`) creates an unused branch (`:1093`), pushes it (`:1094`), opens the PR through `createPrWithFallback` in `push.js` (`:1104-1107`), and returns to the default branch (`:1109`). A failure is logged as non-blocking (`:1114`), and the function returns not pushed (`:1118`).
  - `isMetadataOnlyDiff` (`:1127-1155`) is false for a new, deleted, renamed or binary file (`:1130`). Otherwise it is true only when every changed line is one of five timestamp keys: `lastUpdated`, `lastScan`, `syncedAt`, `generatedAt` or `updatedAt` (`:1132-1151`).
  - `remoteBranchExists` (`:1164-1179`) queries `ls-remote --heads` under the block timeout. It returns null when the remote cannot be reached (`:1177`).
  - `pushRepoBranch` (`:1204-1295`): `reuseBranch` fetches and resets the branch with `checkout -B` (`:1215-1224`). `explicitBranch` calls `checkoutExplicitBranch` when HEAD differs (`:1225-1231`). Otherwise a new branch is created (`:1234`). With nothing staged, an explicit destination settles through `settleExplicitWithoutCommit` (`:1244`). Otherwise the working tree is reset and cleaned, and the branch is deleted (`:1247-1252`). A metadata-only diff takes the same path (`:1260-1269`). The commit skips hooks (`:1274`). With `reuseBranch`, an identical remote tree is not pushed (`:1279-1285`), and the push is `--force-with-lease` (`:1287`).
  - `checkoutExplicitBranch` (`:1304-1334`) reuses a local branch (`:1315-1319`), creates one from `origin/<branch>` when the remote has it (`:1321-1330`), and otherwise creates a fresh local branch (`:1333`).
  - `MERGED_SHARED_FILES` (`:1337`) lists `teamai.yaml` and `env/env.yaml`, which a pending edit merges rather than overwrites.
  - `prepareExplicitBranch` (`:1347-1461`) fetches (`:1357`), and records the ahead and behind counts (`:1367-1370`). It saves a pending edit to a merged shared file (`:1376-1382`). A local branch with no unpushed commits is reset to origin (`:1401`). A diverged one is rebased, and a failed rebase aborts and throws (`:1403-1413`). A merged edit uses `mergeTeamConfig` (`:1442`). A conflict aborts the checkout and throws `Cannot apply ... Your edit is still in the team repo` (`:1451-1455`). Working-tree changes are always restored in `finally` (`:1458-1459`).
  - `carryWorkingTree` (`:1475-1536`) copies each changed path to a temp directory under `os.tmpdir()` (`:1482`, `:1506`), then resets and cleans the tree (`:1517-1518`). A failure before the reset removes the copies and throws (`:1523-1527`). A failure after the reset keeps the copies and warns (`:1531`).
  - `restoreWorkingTree` (`:1539-1572`) copies each entry back, using a merged file where there is one (`:1555`). It removes the temp directory only after a full restore (`:1565`). A failed restore keeps the copies and warns (`:1569`).
  - `branchHasUnpublishedCommits` (`:1575-1581`) is true when the count of commits not on `origin` is not zero, and also when the count fails (`:1579`).
  - `settleExplicitWithoutCommit` (`:1589-1613`) resets the tree (`:1597-1598`). It pushes when the branch has unpublished commits (`:1600-1603`), and otherwise returns to the default branch (`:1607`).
  - `treeMatchesRemoteBranch` (`:1619-1628`) compares the trees of the local branch and `origin/<branch>` (`:1621-1624`).
  - `switchToDefaultBranch` (`:1641-1657`) tolerates `already checked out` in another worktree and returns false (`:1649-1652`).
  - `leaveAndDeletePushBranch` (`:1668-1682`) deletes the branch only when the switch succeeded (`:1675-1681`).
  - `checkoutMaster` (`:1692-1697`) asserts the team repo is attached and switches to the default branch.
  - `generateBranchName` (`:1705-1711`) builds `teamai/push/<user>/<YYYYMMDD-HHMMSS>`. `unusedBranchName` (`:1719-1736`) appends `-2`, `-3` and so on when a local or remote-tracking branch of that name exists (`:1721-1733`).
  - `isDedicatedRepoRoot` (`:1752-1775`) is true when git finds no repository (`:1753`), or when the top level and the path resolve to the same real path (`:1771`). A git failure there is treated as dedicated (`:1761`). A path that cannot be resolved is not dedicated (`:1773`).
  - `RepoAnchors` (`:1785-1790`) has `workspaceRoot`, `repoAnchor` and `mainCheckout`. `resolveAnchors` (`:1821-1831`) caches a non-null result per directory for the process (`:1828`). A null result is not cached.
  - `parseWorktreeList` (`:1891-1907`) reads `git worktree list --porcelain -z`, recording `bare` and `prunable` per entry (`:1896-1903`).
  - `checkoutLocation` (`:1937-1943`) answers from a remembered `rev-parse` keyed by the repository stamp (`:1938-1942`). `readCheckoutLocation` (`:1945-1961`) returns null when the opened git directory differs from the stamp's (`:1955`), and resolves the common directory and the exclude file (`:1957`).
  - `gitCommonDir` (`:1969-1986`) returns the realpath of the common directory, from `checkoutLocation` when it answers (`:1975`), else from `rev-parse --git-common-dir` (`:1978-1982`).
  - `nearestGitEntry` (`:1994-2007`) walks up from `dir` and returns the first `.git` entry, or null when `dir` does not exist (`:1998`).
  - `isLiveCheckout` (`:2017-2021`) requires a `.git` entry and a matching common directory (`:2018`, `:2020`). `isLiveProjectCheckout` (`:2024-2028`) compares the repo anchor of `resolveAnchors`.
  - `readWorktreeList` (`:2068-2099`) runs `git worktree list --porcelain -z` (`:2079`), or the newline form for git before 2.36 when `newlineSplit` is set (`:2094`). The result is cached by the linked-worktree stamp when the common directory is known (`:2088-2090`). Paths are realpath'd, with the listed path kept (`:2096-2098`).
  - `listWorktrees` (`:2118-2125`) returns the checkouts of the repository, without bare, prunable or common-directory entries (`:2101-2104`). `completeWorktreeList` (`:2136-2142`) returns null when the list names the common directory as a non-bare entry (`:2139`).
  - `resetToCleanMaster` (`:2162-2190`) asserts an attached team repo (`:2163`), resets and cleans a dirty tree (`:2172-2180`), and switches a stale branch back to the default branch (`:2186-2188`).
  - `hashObject` (`:2193-2199`) runs `hash-object` and returns null on failure. `blobInHistory` (`:2208-2225`) searches `git log --find-object` for a blob in a range, and returns null on a git failure (`:2221-2223`). `pathDeletedSince` (`:2232-2239`) and `pathAddedSince` (`:2242-2249`) use `pathChangedSince` with the `D` or `A` filter (`:2251-2267`).
  - `getFileContentWhenAdded` (`:2274-2284`) reads the content of the latest commit that added the path (`:2276-2278`).
  - `getHeadCommit` (`:2287-2293`), `getMergeBase` (`:2296-2302`) and `getCurrentBranch` (`:2305-2311`) return null on failure. `headStateOf` (`:2332-2339`) reads `# branch.oid` and reports dirty when a non-header line exists (`:2338`). `headBranchOf` (`:2342-2346`) reads `# branch.head`, null for a detached head. `getHeadAndBranch` (`:2349-2354`) reads both from one `git status`.
  - `isPastVersionOf` (`:2361-2365`) is true when the file's blob is in the history of the team path (`:2364`).
  - `listTreeAtRev` (`:2374-2394`) returns `{path, mode}` entries from `ls-tree -r -z`, or an empty list on failure (`:2391-2392`). `listFilesAtRev` (`:2396-2402`) returns the names, or an empty list on failure (`:2399-2400`).
  - `getFileContentAtRev` (`:2409-2423`) runs `git show <rev>:<path>`, and returns null on any failure (`:2420-2421`).
  - `readFileAtRev` (`:2430-2440`) returns `{absent: true}` when `ls-tree` finds no such path (`:2437`). It re-throws any other failure (`:2438`).
  - `getRepoStatus` (`:2442-2456`) runs a fetch under the block timeout (`:2448`), then returns ahead, behind and the modified, untracked and created files (`:2449-2455`).
- **Coverage:** `src/utils/git.ts` is read from `:1` to `:2456` in this pass, except `:1833-1877` (`readAnchors`, `WorktreeListEntry` and the checkout helpers), which the earlier pass cited. The ranges `:1-1832`, `:1878-2456` are described above.

### src/utils/glob.ts

- `matchGlob(glob, path)` (`:25-`) strips a leading `./` or `/` (`:26-27`); a trailing `/**` also matches the directory (doc `:21-23`); `**` tries every split (`:32-38`).
- Callers: `src/recall.ts:30` (import); `:719` (`matchGlob(glob, s)` for code page sources).

### src/utils/hook-cwd.ts

- `resolveHookCwd(data)` (`:13-34`) parses the payload with `HookPayloadSchema` (`:15`). It uses `cwd` when non-empty (`:17-20`), otherwise the first non-empty `workspace_roots` entry (`:23-31`), and returns undefined when neither exists (`:33`).
- The doc comment (`:6-11`) explains the Cursor SessionStart case and the Windows `/c:/` leading slash.
- Callers: `src/hook-dispatch-cli.ts:27` (import); `:416` (call).

### src/utils/hook-output.ts

- `RELAY_TO_USER_PREFIX` (`:11-12`) is the instruction prepended to a message the host hides (doc `:6-10`).
- `hostShowsStopPayload(tool)` (`:23-26`) is false only for Cursor (`:25`).
- Callers: `src/contribute-check.ts:6` (imports `RELAY_TO_USER_PREFIX`, `relayWhenHidden`); `:804` (prefixes the hint).

### src/utils/hook-source.ts

- `hookSourceMatches(actual, expected)` (`:9-`) returns false for a missing file (`:10`) and true for identical text (`:12`). Otherwise it normalises each source (`:14-`): each launcher argument must be an absolute path (`:23`), and the first path is the runtime (`:28`). A parse failure marks the source invalid (`:30`).
- Callers: `src/doctor.ts:14` (import); `:613` (check of the generated wrapper).

### src/utils/hook-stdin.ts

- `STDIN_READ_TIMEOUT_MS = 1000` (`:21`). The doc comment (`:14-20`) gives the reason: a host that never closes stdin would hang the hook.
- `readStdin(stream, timeoutMs)` (`:28-`) returns `''` for a TTY (`:32`) and otherwise the chunks read before the timeout (`:24-26`).
- `handOffHookStdin` (`:79`) and `takeHandedOffHookStdin` (`:84`) pass the buffered payload to the full dispatch.
- Callers: `src/hook-fast-path.ts:238`, `:272`; `src/hook-dispatch-cli.ts:514`; `src/index.ts:1504`; `src/codex-team-hooks.ts:308`. `src/env-commands.ts` imports a different `readStdin`, from `utils/prompt.ts` (`src/env-commands.ts:12`, `:392`).

### src/utils/http-log.ts

- `SENSITIVE_HEADER_RE` (`:18`) matches `authorization`, `x-api-token`, `x-api-key`, `cookie`.
- `redactValue` (`:21-25`) keeps an auth scheme (`Bearer`, `Basic`, `Token`) and masks the rest with `***`.
- `redactHeaders(headers)` (`:28-31`) masks the values of sensitive headers only.
- `logHttpRequest` (`:43`) and `logHttpResponse` (`:59`) are the logging entry points.
- Callers: `src/local-agent.ts:86` (imports `logHttpRequest`, `logHttpResponse`); `:1566` (call).

### src/utils/import-lock.ts

- `LOCK_TTL_MS` = 2 hours (`:13`). A lock whose `startedAt` is older is treated as stale and removed (`:292-296`); a lock whose run is live is kept (`:286`).
- Lock file path: `<member home>/.teamai/locks/import-<sha256(holder)[:16]>.lock` (`:50-53`, doc `:45-49`).
- `LOCK_HOLDER_ENV = 'TEAMAI_IMPORT_LOCK_HOLDER'` (`:60`) is set to `<pid>@<host>` once the lock is held (`:212`).
- Takeover is serialised by `<lock>.takeover` with `TAKEOVER_WAIT` of 20 attempts and 50 ms (`:124`, `:127-129`, `:207`).
- When the lock cannot be taken, `ImportLockHeldError` is thrown (`:209`) with a refusal that says to remove the lock if no teamai process runs (`:119-120`).
- Callers: `src/import-from-repo.ts:116` (doc `@throws`); `src/utils/teamwiki-root.ts:54` (doc `@throws`) and `:57` (`acquireImportLock`, dynamic import).

### src/utils/iwiki-client.ts

- `MCP_URL` (`:17`) is a fixed endpoint, `REQUEST_TIMEOUT_MS` = 30 s (`:20`), `DEFAULT_MAX_PAGES` = 200 (`:23`), `DEFAULT_CONCURRENCY` = 5 (`:26`).
- Errors: a response that does not parse throws with the first 200 characters of the body (`:177`); an error object throws `iWiki API error` (`:183`); a failed tool throws `iWiki MCP tool "<name>" failed` (`:197`).
- Callers: `src/iwiki-dual.ts:13` (type `IWikiDocument`); `src/import-iwiki.ts:16` (types `IWikiDocument`, `IWikiPage`).

### src/utils/json.ts

- `parseJsonAs(text, syntax)` (`:21-37`): plain JSON parses directly (`:22`, `:25`); `json5` uses `JSON5.parse` (`:27`); `jsonc` allows trailing commas (`:29`). A parse error throws a `SyntaxError` with the offset (`:33`).
- `LINE_COMMENT` (`:165`) and `editJsonText` keep comments when editing (doc at the top of the file).
- Callers: `src/mcp-reconcile.ts:77` (imports `isPlainJson`, `parseJsonAs`); `:885` (`isPlainJson` check for openclaw `json5`).

### src/utils/jsonl-store.ts

- Every writer takes `<file>.lock` (header `:2-6`). Append waits at most 250 ms (`HOOK_LOCK_WAIT` `:36`); rewrite waits up to 5 s (`REWRITE_LOCK_WAIT` `:39`).
- When the lock stays held, the record goes to a side file `<name>.pending-<uuid>.jsonl` (`:83`, header `:8-11`), which the next holder folds in (`:174-176`).
- `OWNER_ONLY = 0o600` (`:52`): default file mode (`:44`).
- `rewrite` throws when the lock is still held after the budget (`:167-170`), and leaves the file as it was.
- `withLock` uses a wall-clock deadline (`:182-184`).
- Callers: `src/workflow/fleet/record.ts:654` and `:882` (they use the `LockWait` type with a different shape; the name collides [caller is a name match only]).

### src/utils/learnings-branch.ts

- `learningsBranch` (`:16-22`) is `createBranchWorktree` for `LEARNINGS_BRANCH`, with the worktree and lock names from `types.ts`.
- Callers: `src/init.ts:19` (import); `src/uninstall.ts:3685` (dynamic import).

### src/utils/learnings-mirror.ts

- `mirrorLearnings(sourceDirs, destinationDir, activeNamespaces)` (`:47-`) takes the first root that has a file (`:60-68`, doc `:40-46`). A file is deleted from the cache only when no root provides it (doc `:43-45`).
- Removals are `remove(path.join(destinationDir, file))` and namespace removals (`:109`, `:117`, `:131`); copies are `copyIfChanged` (`:137`, `:142`).
- Callers: `src/pull.ts:95` (import); `:2189` (call).

### src/utils/learnings-publish.ts

- **Callers of `publishQueuedLearnings`** (src/utils/learnings-publish.ts:65): `contribute.ts:478`, `import-from-mr.ts:269`, and `pull.ts:1997`.
- **Git stall limit:** the publish pushes through `createGitWithBlockTimeout` (src/utils/branch-worktree.ts:544), which ends a git command that prints nothing for 30 s (`TEAMAI_INIT_PUSH_TIMEOUT_MS`, src/utils/git.ts:188-200). The push passes `--progress`, so a slow upload that keeps printing is not cut. A contribution the publish cannot send stays queued (src/contribute.ts:328-331).
- **Line 283:** the queued remnants are named with `generateFilename` and `resolveLearningsSubdir`, imported from `contribute.js` (src/utils/learnings-publish.ts:283).

- `syncLockPath(localConfig)` (`:179-185`) returns `<data home>/<SYNC_LOCK_FILENAME>`, or null when no partition can be resolved (doc `:173-178`).
- `publishQueuedLearnings` is the one place that knows the destination (comment `src/contribute.ts:109`).
- A held lock reports `another teamai command holds <lockPath>` (`:110`); an unhandled queue listing throws (`:120`).
- Callers: `src/contribute.ts:24` (import `publishQueuedLearnings`); `src/pull.ts:1997` (queue publish with `holdsSyncLock: true` and `dryRun`, skipped for inline runs at `:1996`); `src/import-from-mr.ts:269`.

### src/utils/learnings-roots.ts

- `inheritedRoot` = `<knowledge dir>/learnings`, read only (`:54-61`).
- `writeRoot` = `<learnings branch worktree>/learnings` (`:68-70`).
- `learningsRoots(localConfig)` (`:76-`) returns the write root first (`:78`), then the user-scope machine mirror only in user scope (`:83-85`), then the data home's `learnings` (`:91`). It is pure, with no I/O (doc `:72-75`).
- Callers: `src/viz.ts:237` (dynamic import); `:238` (call).

### src/utils/markdown-links.ts

- `localLinkTargets(markdown)` (`:234-`) reads inline and reference links after removing code (`:235`, `:238`). Targets with a scheme or a leading `/` are skipped (`:241`).
- Callers: `src/utils/search-index.ts:32` (import); `src/review-branch.ts:43` (import).

### src/utils/mcp-manifest.ts

- `loadProjectMcpManifest(dataHome, workspaceRoot, options)` (`:45-`): reads the per-worktree manifest (`:50-51`); when none exists, reads the two legacy files (`:57-70`): `<dataHome>/managed-mcp.json` and `<workspaceRoot>/.teamai/managed-mcp.json`. The read is once when the two are the same file (`:72`).
- Callers: `src/mcp-reconcile.ts:80` (import); `:1718` (call with `dryRun`).

### src/utils/partition.ts

- `projectSlug(anchor)` (`:221-225`) is `<safe path>-<sha256 of the normalised anchor, first 16 hex>` (doc `:218-220`).
- `projectDataHome(anchor)` (`:274-276`) is `<home>/.teamai/projects/<slug>`. The doc comment (`:266-273`) says callers that find existing data must use `resolvePartitionDir`, which adopts a pre-#546 legacy name.
- `isCaseInsensitiveFs(probeDir?)` (`:68-77`) defaults the probe directory to `<user home>/.teamai` (`:69`) and caches the answer per directory (`:70-74`). It asks `foldsCaseOfAName` (`:83`), then `foldsCaseOfAWrite` (`:73`). Any probe error gives case-sensitive, which the doc comment (`:63-66`) calls the conservative choice.
- `normalizeAnchor` (`:170-178`) probes the anchor's parent directory (`:175`) and lowercases the anchor only when that volume is case-insensitive (`:177`).
- Callers: `normalizeAnchor` is the only caller found inside `partition.ts`, at `:177` (grep, Read verified). Outside `partition.ts`, no non-test file in `src` or `packages` calls `isCaseInsensitiveFs` (grep). The earlier note that `learnings-roots.ts` calls it is not supported by the grep.
- Read in the completion pass (`:1-59`, `:101-169`, `:179-561`; the file is now read in full):
  - Probes. `foldsCaseOf(dir, name)` (`:121-135`) swaps the case of the first cased letter that swaps back, and compares the `dev` and `ino` of the two names (`:124-131`). A name with no such letter gives `undefined` (`:134`). `foldsCaseOfAWrite` (`:142-156`) writes an upper-case probe file, checks the lower-case name, and removes the probe (`:146-150`). Any error gives `false` (`:153-154`). `resetCaseProbeCache` (`:159-161`) is test-only.
  - `safePathPrefix` (`:186-203`) replaces each run of characters outside `[A-Za-z0-9._-]` with `-` (`:189`) and trims leading and trailing `-` (`:191`). An empty result becomes `project` (`:193`). A prefix over 180 characters keeps its tail and drops a partial first token (`:198-202`).
  - `anchorHash` (`:214-216`) is the first 16 hex of the sha256 of the spelling. The doc comment (`:208-212`) gives the reason for 64 bits rather than 32.
  - `legacySlugOf` (`:246-251`) is `<basename cleaned, at most 40 characters>-<anchorHash>`, so it shares the current slug's suffix.
  - `earlierProjectSlugs` (`:258-263`) returns the legacy slug, and on a case-insensitive volume also the slugs spelled with the anchor's own case (`:260`). The current slug is left out (`:262`).
  - `resolvePartitionDir(anchor, { dryRun })` (`:322-348`). Under `dryRun` it returns the canonical directory when it has entries (`:329-331`), else the first earlier directory that exists (`:333-335`), else the canonical one (`:337`). Otherwise, for each earlier directory, it runs `adoptLegacyPartition` and returns the result when that is not the canonical directory (`:340-343`). Otherwise it runs `rebaseLocalPathAfterAdoption` (`:344`).
  - `adoptLegacyPartition` (`:351-386`) renames the legacy directory onto the canonical name (`:353`). `ENOENT` returns the canonical name (`:357-361`). A canonical directory with entries is authoritative, and the legacy one is left alone (`:367-369`). An empty canonical directory is removed and the rename is retried (`:371-379`). Otherwise the legacy directory serves when it exists (`:384`).
  - `rebaseLocalPathAfterAdoption` (`:408-436`) reads the canonical `config.yaml` (`:409-410`). A malformed file is left alone (`:415-419`). When `repo.localPath` is inside the legacy directory, it is rewritten to the same relative path under the canonical directory (`:425-430`). The file is then written with `writeFileAtomic` (`:435`).
  - `projectsRootDir` (`:449-451`). `writeAnchorFile` (`:459-462`) writes the `anchor` file with a trailing newline. `readAnchorFile` (`:465-474`) returns the trimmed text, or `null` when the file is absent or unreadable.
  - `writeWorkspaceRoot` (`:484-491`) writes the `root` file at `<dataHome>/workspaces/<managedMcpWorkspaceId(root)>/root`. It does nothing when the file already holds `root` (`:488`).
  - `staleWorkspaces(dataHome, currentRoot)` (`:515-552`) returns `[]` when git gives no common directory (`:516-518`). Candidates are 12-hex directories that do not match the current checkout's id, by path or realpath (`:521`, `:531-533`). A candidate with a `root` file is stale unless `isLiveCheckout` or `isLiveProjectCheckout` holds for it (`:543-544`). Without a `root` file, a `local-agent/` subdirectory keeps it (`:547`). Otherwise it is stale only when `completeWorktreeList` lists checkouts and none has its id (`:548-550`).
  - `pruneWorkspaceDirs` (`:555-561`) removes each stale directory recursively and returns the list.

### src/utils/path-safety.ts

- `assertSafePath(target, allowedRoots)` (`:15-26`) resolves symlinks, then throws `Path traversal detected` when the target is outside every root (`:23-25`).
- `assertWithinRoot(root, candidate, message?)` (`:42-49`) compares lexically and does not follow symlinks (doc `:29-35`); it throws on escape (`:46-47`).
- `resolveReal` (`:67-75`) resolves the parent of a missing path.
- `assertSafeResourceName(name)` (`:104-133`) throws for a null byte (`:107`, `:121`), invalid percent-encoding (`:116`), a path separator (`:126`) and an absolute path (`:131`). It decodes once first (`:114`).
- Callers: `src/post-pull.ts:28` (import `assertSafePath`); `:99` (call).

### src/utils/pending-learnings.ts

- `pendingLearningsDir(localConfig)` (`:27-33`): self mode uses `<data home>/pending-learnings` (`:29`); otherwise a sibling of the repo checkout (`:32`).
- `queueLockPath(home)` (`:44-49`) is `<teamai home>/locks/queue-<sha256(realpath(home))[:16]>.lock`. The comment (`:36-43`) says the lock lives outside `home` so a migration rename does not take it.
- `QUEUE_LOCK_ATTEMPTS = 30` and `QUEUE_LOCK_RETRY_MS = 100` (`:58-59`): about three seconds (comment `:56-57`).
- A held lock gives a message that another command is moving the queued learnings (`:155`).
- Callers: `src/contribute.ts:23` (imports `pendingLearningsDir`, `queueWriteRefusal`, `savePendingLearning`); `:84`.

### src/utils/pending-push.ts

- `isRecordedItem(recorded, item)` (`:35-39`): types must match (`:36`); a new item matches by name (`:38`), an existing one by `relativePath` (`:38`).
- Callers: `src/push.ts:14` (import); `:723` (call).

### src/utils/powershell.ts

- `windowsPowerShell()` (`:12-`) probes `<root>/System32/WindowsPowerShell/v1.0/powershell.exe` for the roots `SystemRoot`, `C:\Windows` and `windir` (`:15-22`), once per process (`:13`). It falls back to `powershell.exe` on PATH (`:19`).
- Callers: `src/hook-dispatch-cli.ts:28` (import); `:281` (call).

### src/utils/pre-push-sync.ts

- `syncTeamUpdatesToLocal(teamConfig, localConfig, baseRevs, placedRules?, delivered?)` (`:60-`) returns when there is no base revision (`:67-69`).
- `delivered` records each copy the sync writes, so a later pull does not read it as a member edit (doc `:56-58`).
- Callers: `src/push.ts:17` (import); `:2067` (call).

### src/utils/prompt.ts

- `isInteractive()` (`:27-31`) is false without a TTY (`:28`); it is also false when `CI` or `TEAMAI_NONINTERACTIVE` is set (`:30`; doc `:18-26`).
- `envFlag(name, env)` (`:34-38`) is true for a non-empty value other than `0` or `false`.
- Callers: `src/push.ts:46` (import `askQuestion`, `askSelection`, `isInteractive`); `:342` (`!isInteractive()`).

### src/utils/repo-attribution.ts

- `NON_REPO_LEAVES` (`:19`) names folders that are not a repository label [the members were not Read].
- `checkout` and `bare` detection uses `.git` and `HEAD` plus `objects` (`:115-117`).
- Export `attributeRepo`, `canonicalRepo`, `repoKeys` (`:57` and others).
- Callers: 4 non-test files import the module (file-level match), among them `codebase-extract.ts`, `dashboard-collector.ts`, `session-analytics.ts`.

### src/utils/repo-cache.ts

- `getCacheRoot()` (`:18-20`) returns `TEAMAI_CACHE_DIR` when set, else `<home>/.teamai/cache/repos`.
- `assertSafeRepoCachePath(cacheDir)` (`:25-35`) checks the path is under the root (`:28`), is not the root (`:31`), and passes `assertSafePath` (`:34`).
- `getRepoCacheDir(provider, owner, repo)` (`:44-`) throws `Invalid repository cache path` for empty, dot-only, colon or backslash segments (`:48-51`).
- `LAST_SYNC_FILE = 'LAST_SYNC'` (`:11`) is written beside the cache (`:81`) and read back (`:92-96`).
- Callers: 2 non-test files import the module (file-level match), among them `clone.ts`, `import-repo.ts`.

### src/utils/reports-branch.ts

- `reportsBranch` worktree dir is `KNOWLEDGE_WORKTREE_DIRNAME` under the business root (self mode) or the data home (`:307-308`).
- Refuses with `EmptyRepoError` when the repository has no commits (`:315-316`), since a worktree needs a base commit (comment `:311-314`).
- The knowledge checkout has a lock beside it, `KNOWLEDGE_LOCK_FILENAME` (`:328`). A held lock throws `CheckoutRefusedError` (`:330-334`), so two commands do not share the checkout.
- `votesDir` is `<reports checkout>/votes` (`:83`).
- Callers: 33 non-test files import the module (file-level match), among them `bootstrap.ts`, `dashboard/benchmarks.ts`, `dashboard/scorers.ts`.

### src/utils/search-index.ts

- Importers (grep of `search-index.js`, non-test): eleven files, including `src/migrate.ts`, `src/viz.ts`, `src/contribute.ts`, `src/init.ts`, `src/recall-quality.ts`, `src/recall.ts`, `src/pull.ts`, `src/digest.ts`, `src/lint-resource-graph.ts` and `src/resources/desired.ts`.

- Shared index `<dataHome>/search-index.json` (`:67`); workspace indexes `<dataHome>/workspaces/<name>/search-index.json` (`:78`, `:92`); global fallback `<home>/.teamai/search-index.json` (`:110`).
- `dropIndexesAfterSourceUpdate(localConfig)` (`:64-71`) removes the shared index unless it is the own index (`:69`), then drops checkout indexes (`:70`). The doc comment (`:57-63`) gives the reason.
- `dropCheckoutIndexes(dataHome, keep?)` (`:77-96`) removes each workspace's index except `keep`; a missing workspaces dir returns (`:84`).
- `dropAllSearchIndexes(dataHome)` (`:103-106`) is for a re-init that changes the install kind (doc `:98-102`).
- `dropCheckoutIndexes` (`:83-85`) returns quietly on `ENOENT` for the workspaces directory and rethrows any other error.
- `dropIndexesAfterRebuild(localConfig)` (`:53-56`) delegates to `dropIndexesAfterSourceUpdate` when `stepRole` is set (`:54`). Otherwise it drops every checkout index except the project's own (`:55`).
- `buildIndex` (`:1047-1083`) builds the index in memory, then writes it with `writeJsonAtomic` to `opts.indexPath` or `getSearchIndexPath()` (`:1065`, `:1068`). On a failed write it removes the previous file (`:1071`) and warns, either that the previous one was removed or that it could not be (`:1071-1077`). It rethrows the error (`:1079`). The warning tells the member to run `teamai pull`.
- `loadIndex` (`:1294-1302`) reads JSON from `indexPath` or `getSearchIndexPath()` (`:1295`). It returns null when the file is missing, unparsable, or has no `entries` array (`:1297-1299`). A torn file therefore reads as an empty index until the next rebuild (`:1063-1064`).
- `indexInMemory` (`:1097`) traces provenance only when the environment variable named by `RECALL_TRACE_ENV` is `'1'` (`:1158`).
- `MAX_DOC_BYTES` = 50 KB (`:139`).
- Callers: 11 non-test files import the module (file-level match), among them `contribute.ts`, `digest.ts`, `init.ts`.
- **Read in the completion pass, `:108-1589` (the whole file after `:107`):**
  - Domain inference: `TECHNICAL_TAGS`, `OPS_TAGS` and `SUPPORT_TAGS` (`:146-192`) are the tag vocabularies, which include two-character CJK terms because the tokenizer emits bigrams (`:154-159`). `TECHNICAL_PATH_PATTERNS`, `OPS_PATH_PATTERNS` and `SUPPORT_PATH_PATTERNS` (`:196-198`) are path fragments. `DOMAIN_WEIGHT` (`:206-213`) holds the query-domain by entry-domain multipliers. `inferQueryDomain` (`:223-246`) and `inferDomain` (`:281-341`) break ties technical, then ops, then support. `inferDomain` takes an explicit `domain:` frontmatter value first (`:287-295`), then tags (`:297-320`), then path (`:322-335`), then type (`:337-340`), else `neutral`.
  - `TYPE_BONUS` (`:249-254`): skills and rules 1.1, learnings and docs 1.0. `CODEBASE_INDEX_FILENAME` and `CODEBASE_FULL_FILENAME` (`:260`, `:265`) and `CODEBASE_INDEX_WEIGHT_BOOST` 1.5 (`:270`). A full `codebase.md` is skipped when a `codebase-index.md` sits beside it (`:563-572`).
  - `LearningFrontmatterSchema` (`:352-359`) reads `title`, `author`, `date`, `tags` and the comma-separated `Tags` spelling. A wrong type reads as absent. `parseLearningDoc` (`:365-394`) returns null for empty content (`:369`). It falls back to tolerant frontmatter parsing when strict YAML fails (`:376-381`).
  - `titleFromFilename` (`:400-406`) removes `.md`, the date suffix and the separators.
  - `aggregateVotes` (`:417-463`) reads the votes from either the `votes` directory or the index vote files (`:422-426`). The v2 schema scores `recalled_count × 0.3 + upvoted_count × 1.0` (`:439`). The v1 schema counts one per vote (`:448`). A file that fails to parse is logged as an error (`:454`). Confidence comes from `computeConfidence` (`:460`).
  - `BuildReads` (`:476-487`) is the per-build state: votes, unreadable paths, the given paths, the previous entries, a set of previous entries already kept, the cached file records, and the read counts. `FILE_DERIVATION` (`:501`) is the revision key of the cache, which includes the Node and ICU versions.
  - `fileFingerprint` (`:503-512`) is the device, inode, size and mtime and ctime. `derivedEntry` (`:514-519`) drops the votes, hotness and confidence fields. `keptUnder` (`:533-545`) returns the previous entries under an unreadable path, once each (`:542`).
  - `entryFromMdFile` (`:553-700`): a path under a given-unresolved path returns the kept entry (`:577`). A reused cached file is returned when the fingerprint matches (`:589`), or when the content hash matches after a stable stat (`:605`). An unreadable file is recorded in `unreadable` and its kept entry is returned (`:593-597`). Content over 50 KB is truncated (`:616-619`). Tokens are the title, tag and body tokens, with `title:`, `tag:` and `type:` prefixes (`:646-654`). A `related:` block and local links become relations for rules, docs and learnings (`:667-684`).
  - `entriesFromMdFiles` (`:710-731`) runs `READ_CONCURRENCY` 32 reads at a time, and keeps the file order (`:703`, `:708`).
  - `listDir` (`:745-756`) returns null for an unlistable directory, which is recorded in `unreadable`. A missing directory is empty (`:751`). Drafts and ignored names are filtered (`:749`).
  - `listMdFilesUnder` (`:763-788`) recurses into subdirectories, using the kept entries of an unlistable one (`:772`). `collectFlatMdEntries` (`:791-805`) lists the top level of a learnings root.
  - `collectLearningsEntries` (`:817-845`) indexes the flat root, then each active namespace's directory (`:829-842`). A duplicate learning id across roots keeps the first root's entry (`:822-826`). Subdirectories outside the namespaces are skipped (`:811-812`).
  - `collectRecursiveMdEntries` (`:854-870`) and `collectListedMdEntries` (`:873-883`) index docs and rules, with `docs/` and `rules/` tree paths (`:868`, `:879`).
  - `collectSkillEntries` (`:892-938`) walks `skills/<name>/SKILL.md` and `skills/<ns>/<name>/SKILL.md`. A skill kept as one file counts only at the root or one namespace deep (`:925-931`). `collectSkillDirEntries` (`:975-984`) indexes an explicit list of skill directories, and `skillDirTreePath` (`:960-967`) returns the team-tree path below the last `skills/` segment.
  - `IndexedSkills` (`:945-951`) is either the delivered directories or `keep-indexed`, which reuses the previous skill entries (`:1185-1186`).
  - `BuildIndexOptions` (`:987-1038`) lists the inputs. Learnings roots are ordered by precedence (`:990-995`). A docs or rules file list replaces the walk (`:1005-1017`). `skills` replaces `skillsDir` (`:1023-1024`). `unreadable` and `children` are optional (`:1035-1037`).
  - `buildIndex` (`:1047-1083`) accepts the old positional signature (`:1057-1059`). It writes the index atomically (`:1068`). A write failure removes the previous index, so recall does not serve stale entries (`:1071-1072`). If the removal also fails, it warns that recall may return stale entries (`:1075-1076`).
  - `warnUnreadable` (`:1086-1091`) names up to three unreadable paths.
  - `indexInMemory` (`:1097-1271`) aggregates votes (`:1103-1109`), reads the previous index once (`:1114-1121`), and keeps the cached records whose derivation and entry fingerprints match (`:1124-1134`). It runs each collector in turn (`:1167-1195`), and annotates hotness from `annotateHotness` (`:1209-1212`). It builds document frequencies overall and per domain (`:1218-1231`). It records provenance only when trace is enabled and nothing is unreadable (`:1253-1267`).
  - `isLegacyIndex` (`:1278-1289`) is true for an older schema version, or for a missing `df` or `dfByDomain`, or for an entry with no type or domain. `loadIndex` (`:1294-1302`) returns null for a missing or unparsable index, or one with no `entries` array (`:1297-1299`).
  - `SearchResult` (`:1305-1319`) carries `score`, `rankScore`, `matchedTerms` and `missingTerms`. `dedupKey` (`:1336-1345`) identifies a duplicate by type, domain, title, date, author and token set.
  - `TITLE_LENGTH_SCALE` (`:1357`) is 4.5. `QUERY_STOP_TOKENS` (`:1371-1377`) are question words dropped from a query.
  - `search` (`:1395-1589`): tokens are filtered by `QUERY_STOP_TOKENS` (`:1402`). Query length normalises the sum by the square root of the query token count (`:1448-1499`). A title match scores 3 times IDF, a tag match 2, and a body match 1 (`:1474-1484`). An entry needs a title or tag match, unless it is a doc (`:1495`). The vote bonus is 0.5 per vote, capped at 5 (`:1501`). The domain and type multipliers apply (`:1505-1507`). `codebase-index.md` gets its boost (`:1510-1512`). The hotness penalty applies below 1.0 (`:1515-1517`). The ranking score divides the title term by the title length normalisation (`:1535-1537`). Results sort by rank score, then date (`:1561-1565`). Duplicates are removed before the limit is applied (`:1578-1586`).

### src/utils/session-id.ts

- `AGENT_SESSION_ENV` (`:23-34`) lists the environment variables that carry an agent session id, one per tool, in priority order (doc `:14-22`).
- `AGENT_FAMILY` (`:58-`) maps each variable to its tool family; `CLAUDE_SESSION_ID` is an alias of CodeBuddy and comes after `CODEBUDDY_SESSION_ID` (`:56-57`).
- The id is read in order: the payload's `sessionId` (`:150-152`), then `conversation_id` (`:154-156`), then `CLAUDE_SESSION_ID` (`:158-160`), then a fallback from the parent process id (`:162`).
- `agentSessionIdFromEnv()` (`:52-54`) returns the id of the first set variable.
- Callers: 16 non-test files import the module (file-level match), among them `contribute-check.ts`, `contribute.ts`, `dashboard-collector.ts`.

### src/utils/shell-command.ts

- `REDIRECT` regex (`:57`) and `ESCAPABLE` (`:60`) recognise shell redirections and characters that need escaping.
- `HOME_REF` (`:62`) matches `~`, `$HOME` and `${HOME}` followed by a separator.
- `GET_CONTENT_PATHS` and `GET_CONTENT_SWITCHES` (`:269-270`) are PowerShell `Get-Content` parameter sets; `WINDOWS_ONLY_READERS` = `type`, `gc` (`:317`).
- Exports `ShellOperator` (`:15`), `Redirect` (`:17`) and `SimpleCommand` (`:24`), the types of `simpleCommands` (`:82`). Callers: 3 non-test files import the module (file-level match), among them `recall-adoption.ts`, `skill-use.ts`, `utils/tool-call.ts`.

### src/utils/shell-profile.ts

- `SHELL_PROFILE_CANDIDATE_NAMES` (`:8`) lists the profile files teamai may write to.
- `detectShellProfile(platform, shell)` (`:41-63`): a zsh shell writes `$ZDOTDIR` or `~` `.zshenv` (`:51-53`); on win32 the first existing of `.bash_profile`, `.bash_login`, `.profile` (`:55-61`); otherwise `~/.bashrc` (`:63`).
- The doc comment (`:11-40`) records why `SHELL` is checked before the platform branch.
- Callers: 11 non-test files import the module (file-level match), among them `claude-hook-host.ts`, `doctor-delivery.ts`, `hermes-hooks.ts`.

### src/utils/tags.ts

- `TAGS_FILE = 'tags.yaml'` (`:9`) in the team repo root (`:47`).
- `loadTagsConfig(repoPath)` (`:46-60`) returns null when the file is missing (`:49-51`), or when YAML fails to parse (`:55-58`, with a warning). Otherwise it returns the schema's data, or null (`:54`).
- Callers: 5 non-test files import the module (file-level match), among them `dashboard/resources-skills.ts`, `dashboard/resources.ts`, `resources/desired.ts`.

### src/utils/team-codebase-paths.ts

- `TEAM_CODEBASE_DIR = 'team-codebase'` (`:5`), a folder under `docs/`.
- `getTeamCodebasePaths(cwd, output?)` (`:26-35`): the root is `output` when given, else `<cwd>/docs/team-codebase` (`:27`); it derives `index.md`, `domains` and `repos` (`:31-33`).
- Callers: 1 non-test file imports the module (file-level match), among them `import-iwiki.ts`.

### src/utils/team-history.ts

- `historicalVersions(repoPath, pathspec, options)` (`:37-`) returns every distinct version of the path in history, newest first, merges included and renames not followed (doc `:30-36`). It returns an empty list when the path never existed and null when git cannot read history (doc `:34-35`).
- Callers: 6 non-test files import the module (file-level match), among them `hooks.ts`, `mcp-reconcile.ts`, `resources/delivered-copies.ts`.

### src/utils/team-revision.ts

- `TEAM_REMOTE_REFS = 'refs/remotes/origin/'` (`:15`).
- `isTeamRemoteRevision` (`:17-27`) is true when some `origin/*` ref contains the revision (`:19-23`).
- `remotelyReachableRevision(root)` (`:30-43`) returns the checked-out commit only when the team remote reaches it (`:34`), with the repository root (`:37`); otherwise undefined.
- Callers: 3 non-test files import the module (file-level match), among them `scorers/cache.ts`, `scorers/run-scorers.ts`, `workflow/cache.ts`.

### src/utils/teamwiki-root.ts

- `resolveTeamwiki({ output, dryRun })` (`:30-36`): `--output` gives `<output>/teamwiki` (`:31`); otherwise the team repo's `teamwiki` folder (`:35`), and it throws when no team repo is configured (doc `:28`).
- `assertTeamwikiWritable` (`:42-46`) refuses a team clone checked out at a fixed commit (doc `:38-41`).
- `lockTeamwiki(target, runDir?)` (`:56-`) takes the import lock (`:57-59`); a teamwiki outside a team repo is locked the same way (doc `:49-50`).
- Callers: 8 non-test files import the module (file-level match), among them `codebase-cmd.ts`, `codebase-upgrade-wiki.ts`, `deep-enrich.ts`.

### src/utils/tokenizer.ts

- `MAX_TOKENIZE_CHARS = 50_000` (`:24`): input is cut to this length (`:31`).
- Uses `Intl.Segmenter` with `zh-CN` word granularity (`:26`) and adds bigrams for runs of single CJK segments (`:35-43`).
- The comment at `:18-23` says a change that starts producing new tokens must bump `SEARCH_INDEX_VERSION`, else recall silently misses them.
- Callers: 3 non-test files import the module (file-level match), among them `code-knowledge-recall.ts`, `maintenance/quality-update.ts`, `utils/search-index.ts`.

### src/utils/toml.ts

- `withoutTomlBom(source)` (`:2`) removes a UTF-8 byte order mark before TOML is parsed.
- Callers: 4 non-test files import the module (file-level match), among them `codex-project-trust.ts`, `mcp-reconcile.ts`, `models/switch.ts`.

### src/utils/tool-call.ts

- `ToolCategory` (`:29`) is `read`, `shell`, `search`, `list` or `unknown`; `ToolStatus` (`:31`) is `success`, `failure` or `unknown`.
- `ToolCall` (`:33-47`) carries `paths`, `simple`, `command` and `output`.
- `CATEGORY_OF` (`:53-`) maps tool names to categories; `LISTS_BY_DEFAULT` = `Grep`, `grep_code` (`:86`); `READ_SELECTORS` = `omp` (`:89`).
- `STATUS_LINE` (`:200`) and `SHELL_DIAGNOSTIC` (`:257`) are text patterns for the output.
- Callers: 2 non-test files import the module (file-level match), among them `recall-adoption.ts`, `skill-use.ts`.

### src/utils/tool-names.ts

- `IDE_TO_CLI` (`:14`) and `AGENT_TYPE_ALIASES` (`:33`) map IDE-style tool and agent names to CLI names [the map entries were not Read].
- Callers: 12 non-test files import the module (file-level match), among them `builtin-hooks.ts`, `coauthor-reconcile.ts`, `contribute-check.ts`.

### src/utils/warn-once.ts

- `shown` (`:8`) holds each message shown in the run; `warnOnce(message)` (`:11-17`) returns false and prints nothing for a repeat.
- `errorOnce` (`:20`) and `debugOnce` (`:34`) follow the same pattern. `resetWarnOnce` (`:41`) clears the set.
- Callers: `src/resources/agent-folders.ts:60` (`warnOnce`, used at `:60`).

### src/utils/yaml.ts

- `mergeTeamConfig(base, pending, destination)` (`:6-58`) is a three-way merge of top-level keys. It throws when the destination removed `teamai.yaml` but the base had it (`:7`), and when a key changed on both sides differently (`:35-37`, `:50`: `Conflicting keys`).
- A merged document that does not re-read to the expected values throws (`:56-57`).
- Callers: 2 non-test files import the module (file-level match), among them `push.ts`, `utils/git.ts`.


---

## Coverage

- Files covered: 143 of 143 in scope (scorers 44, resources 41, utils 58). No file skipped.
- Caller lists were limited to one to three importers per export, found by grep on import and call lines. Where the grep returned only a same-name collision, the bullet says so.
- Completion pass: `src/scorers/cache.ts`, `src/scorers/run-judging.ts`, `src/scorers/score-subjects.ts` and `src/utils/partition.ts` are read in full. The six large files are now read through their bodies as well, with the ranges stated in each section:
  - `src/resources/agents.ts`: `:201-2707` (the class and module helpers). Lines `:1-200` are read only where cited, plus the trivial lines `:2113-2117` and `:2141-2142`.
  - `src/resources/rules.ts`: `:1-2176`, all read.
  - `src/resources/skills.ts`: `:1-1687`, all read.
  - `src/utils/git.ts`: `:1-2456` read in this pass, except `:1833-1877` (`readAnchors` and `WorktreeListEntry`), which is from the earlier pass.
  - `src/utils/search-index.ts`: `:108-1589`, all read. `:1-107` is from the earlier pass.
  - `src/utils/branch-worktree.ts`: `:1-1615`, all read. `:480-571` is from the earlier pass.
- Each "Still not read" bullet has been updated; no range in these six files is left unread except the lines named in the agents and git bullets above.
- Some files carry Chinese comments in source. They were read for purpose only and are not quoted here. One Chinese string is user-facing: `src/resources/agents.ts:669` (a warning on a comparison failure), which breaks the rule that CLI output is English.

## Verified names (gap closure, 2026-12-04)

Facts checked against the source at `56fabd9e` while closing open gaps from the K4 runs. Each bullet is one verified name with its location.

- shareGate is exported at src/skill-content.ts:153 and resolves through gateFor and shareBlock (which blocks on read-only http repos and on recall being off); its callers are contributeHintAllowed (src/skill-content.ts:206), blockReason (src/skill-content.ts:227), and the Stop-hook path via contributeHintAllowed (src/hook-handlers.ts:702, 756).
- The pull-side reader is filterByTags (src/utils/tags.ts:72), called for skills at src/resources/desired.ts:427 (inside resolveDesiredSkills, src/resources/desired.ts:392) and for rules at src/resources/desired.ts:665, and by the dashboard at src/dashboard/resources.ts:97.
- orderScore is a local arrow function (`const orderScore`, src/recall.ts:1400) inside the exported recall function (src/recall.ts:1094), used as the comparator for scoped search results at src/recall.ts:1412.
- The reminder state is a `pendingHint` field in the session state file (sessionStateDir()/<session>.json), which promptAnswersInForeground (src/hook-fast-path.ts:188-192) checks; the offer is built by reminderOffer (src/session-share.ts:137, not exported); the writer of `pendingHint` was not read.
- maskEnvValue (src/resources/env.ts:147) shows the first two characters then ****, or **** for values under four characters, and src/env-listing.ts:99 applies it unless the reveal option is set.
- The gate is contributeHintAllowed (src/skill-content.ts:201), which asks shareGate (src/skill-content.ts:153); it is called from src/hook-handlers.ts:702 and 756 and src/contribute-check.ts:882.
- maskEnvValue (src/resources/env.ts:147) is the masking function, used by src/env-listing.ts:99.
- `scoreCommand` at src/score-commands.ts:252 branches as follows: a bare `--drain` calls `drainHere()` and returns (src/score-commands.ts:255-258); otherwise it calls `score()` and dispatches to `startScore` when the result has `start` (src/score-commands.ts:264), to `startTry` when it has `tryFiles` (src/score-commands.ts:265), and otherwise writes the envelope (src/score-commands.ts:266).
- The recall subagent's caller value is the constant `RECALL_SUBAGENT = 'teamai-recall'` at src/recall-adoption.ts:56, used at src/recall-adoption.ts:385 to attribute a run whose `caller` or the claim's `agentType` matches it; the hidden `--caller <name>` option is declared at src/index.ts:1619 and documented at src/recall-log.ts:89.
- `teamai hooks inject` runs `hooksInject` (src/hooks-cmd.ts:147), which calls `reconcileTeamHooksForConfig` (src/hooks.ts:5275), which calls `reconcileHooksToAllTools` (src/hooks.ts:5416, defined at src/hooks.ts:4177) whose `tool === 'hermes'` branch (src/hooks.ts:4283-4300) calls `injectHermesHooks` (src/hermes-hooks.ts:451); `injectHooksToAllTools` (src/hooks.ts:4059, Hermes branch at 4111) is a different chain used by pull (src/pull.ts:3733) and local-agent (src/local-agent.ts:7023).
- `buildEnvDeliveryCheck` (src/doctor-delivery.ts:2369) gets `isLoaderOwed` from `envDeliveryProblems` (src/doctor-delivery.ts:2467) and, when it is set, calls `directoryEnv` from src/resources/env-loader.js (src/doctor-delivery.ts:2372-2374); its callers were not verified.
- readableReportsWorktree(config, options) is defined at src/utils/reports-branch.ts:105 (siblings ensureReportsWorktree at :61 and refreshReportsWorktree at :91) and is called from src/pull.ts:2066, src/stats.ts:68 and src/viz.ts:223.
- gcCache(opts) at src/utils/cache-index.ts:303 removes entries whose last_used is older than staleDays unconditionally, then evicts the oldest by last_used until the total is at or below maxBytes times targetRatio, when it is still above maxBytes; the caller is src/cache-cmd.ts:159.
- gcCache is defined in src/utils/cache-index.ts:303 and imported by src/cache-cmd.ts:4.
- whileTeamwikiLocked(wikiRoot, write) at src/utils/teamwiki-root.ts:88 wraps DeepEnrich.plan in the deep-enrich-plan action at src/index.ts:1986 onward, locking the teamwiki and releasing it in finally.
- loadCacheIndex() at src/utils/cache-index.ts:125 throws for an index over 10MB, returns emptyIndex() with a log.debug on an unrecognized format (schema failure), and returns emptyIndex() silently on ENOENT or with a debug log on other read or parse errors; it does not throw.

## Verified names (gap closure, run 97)

- The check that a team's `teamai-score` keeps the default's inputs, input defaults and outputs is `contractProblems(team, shipped)` (`src/scorers/score-override.ts:131`); its missing-contract refusals use code `score_override_contract` (`:133`, `:155`). The codes are listed in `ScoreOverrideCode` (`:16`).

## Verified names (gap closure, round 2)

- The contribute handler (src/contribute.ts:334) queues the note first and publishes it through publishQueuedLearnings at src/contribute.ts:478, while the reminder is decided by contributeHintAllowed (src/skill-content.ts:201), called from src/contribute-check.ts:882.
- generateDigest reads learnings through indexableLearningsRoots(localConfig) (src/digest.ts:603 and 612), which returns the read roots and leaves out a write root owned by another repository, a git or self mode switch (src/utils/learnings-roots.ts:104-112).
- projectSlug(anchor) is '<safe-path>-<sha256 of the normalized anchor, first 16 hex>' (src/utils/partition.ts:219-221), stored under projectsRootDir() which is ~/.teamai/projects (src/utils/partition.ts:449-450).
- knownSecrets returns the mask of the environment's secrets (collectEnvSecrets(env), src/env-resolution.ts:507), the member's own values of declared secret keys (personalSecrets, src/env-resolution.ts:486) and the team store's secrets (teamSecretsOf(teamEnv.secrets), src/env-resolution.ts:507); whether the machine store reaches that mask was not traced (it is read at src/env-resolution.ts:133).
- All eight score_override_* codes defined at src/scorers/score-override.ts:16 appear as expected results in src/__tests__/score-override.test.ts (score_override_contract at :67-71 and others), so the alias case is not the only one covered.
