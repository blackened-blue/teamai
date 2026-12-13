# 67 Deep Branches, Round 23
<!-- search-anchor: Deep Branches, Round 23, src/bridged-team-hooks.ts, src/pull.ts, workflows/teamai-score.yaml, WORKFLOW.yaml, src/scorers/score-subjects.ts, src/init.ts, src/git-exclude-delivered.ts, src/resources/delivered-copies.ts, src/providers/registry.ts, src/score-verbs.ts, teamai-score, membersFilesKept, SessionStart, UserPromptSubmit, runBridgedTeamHooks, resourceSyncFailed, detectProvider, parseGenericGitRepoInput, opencode-plugin, omp-extension, pi-extension, openclaw-hook -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: team-hook bridge reply formats, rescore step, failed pull and earlier deliveries, plain git provider path |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (read-only).
All paths are relative to the repository root. Every cited line was read with the Read tool, unless a note says otherwise.

Summary: four items. Item 1 is partly mismatched with the brief: the three reply formats belong to the hook bridge, not a score bridge. Item 4 has no branch literally named "plain repo"; the plain-git path is the `git` provider.

---

## 1. Bridge reply formats

**Premise check.** The brief asked for the reply formats of the "score bridge". The code has one bridge with three reply formats: the team-hook bridge that teamai runs for tools whose hosts cannot read a Claude hook file (`src/bridged-team-hooks.ts:1-13`). No score-side bridge or label reply parser with `bridge`, `kiro` or `hermes` formats was found (see U1).

**The three formats** (type at `src/bridged-team-hooks.ts:26-33`):

