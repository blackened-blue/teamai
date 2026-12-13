# Sessions and Scoring Internal Design
<!-- search-anchor: Sessions and Scoring, C8, teamai score, teamai session, session capture, finished sessions, scrub, scorer, rubric, judge, teamai-score, label, benchmark, token usage, drain -->
> Project: teamai-cli | Repository: https://github.com/Tencent/teamai-cli | Architecture layer: L2 Orchestration (Capture and score sessions)
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (branch main)
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.8 Sessions and scoring](./teamai-cli-Technical-Architecture.md#48-sessions-and-scoring)

> Evidence tags: all `file:line` citations are relative to the repository root. A claim not traced to code in this pass is named as such.

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Captures each coding session through hooks, archives and scrubs finished sessions, and judges their work by running scorers through `teamai-score` workflow runs. |
| **Architecture layer** | L2 Orchestration → session capture and judging; every judgment is a `prompt` step inside a workflow, never a direct AI call. |
| **Upstream components** | Hooks `session-start` and `Stop` events (`src/hook-dispatch-cli.ts:657-663`, `src/hook-handlers.ts:198-204`); CLI `teamai score` and `teamai session` groups (`src/index.ts:1050`, `src/index.ts:1392`); Workflow engine for each run (`src/workflow-commands.ts:505`).; C1 CLI core (reverse link from 13); C4 Dashboard (reverse link from 12); C5 Hooks (reverse link from 10); C9 Tool adapters (reverse link from 04); C13 Dev and verification (reverse link from 11) |
| **Downstream components** | Workflow engine (`teamai-score`, `teamai-finished-sessions`, `teamai-share-session`, `teamai-try-scorer`); Tool adapters for session readers and token formats (`src/token-usage/index.ts:12-22`); Dashboard C4 (`/api/sessions` at `src/dashboard.ts:538` rebuilds sessions from the dashboard event store via `rebuildSessions`, `src/dashboard-collector.ts:1890`; `/api/session-sharing` at `src/dashboard.ts:627` calls `readSessionSharing`, `src/dashboard/session-sharing.ts:138`, which imports `agent-session`, `captures`, `session-policy`, `session-publish` and `session-work` (`src/dashboard/session-sharing.ts:11-16`); `src/dashboard/scorers.ts:22` imports `session-flow/sync.ts`); team repo `sessions/` directory (`src/session-flow/sync.ts:791`); shipped scorers (`scorers/*.md`).; C9 Tool adapters (reverse link from 04); C10 Runtimes (reverse link from 05); C11 Default resources (reverse link from 02) |
| **Code entry** | `src/score-commands.ts` → `scoreCommand()` (line 252); capture `src/session-flow/captures.ts` → `SessionCaptures.atStart()` (line 114); finished sessions `src/session-flow/finished-sessions.ts` → `FinishedSessions.start` (object at line 503). |
| **Core mechanisms** | Score plan and verbs `plan, evidence, stage, label, write, publish, settle` (`src/score-verbs.ts:271`); judge is a `prompt` step inside `teamai-score` (`workflows/teamai-score.yaml:71`); scrub before publish (`src/session-flow/scrub.ts:314` `scrubSession`); drain at unattended end (`src/score-drain.ts:551` `Drain`). |
| **Mutual exclusion** | Label store and mark state are per data home (label writes hold `scores/labels.lock`, `src/scorers/label-store.ts:117-121`); a judgment run is one workflow run, so the workflow engine's run lock applies (`src/workflow/store.ts:62`). |
| **Data flow** | Hook payload → `SessionCaptures.atStart/atStop` → `<dataHome>/sessions/captures/<platform>/<sessionId>` (`src/session-flow/captures.ts:98`) → finished session list → `teamai-score` (plan, evidence, judge, label, write) → label store and team `scores/` records. |
| **Tech stack** | TypeScript + zod (`src/session-flow/captures.ts:27` `SessionCaptureSchema`) + YAML workflows (`workflows/teamai-score.yaml`) + rubric files `scorers/*.md`. |
| **Scheduled tasks** | None. Finished-session judging starts from the `session-start` hook (background) through `startFinishedSessions()` (`src/hook-handlers.ts:440`) and from `teamai score --drain` (`src/index.ts:1064`). |

## 📋 Project Overview
Sessions and Scoring has three jobs.

1. Capture: record the start, the stop and the tool version of each coding session from hook events, into the data home (`src/session-flow/captures.ts:98`, `:114`, `:180`).
2. Archive: list finished sessions, scrub them and publish them to the team repo's `sessions/` directory when policy allows (`src/session-flow/finished-sessions.ts:503`, `src/session-flow/sync.ts:791`).
3. Score: judge work against scorer rubrics through a `teamai-score` run per subject, then store the label (`src/score-commands.ts:252`, `workflows/teamai-score.yaml`).

Benchmarks and token usage are adjacent features in the same component: a benchmark suite is planned from sessions and runs (`src/benchmark/start.ts:80`), and token usage is read from seven tool formats (`src/token-usage/index.ts:12-22`).

```
 hook events                       teamai score / teamai session
 session-start  Stop               (CLI)
     │            │                  │
     ▼            ▼                  ▼
  SessionCaptures (atStart, atStop)  scoreCommand (score-commands.ts:252)
     │                                │
     ▼                                ▼
  data home sessions/captures/…    teamai-score run per subject
     │                                │ plan → evidence → judge (prompt) → label → write → publish → settle
     ▼                                ▼
  finished sessions  ─────────►  teamai-finished-sessions run (sessions, share, lapsed, rescore)
```

## 🏗️ Architecture Design
### Sub-modules
| Module | Role | Key symbols (file:line) |
|---|---|---|
| Score command | Entry for scoring, with a drain route | `scoreCommand` (`src/score-commands.ts:252`), `subjectWords` (`:275`) |
| Score verbs | Steps of a score run as CLI verbs | `ScoreVerbs` (`src/score-verbs.ts:271`): `plan`, `evidence`, `stage`, `label`, `write`, `publish`, `settle`, `subjects`, `report` |
| Scoring definition | Judging workflow names and their roles | `SCORE_WORKFLOW`, `FINISHED_WORKFLOW`, `TRY_SCORER_WORKFLOW` (`src/scorers/judging-workflows.ts:7,10,13`), `JUDGING_WORKFLOWS` (`:15`) |
| Drain | Work run before an unattended job ends | `Drain` (`src/score-drain.ts:551`) |
| Finished sessions | Lists and starts the finished-session run | `FinishedSessions` (`src/session-flow/finished-sessions.ts:503`), `start`, `backgroundScopes` |
| Session capture | Hook-side capture of start, stop and versions | `SessionCaptures` (`src/session-flow/captures.ts:521`), `atStart` (`:114`), `atStop` (`:180`), `sweep` (`:378`), `list` (`:411`) |
| Scrubbing | Removes secrets and local paths before publish | `textScrubber` (`src/session-flow/scrub.ts:290`), `scrubSession` (`:314`) |
| Labels | Stores each judged label and its reasoning | `LabelStore` (`src/scorers/label-store.ts:181`), `reasoningPath` (`:25`) |
| Default scorers | Variable contract and shipped names | `DefaultScorers` (`src/default-scorers.ts:156`), `VARIABLES` (`:23-27`), `NAMES` (`:40`) |
| Token usage | Reads token counts from tool formats | `readTokenUsage` (`src/token-usage/index.ts:32`), `FORMATS` (`:12-22`) |
| Benchmarks | Plans and runs benchmark suites | `planBenchmark` (`src/benchmark/start.ts:80`), `TaskSourceSchema` (`src/benchmark/suite.ts:349`) |

## 📊 Data Model
No SQL tables. Records are JSON or YAML files in the data home and the team repo.

| Record | Location (code) | Notes |
|---|---|---|
| Capture | `<dataHome>/sessions/captures/<platform>/<sessionId>` (`src/session-flow/captures.ts:98`) | Written by `atStart`/`atStop`; `read` at `:351`. |
| Capture root | `<dataHome>/sessions/captures` (`src/session-flow/captures.ts:379`, `:412`, `:449`) | Swept by `sweep` (`:378`). |
| Session schema | `SessionCaptureSchema` (`src/session-flow/captures.ts:27`) | zod shape of a capture. |
| Team sessions | `<repoRoot>/sessions/` (`src/session-flow/sync.ts:791`) | Published, scrubbed sessions. |
| Scores in team repo | `scores/<member>/<YYYY-MM>.jsonl` on teamai-reports (`src/index.ts:1063`, option text) | Labels only, per the `--push` description. |
| Labels | Label store, reasoning file via `reasoningPath` (`src/scorers/label-store.ts:25`) | One label per subject and scorer. |

Data flow: hook payload → capture record → finished list → scored subject → label → optional publish to team repo `scores/` (labels only) or `sessions/` (scrubbed transcript).

## 🔌 Interface Design
### CLI commands
| Command | Behavior | Source |
|---|---|---|
| `teamai score` | Scores a subject (`--run`, `--session`, `--team-session`), with `--scorer`, `--batch`, `--driver`, `--drain`, `--push` | `src/index.ts:1050`, `src/index.ts:1063-1064`, `src/score-commands.ts:252` |
| `teamai score plan` … `subjects` | Verbs of a score run: `plan`, `evidence`, `stage`, `label`, `write`, `publish`, `settle`, `report`, `subjects` | `src/index.ts:1073-1154`, `src/score-verbs.ts:271` |
| `teamai session save` | Records a scrubbed summary to a monthly log; `--push` also publishes it to the team repo | `src/index.ts:1396-1399` |
| `teamai session` subcommands | `platforms`, `push`, `pull`, `list`, `show`, `resume`, `search`, `rollback` | `src/session-flow/session-cmd.ts:349`, `:366`, `:677`, `:778`, `:862`, `:877`, `:964`, `:1026` |
| `teamai benchmark` | Runs a benchmark suite through the `teamai-benchmark` workflow | `src/index.ts:1005-1007` |

### Internal functions
| Function | Signature (abbreviated) | Source |
|---|---|---|
| `scoreCommand` | `(options: ScoreOptions): Promise<void>` | `src/score-commands.ts:252` |
| `SessionCaptures.atStart` | `(config, tool, payload, env): Promise<string \| undefined>` | `src/session-flow/captures.ts:114` |
| `SessionCaptures.atStop` | `(config, tool, payload): Promise<void>` | `src/session-flow/captures.ts:180` |
| `planBenchmark` | `(config, name, options)` returns the plan or a refusal | `src/benchmark/start.ts:80` |
| `scrubSession` | Scrubbing of a session transcript | `src/session-flow/scrub.ts:314` |
| `readTokenUsage` | `(format: TokenFormatId, source: TokenSource): Promise<TokenReading>` | `src/token-usage/index.ts:32` |

### Hook entry points
| Event | Handler | Source |
|---|---|---|
| `session-start` capture | `SessionCaptures.atStart` called when the event is `session-start` | `src/hook-dispatch-cli.ts:657-663` |
| Session capture handler | `name: 'session-capture'` | `src/hook-handlers.ts:187` |
| Stop capture | `session-end-record` handler calls `SessionCaptures.atStop` | `src/hook-handlers.ts:200-204` |
| Finished sessions | `startFinishedSessions()` runs after the pull handler | `src/hook-handlers.ts:170`, `:176`, `:440`, `:449` |

## ⚙️ Core Flows
### Flow A: `teamai score` for one subject
1. `scoreCommand()` routes `--drain` alone to `drainHere()` (`src/score-commands.ts:252-258`).
2. Otherwise `score(options)` returns either a start, a try, or an envelope (`src/score-commands.ts:260-266`).
3. A start is launched by `startScore()`, a try by `startTry()` (`src/score-commands.ts:264-265`).
4. The run is `teamai-score` (`src/scorers/judging-workflows.ts:7`), whose inputs include `subject`, `scorers`, `label`, `batch`, `demand`, `files`, `store`, `control` (`workflows/teamai-score.yaml:8-23`).
5. Step `plan` runs `teamai score plan` on the host (`workflows/teamai-score.yaml:27-30`).
6. Step `score` iterates plan groups with `for_each` (`workflows/teamai-score.yaml:33-38`).
7. Each group runs `evidence`, then `check`, `ci` and `protected` gates (`workflows/teamai-score.yaml:40-70`).
8. Step `judge` is a `prompt` step that reads only the evidence directory and the scorer rubric (`workflows/teamai-score.yaml:71-88`).
9. Steps `label`, `write`, `publish`, `settle` store and publish the label (`workflows/teamai-score.yaml:89-112`).

### Flow B: finished sessions (background, from the hook)
1. The `session-start` pull handler looks up scopes that score or publish sessions (`src/hook-handlers.ts:170`).
2. Each scope starts `FinishedSessions.start` with the driver from `driveByDefault` (`src/hook-handlers.ts:440-449`).
3. The run `teamai-finished-sessions` has four steps: `sessions`, `share`, `lapsed`, `rescore` (`workflows/teamai-finished-sessions/WORKFLOW.yaml:14`, `:21`, `:28`, `:37`).
4. `sessions` runs `teamai session list --finished` (`workflows/teamai-finished-sessions/WORKFLOW.yaml:17`).
5. `share` runs the `teamai-share-session` workflow as a step (`workflows/teamai-finished-sessions/WORKFLOW.yaml:25`).
6. `lapsed` runs `teamai score subjects --lapsed`, so no subject is judged twice (`workflows/teamai-finished-sessions/WORKFLOW.yaml:33`).

### Flow C: drain at the end of an unattended run
1. `teamai score --drain` runs `drainHere()` in every scope the directory reaches (`src/index.ts:1064`, `src/score-drain.ts:2-5`).
2. Drain starts `teamai-finished-sessions` on `workflows.driver`, else `local`, and reports usage (`src/score-drain.ts:2-5`, `src/score-drain.ts:89`).

```mermaid
sequenceDiagram
  participant Hook as session-start hook
  participant F as finished sessions
  participant R as teamai-finished-sessions
  participant S as teamai-score
  participant J as judge prompt step
  Hook->>F: startFinishedSessions(scope)
  F->>R: FinishedSessions.start
  R->>S: score step per subject (for_each)
  S->>J: judge (prompt, evidence only)
  J-->>S: verdict
  S-->>R: label written, published
```

## 🔧 Configuration
| Item | Default | Description | Impact scope | Source |
|---|---|---|---|---|
| `workflows.driver` | unset (local) | Driver that `score`, `score --drain` and the finished-sessions hook start runs with | Member scope | `src/default-driver.ts:2-4` |
| `sessions.publish` | `ask` attended, `auto` unattended | Whether finished sessions are archived to the team repo; unattended runs read it | Team repo `sessions/` | `src/session-flow/session-policy.ts:125` |
| `scoring.sessions` | `off` for attended and `auto` for unattended, when no level sets it (`src/scorers/settings.ts:189`) | Whether sessions are scored; a finished-session run reads it | Judging | `workflows/teamai-finished-sessions/WORKFLOW.yaml:11-12` |
| `scorers` input | `[]` | For a pass, the scorers its step pinned; for a session, every scorer with `sessions: true` | One subject | `workflows/teamai-score.yaml:12-13` |
| `demand` input | `auto` | `named` means someone asked for the subject: no sampling, a failed mark reopens | One subject | `workflows/teamai-score.yaml:17` |
| `store` input | `true` | `false` only tries labels: no mark, label, vote or outbox entry is written | Try runs | `workflows/teamai-score.yaml:20-21`, `:25` |
| `control` input | `false` | Judges a session's first prompt alone, the control for a tried rubric | Try runs | `workflows/teamai-score.yaml:22-23`, `:25` |
| `teamai-score` timeout | 336 h | Root run timeout | Judging run | `workflows/teamai-score.yaml:7` |
| `--push` on score | off | Publishes pending labels to `scores/<member>/<YYYY-MM>.jsonl` on teamai-reports | Team scores | `src/index.ts:1063` |
| `--push` on session save | off | Also pushes the summary to the team repo | Team repo | `src/index.ts:1399` |
| `VARIABLES` per default scorer | fixed | Variables each shipped scorer may use: `skill.name`; `doc.id, doc.path, doc.file`; `task.prompt, task.successCriteria` | Default scorers | `src/default-scorers.ts:23-27` |

## 📈 Monitoring and Alerting
- Each score result is reported as a line: a pending label is logged as a warning, a stored one as info (`src/workflow-commands.ts:191-215`, `withPassScoring`).
- `teamai score --drain` prints a line per kind of work and exits 1 when a judgment failed, a publish failed or was left unpublished, a run broke, data is still pending, or a usage report was not sent (`src/score-drain.ts:471-474`).
- Usage is reported to `stats/<member>.yaml` (`src/index.ts:1064`, `src/score-drain.ts:89`).
- No separate metrics export is found in these modules (grep for `metric` and `telemetry` in `src/session-flow` and `src/scorers` returns no hits).

## 🐛 Common Issues and Troubleshooting
| Symptom | Cause | Where to look |
|---|---|---|
| A session is not judged | Scoring is off for sessions, or the subject lapsed | `workflows/teamai-finished-sessions/WORKFLOW.yaml:11-12`, `workflows/teamai-finished-sessions/WORKFLOW.yaml:33` |
| An agent session cannot run `teamai score` itself | Agent sessions may not start a score; the person runs it in their own terminal | `src/score-commands.ts:295` (`insteadOf`) |
| A try run stores nothing | `store: false` | `workflows/teamai-score.yaml:20` |
| Label not in team scores | `--push` not run, or push failed; it stays pending | `src/index.ts:1063` |
| Transcript shows a local path or secret | Scrub did not cover it | `src/session-flow/scrub.ts:290-314` |
| Token counts missing for a tool | Format not in `FORMATS` | `src/token-usage/index.ts:12-22` |

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version, generated from code at the baseline above.
> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (main)