- `bridge` (teamai's own plugin or extension).
  - Block: stdout `{"block": reason}`, exit 0 (`src/bridged-team-hooks.ts:306`).
  - Context: stdout `{"context": text}`, exit 0 (`src/bridged-team-hooks.ts:318`).
  - Used by `opencode-plugin`, `omp-extension`, `pi-extension`, `openclaw-hook`, `agy-hooks` (`src/bridged-team-hooks.ts:44`, `:51`, `:55`, `:59`, `:77`).
- `kiro` (Kiro's hook contract).
  - Block: exit 2, reason on stderr, empty stdout (`src/bridged-team-hooks.ts:307`).
  - Context: plain stdout text plus a newline, exit 0 (`src/bridged-team-hooks.ts:319`).
  - Used by `kiro-hooks` (`src/bridged-team-hooks.ts:63`).
- `hermes` (Hermes shell-hook contract).
  - Block: stdout `{"decision":"block","reason":...}` (`src/bridged-team-hooks.ts:308`).
  - Context: stdout `{"context": text}` (`src/bridged-team-hooks.ts:320`).
  - Exit code becomes 1 when there is stderr, because Hermes shows stderr only on a nonzero exit (`src/bridged-team-hooks.ts:298-300`).
  - Used by `hermes-plugin` (`src/bridged-team-hooks.ts:72`).
- `dsh-hooks` has no bridge (`src/bridged-team-hooks.ts:78`).

**How the bridge reads each team hook's output** (the input side of the parser):

- Exit code 2 is a block, and its stderr is the reason (`src/bridged-team-hooks.ts:231-232`).
- Exit 0 with a JSON stdout matching `HookOutputSchema` (`src/bridged-team-hooks.ts:251-259`) goes to `jsonDecisionOf` (`src/bridged-team-hooks.ts:266-278`). `decision: block` or `permissionDecision: deny` is a block, with the reason from `permissionDecisionReason` or `reason`. Otherwise `additionalContext` is context (`src/bridged-team-hooks.ts:269-277`).
- Non-JSON stdout is context only for `SessionStart` and `UserPromptSubmit` (`src/bridged-team-hooks.ts:228`, `:247`). Other events ignore it.

**Merging across hooks.** For `PreToolUse`, the first block wins (`src/bridged-team-hooks.ts:282`). For context events, the texts are joined with a blank line (`src/bridged-team-hooks.ts:285-287`).

**Entry point and first-turn case.** `src/index.ts:1501-1508` reads stdin, calls `runBridgedTeamHooks`, and writes its stderr and stdout. Inside `runBridgedTeamHooks`, a Hermes `UserPromptSubmit` with `is_first_turn` also runs `SessionStart` (`src/bridged-team-hooks.ts:394-395`). The final answer is `render(bridge.reply, ...)` at `src/bridged-team-hooks.ts:406`.

**Not verified.** How each host (Kiro, Hermes, the plugins) reads these shapes is taken from the code comments, not from the host documentation.

**U1: score-side reply parser.** A search of `src/scorers`, `src/workflow`, `src/score-verbs.ts`, `src/score-commands.ts` and `src/score-drain.ts` for "reply", "bridge", "kiro" and "hermes" found no score or label reply code with those formats. The closest is the label schema `ScoreLabelSchema` (`src/scorers/label.ts:119`), which validates stored label files and has no bridge formats.

---

## 2. The rescore step that starts teamai-score

**Rule.** The `rescore` step of the `teamai-finished-sessions` workflow starts the `teamai-score` workflow once for each item of the `lapsed` list (`workflows/teamai-finished-sessions/WORKFLOW.yaml:37-43`).

- Condition: runs only when the list is non-empty (`WORKFLOW.yaml:39`).
- Needs the `lapsed` step (`WORKFLOW.yaml:38`).
- Loop: `for_each: steps.lapsed.outputs.list` (`WORKFLOW.yaml:40`).
- Inputs passed to `teamai-score` (`WORKFLOW.yaml:41-42`):
  - `subject: "{{ item.subject }}"`
  - `scorers: "{{ item.scorers }}"`
  - `label: ''` (no hand label)
  - `batch: false`
  - `demand: auto` (sampling applies)
- `continue_on_failure: true` (`WORKFLOW.yaml:43`), so one failed subject does not stop the others.

**The command it runs.** The step has no shell command of its own. It runs the `teamai-score` workflow, whose inputs are declared at `workflows/teamai-score.yaml:8-17`:

- `subject` is `run:<runId>:<step path>:<pass>`, `session:<source>:<sessionId>` or `team-session:<author>:<archive name>` (`workflows/teamai-score.yaml:9-10`).
- `scorers`: an empty list means the scorers the pass pinned, or for a session every scorer with `sessions: true` (`workflows/teamai-score.yaml:11-12`).
- `label` is `''` for none (`workflows/teamai-score.yaml:13-14`).
- `batch` is a boolean (`workflows/teamai-score.yaml:15`).
- `demand: auto | named` (`workflows/teamai-score.yaml:16-17`).
- Its root timeout is 336h (`workflows/teamai-score.yaml:6-7`). Its first step is `teamai score plan` (`workflows/teamai-score.yaml:27-29`).

**Where the list comes from.** The `lapsed` step runs `teamai score subjects --lapsed` (`workflows/teamai-finished-sessions/WORKFLOW.yaml:28-33`). It is skipped when `sessions` or `share` was cancelled (`WORKFLOW.yaml:31`). Its output is `{subject, scorers}` (`WORKFLOW.yaml:36`).

- The verb: `src/score-verbs.ts:241-246` checks that `--run` and `--step` are absent, requires an initialized team, and returns `ScoreSubjects.lapsed`.
- The selection: `src/scorers/score-subjects.ts:53-56` takes a pass that is ended or whose scoring the scoring module started. `src/scorers/score-subjects.ts:165-201` (`lapsed`) adds subjects from:
  - unmarked passes (`src/scorers/score-subjects.ts:184-198`), with a CI wait check (`src/scorers/score-subjects.ts:185-192`);
  - session marks whose scorer the team removed are skipped (`src/scorers/score-subjects.ts:194-195`);
  - the result is sorted by subject (`src/scorers/score-subjects.ts:200`).

**Not verified.** The `teamai-score` steps after `plan` (`workflows/teamai-score.yaml:33-60`) were read only as far as the evidence and check steps. I did not trace how `label: ''` and `demand: auto` change the judge stages beyond their declared meaning.

---

## 3. Failed pull and earlier deliveries

**Short answer.** A failed pull keeps the files that an earlier pull delivered. Three things can still remove files during a failed pull: tombstone cleanup for resources the team removed (`src/pull.ts:2910`, `:820-829`), the stale-copy sweep when no skill was held, and the write path, which was not verified (U2).

**Case A: the team repo fetch fails.** `refreshTeamRepo` throws, and `pullForScope` catches it and returns before any delivery step (`src/pull.ts:1915-1947`).

- It marks `teamRepoFailed` and `delivery = 'failed'` (`src/pull.ts:1931`).
- It sets `process.exitCode` only for a person-started pull, a pinned ref, or a detached recovery (`src/pull.ts:1934-1936`). A git hook failure is recorded for the hook (`src/pull.ts:1938-1944`).
- No delivery recorder call is made on this path, so the stored delivered list is not changed.
- Result: nothing is removed.

**Case B: a delivery step fails inside the pull.** The pull continues type by type. Each failure is recorded and the stored revision does not move forward.

- Docs: on error, `recorder.failed('docs')`, `docsSyncFailed` and `delivery = 'failed'` (`src/pull.ts:2731-2735`). The stored revision is set to `null`, so the next pull is a full one (`src/pull.ts:2739-2743`).
- Skills or agents conflict: the type is skipped and recorded as failed (`src/pull.ts:2756-2765` for skills; `src/pull.ts:2789-2798` for agents). Their installed copies are kept, as the log message says.
- Rules: a rule write failure is reported by the handler; `ledger.failed` then sets `membersFilesKept` and `resourceSyncFailed` (`src/pull.ts:2609-2617`).
- Items of skills or agents: a copy that fails sets `membersFilesKept` and `resourceSyncFailed` (`src/pull.ts:2871-2877`).
- Revision: the stored revision is kept when `membersFilesKept`, a held agent or a failed submodule is set (`src/pull.ts:3212`). `complete` is false in those cases (`src/pull.ts:3216`), so the next pull retries.

**The delivery record.** `createDeliveryRecorder` (`src/git-exclude-delivered.ts:78-110`) decides what the stored list becomes per writer.

- A failed writer on a full sync keeps its previous entries that still exist on disk (`src/git-exclude-delivered.ts:101`, `existing(before)`).
- On a fast path, a writer that is not judged keeps its previous list unchanged (`src/git-exclude-delivered.ts:101`, `!full ? before`).
- The contract is written in the interface comment (`src/git-exclude-delivered.ts:52-57`, `:62-65`).

**Removal during a failed pull.**

- Tombstone cleanup runs after the per-type work, with no check of the failure flags (`src/pull.ts:2906-2910`). For each rule copy the team removed, it removes the copy only when `judgeRemoval` says `remove`; an edited copy is kept with a warning (`src/pull.ts:820-829`). So a team removal still deletes files in a failed pull.
- The sweep of inactive namespace skills is skipped when skills were held (`src/pull.ts:2912-2913`).

**A member's copy is never written.** `isMembersCopy` returns true for a link at the delivered path, and for an entry of the other type (a file where a directory goes). Teamai neither writes nor deletes these (`src/resources/delivered-copies.ts:570-576`). `judgeCopy` decides the verdict read-only (`src/resources/delivered-copies.ts:598-614`).

**U2: write path on failure is open.** The functions that write a copy (the handlers' `pullItem` and the copy routines) were not read, so whether a failed overwrite deletes the previous copy before it writes is not stated. What I searched: `src/resources/delivered-copies.ts` for `remove`, `unlink`, `rename` and `catch`. Only `removeDelivered` (`src/resources/delivered-copies.ts:827-829`) deletes, and I did not check its callers in the write path.

---

## 4. Default entry path for a plain git repo in init or source add

**Rule.** Init and source add choose a provider from the repo URL. A URL whose host is not a known platform, and that is not a configured self-hosted GitLab, resolves to the `git` provider. That provider clones with plain `git clone`.

**Provider choice.**

- `init` without `--provider` calls `detectProviderForInit` (`src/init.ts:833-834`). That calls `detectProvider` (`src/providers/registry.ts:125-126`).
- `detectProvider` resolves an HTTPS URL's host (`src/providers/registry.ts:84-90`). The fallback is `resolveHostProvider`, which returns `git` when the host is unknown (`src/providers/registry.ts:147-148`).
- The `git` entry is `{ name: 'git', hosts: [], defaultEligible: false, create: () => new GenericGitProvider() }` (`src/providers/registry.ts:39`).
- With `--provider git`, `newTeamConfigProvider` may record a detected host instead, or stop when a self-hosted GitLab is unconfigured (`src/init.ts:858-870`).

**Dispatch before the git branch.** `init` first returns `initHttp` for `--http` (`src/init.ts:2109-2111`). It goes to `initSelfMode` for `--self` or `.` (`src/init.ts:2118-2120`). Only then does the plain team-repo flow run.

**The handler.** In the team-repo flow, the clone target is `repoInfo.httpsUrl` when `provider.name === 'git'` (`src/init.ts:2461-2463`). The clone is `provider.cloneRepo(cloneTarget, localPath)` (`src/init.ts:2466`).

- The named handler is `GenericGitProvider.cloneRepo` (`src/providers/git/index.ts:97-100`). It parses the input with `parseGenericGitRepoInput` and runs `git clone -- <url> <path>` through `spawnSync`, with a 180 s timeout (`src/providers/git/index.ts:100-105`).

**source add.** `ensureSourceRepo` uses the same pattern: `detectProvider(source.repo)`, then `getProvider`, then the `git` cloneTarget rule and `provider.cloneRepo` (`src/source.ts:427-435`).

**Not verified.**

- **U3: "plain-repo branch".** No branch named "plain repo" exists. A search of `src` for `plain`, `isPlain` and `plainRepo` found only unrelated hits. The hits were unrelated (JSON, text output and comments). The plain-git behaviour is the `git` provider branch above.
- `parseGenericGitRepoInput` was not read, so the exact URL rewriting is not verified.

---

## Unverified markers

- U1: score-side bridge or label reply parser not found (section 1).
- U2: write path of a failed copy not read (section 3).
- U3: no literal "plain-repo" branch (section 4).
