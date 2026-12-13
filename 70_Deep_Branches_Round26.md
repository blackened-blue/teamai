# Deep Branches, Round 26
<!-- search-anchor: Deep Branches, Round 26, src/push.ts, src/default-scorers.ts, src/workflow/parse.ts, src/recall.ts, src/workflow/template.ts, teamai.yaml, src/types.ts, src/utils/learnings-roots.ts, src/scorers/cache.ts, src/workflow/expression.ts, pendingTeamConfig, on_limit, modeChangedPaths, configBytesChanged, isTeamaiOwnedDirtyPath, hasGitModeChange, workingContent, resetToCleanMaster, pushCore, templatesOf, parseTemplate, readOf -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: push dirty-path conditions, teamai-adoption template refusal, user-scope recall path, on_limit error text |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Source: `/Users/blackened-blue/Desktop/codespaces/teamai-cli` at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. All paths below are relative to that repo root. Every citation was read in this round (Read tool or a read-only `sed`/`grep` print of the same lines). Nothing was executed: these are code-reading traces, not runtime observations.

Tags: each claim that was not traced to the end says what was searched next to it.

---

## 1. Push dirty-path conditions

**Where the decision is made.** Dirty paths from `git status` are first collected by `collectDirtyPaths` (`src/push.ts:567-587`), which unions conflicted, modified, not_added, created, deleted and staged entries plus both sides of each rename (`src/push.ts:570-584`). `collectUnsafeDirtyPaths` (`src/push.ts:652-659`) keeps only the paths for which `isTeamaiOwnedDirtyPath` returns false. Those kept paths are the ones that stop a push before `reset --hard`.

**Rule (`isTeamaiOwnedDirtyPath`, `src/push.ts:629-650`).** A dirty path is treated as teamai-owned, so the push may proceed, under these conditions, checked in this order:

| Condition | Result | Citation |
|---|---|---|
| Path normalised to forward slashes is `.teamai/.sync-lock` | Owned: returns true. The lock is disposable state. | `src/push.ts:643` |
| Path is in `pendingEnvPaths` (the env files the caller captured with an unchanged mode) | Owned: returns true. The function does not check mode itself; the caller filters. | `src/push.ts:645` |
| Path is `teamai.yaml` AND `pendingTeamConfig !== null` AND `teamai.yaml` is not in `modeChangedPaths` | Owned: returns true. | `src/push.ts:647-649` |
| Anything else | Unsafe: the path is returned and the push stops. | `src/push.ts:659` |

The comment at `src/push.ts:637-642` states the intent: deletion, mode-only, and content-plus-mode changes of `teamai.yaml` must stop the push, or the change is lost.

**How the inputs are built (non-self mode, `src/push.ts:1764-1849`).**

- `teamai.yaml` bytes are read from the clone at `src/push.ts:1785`. `configBytesChanged` is true when the working copy differs from `HEAD` (`src/push.ts:1800`).
- `pendingTeamConfig` is set to the working content only when the bytes differ after CRLF-to-LF normalisation (`src/push.ts:1802-1804`).
- `modeChangedPaths` receives `teamai.yaml` only when `configBytesChanged` and `hasGitModeChange` are both true (`src/push.ts:1806-1810`).
- `indexedPaths` holds staged, conflicted, deleted and renamed entries (`src/push.ts:1817-1823`). Those are never captured.
- Each scanned item whose source is the clone file at its relative path, not indexed, and not a mode change is captured into `pendingEnvFiles` (`src/push.ts:1828-1841`). The mode test is `!await hasGitModeChange(git, item.relativePath)` at `src/push.ts:1839`.
- The call passes `configBytesChanged && !indexedPaths.has('teamai.yaml') ? workingContent : pendingTeamConfig` as the config argument (`src/push.ts:1844-1849`).
- If unsafe paths remain, the push fails with "Cannot push: the team repo has uncommitted changes" (`src/push.ts:1851-1854`).

**`hasGitModeChange` (`src/push.ts:589-610`).**

- Returns false when `git.raw` is undefined (`src/push.ts:596`).
- Runs `git diff --summary` on the worktree and the index, then matches `mode change \d+ => \d+` (`src/push.ts:598-604`).
- On any thrown error, returns true, so the path is treated as a mode change and stops the push (`src/push.ts:605-608`).

**Result for `teamai.yaml`.**

- Bytes unchanged, no pending config: `teamai.yaml` is not owned, but it is not dirty either.
- Content changed (after CRLF normalisation), not staged, no mode change: the argument is `workingContent` (`src/push.ts:1846`), so the path is owned, and the copy is restored after the reset at `src/push.ts:1890`.
- Content changed and staged: the argument is `pendingTeamConfig`, which `src/push.ts:1803` set to the working content, so it is still owned and restored. The staged index entry itself is dropped by the reset, as the comment at `src/push.ts:1812-1816` warns.
- Only CRLF differs: `pendingTeamConfig` stays null (`src/push.ts:1802`). Staged, the argument is null, so the path is unsafe and the push stops (`src/push.ts:1844-1846`). Unstaged, see the observation below.
- Mode change with content change: `modeChangedPaths` holds it (`src/push.ts:1808-1809`), so unsafe (`src/push.ts:649`). Mode-only change: `configBytesChanged` is false, so no mode entry is added, but `pendingTeamConfig` stays null and the path is unsafe via `src/push.ts:648`.

**Result for env files.** Captured only when not indexed, sourced from the clone file, readable, and mode-unchanged (`src/push.ts:1829-1841`). Restored by `restorePendingEnvFiles` in the `finally` block (`src/push.ts:1736-1745`, `src/push.ts:1889`) with their mode bits. Any other dirty env path is unsafe.

**Observed but not executed.** The CRLF case: when the bytes differ only by CRLF, `pendingTeamConfig` stays null (`src/push.ts:1802`), but the argument at `src/push.ts:1846` is `workingContent`, which is non-null. So `teamai.yaml` is classed as owned at `src/push.ts:647-649`. The restore at `src/push.ts:1890` only writes when `pendingTeamConfig !== null`, so the CRLF-only edit would be discarded by `resetToCleanMaster`. The code reading is clear; the runtime result is not run. This is worth a test before anyone relies on it. Not run. `pushCore` (`src/push.ts:1708-1890`) was read in full. `resetToCleanMaster` itself was not read, so this is an open question.

**Initial value.** `pushCore` receives `initialPendingTeamConfig` (`src/push.ts:1708`), set to `pendingTeamConfig` at `src/push.ts:1723`. The non-self call passes `null` at `src/push.ts:1444`. Self mode passes a carried config at `src/push.ts:1409`, which this item does not trace.

**Not verified.** `createGit` returns a simple-git instance (`src/utils/git.ts:227-243`), which always has `raw`. So the check at `src/push.ts:596` is reached only with a test double, and the fail-open branch is unreachable for real git.

---

## 2. Default scorer template refusal (teamai-adoption and the others)

**Scope.** The refusal at `src/default-scorers.ts:118-120` is shared by all three defaults, not specific to `teamai-adoption`. The names come from `NAMES` at `src/default-scorers.ts:40`. The adoption default's variables are `doc.id`, `doc.path`, `doc.file` (`src/default-scorers.ts:25`).

**Trigger.** A team file named like a default (`scorers/<name>.md`) whose frontmatter or body fails `templatesOf` (`src/default-scorers.ts:82-90`). `templatesOf` runs `parseTemplate` on the frontmatter and the body separately, with `item=false` and the variable roots of all defaults (`src/default-scorers.ts:84-85`, roots built at `src/default-scorers.ts:47`).

**Parse failure.** `parseTemplate` pushes an error for each `{{ ... }}` read that fails `readOf` (`src/workflow/template.ts:148-153`). Two entry points feed it:

- A template that starts with one of the offered roots or with `inputs.`, `steps.`, `with.` or `run.` (`src/workflow/template.ts:172-175`, pattern at `src/workflow/template.ts:71` and `src/workflow/template.ts:133`).
- An expression-looking brace group that the literal scanner recognises (`src/workflow/template.ts:158-163`).

`readOf` fails for a variable-root read whose field parse fails, via `parseFields` (`src/workflow/template.ts:109-114`, `src/workflow/expression.ts:276-283`). It also fails for a malformed `with.` path (`src/workflow/template.ts:116-117`, message constant at `src/workflow/template.ts:95`).

**Refusal.** `problems` returns, for every error:

- code `default_scorer_template` (type at `src/default-scorers.ts:35`),
- message `has a template that does not parse: <source>: <parse message>` (`src/default-scorers.ts:119`; the `source: message` pair is built at `src/default-scorers.ts:89`).

The refusal object carries the team file path as `file` (`src/default-scorers.ts:116`).

**Consumers.** `src/scorers/cache.ts:344-347` pushes the refusals into `result.invalid` and skips caching the override. `src/scorers/cache.ts:102` re-checks a cached override with the same function, so a stale file an older teamai accepted is ignored and the shipped default runs (`src/scorers/cache.ts:102-104`).

**Contrast.** An unknown variable such as `{{ doc.x }}` parses fine (`src/workflow/template.ts:109-114`) and is refused later with code `default_scorer_variable` at `src/default-scorers.ts:125-135`, not at line 119.

**Adoption-specific runtime path.** `src/scorers/adoption.ts:96` loads the rubric through `defaultScorerRubric(config, 'teamai-adoption')`. `src/scorers/adoption.ts:87` calls `fillIn`, which throws if the rubric does not fill in (`src/default-scorers.ts:146-153`). The comment at `src/default-scorers.ts:144` says a failure there is a teamai bug, because pull already checked the rubric.

**Not verified.**

- The `fieldsOf` failures are `an index is not closed with ]` and `"<token>" is not an index; write a whole number from 0, such as [0]` (`src/workflow/expression.ts:252-270`).
- No test fixture under `src` holds the message `has a template that does not parse`. The only source of it is `src/default-scorers.ts`.
- How pull prints the diagnostic is not traced here. That part is an open question.

---

## 3. User-scope recall index and search path

**Path builders (user scope).**

- Machine home: `getTeamaiHomeDir()` returns `<user home>/.teamai` (`src/types.ts:1974-1977`). The user home comes from `@teamai/shared/home`, imported as in `src/instruction-targets.ts:6`.
- User search index: `getUserSearchIndexPath()` returns `<teamai home>/search-index.json` (`src/types.ts:2903-2905`).
- User learnings mirror: `getUserLearningsDir()` returns `<teamai home>/learnings` (`src/types.ts:2897-2901`).
- Project search index, for contrast: `getProjectSearchIndexPath` (`src/types.ts:3894-3906`). It goes through `getDataHome` (`src/types.ts:3876-3884`), and in self mode or with a step role it nests under `workspaces/<id>/`.

Note that `getUserSearchIndexPath` does not go through `getDataHome`. It always uses the machine home, even when a project scope config has a `dataHome`.

**Selection in `loadOrBuildScopeIndex` (`src/recall.ts:936-949`).**

```
indexPath = (scope === 'project' && projectRoot)
  ? getProjectSearchIndexPath(localConfig)
  : getUserSearchIndexPath()
```

Read at `src/recall.ts:947-949`. The index is loaded at `src/recall.ts:968`. It is rebuilt when missing, legacy, or when `index.children` differs from the config's fingerprint (`src/recall.ts:974`).

**Which user scope the recall command loads (`src/recall.ts:1147-1255`).**

- Project mode: `projectConfig` is detected at `src/recall.ts:1156`. Project scope is searched first (`src/recall.ts:1213-1224`). The user index is also searched only when `projectConfig.inheritUserScope === true` (`src/recall.ts:1226-1241`), loaded through `loadLocalConfigForScope('user', ...)` at `src/recall.ts:1228`.
- User mode: no project config. `requireInit` gives the user config, which goes to `loadOrBuildScopeIndex(userConfig, 'user', ...)` (`src/recall.ts:1242-1255`).
- The comment at `src/recall.ts:1196-1197` states that scope isolation is the default and that projects may opt into the user index after the project index.

**Learnings roots at user scope (`src/utils/learnings-roots.ts:76-85`).** The machine-local mirror is added to `read` only when `localConfig.scope === 'user'` (`src/utils/learnings-roots.ts:83-85`, mirror at `src/utils/learnings-roots.ts:84`). The comment at `src/utils/learnings-roots.ts:80-82` says that in project scope it would surface another project's learnings. `loadOrBuildScopeIndex` reads these roots, plus the pending queue, at `src/recall.ts:957-958`.

**Result.** At user scope the index file is `~/.teamai/search-index.json`, and the learnings it indexes come from the mirror `~/.teamai/learnings` among other roots. In project mode the user index is a second scope only with `inheritUserScope`.

**Not verified.**

- `getUserLearningsDir` (`src/types.ts:2898`) is used by `src/viz.ts:239-298` and imported by `src/pull.ts:55`. Which pull path writes the mirror is not settled in this note.
- `buildIndex` (`src/utils/search-index.ts:1047`) is the builder. The file has no schema-version constant (grep finds none). The index content is not described here.
- `getUserHome` is in `packages/shared/src/home.ts:42-44` (see the note above on its environment order).

---

## 4. `on_limit` invalid value error

**Message.** For a step whose `on_limit` value is not `end_turn` or `fail`, the diagnostic text is:

`<stepLabel> on_limit must be end_turn or fail`

Citations: the message literal is `src/workflow/parse.ts:1983`, and `problem()` prefixes the step label and pushes the diagnostic at `src/workflow/parse.ts:1975-1979`.

**`stepLabel`.** `step "<id>"` when the step has an id, otherwise the field path (`src/workflow/parse.ts:510`). So the full text is either `step "build" on_limit must be end_turn or fail`, or `<field> on_limit must be end_turn or fail` for an anonymous step.

**Condition.**

1. The step has an `on_limit` pair (`src/workflow/parse.ts:745`).
2. The value is taken as `onLimitPair.value ?? onLimitPair.key` (`src/workflow/parse.ts:747`). When the value is absent, the key node is validated instead, and its scalar text is `on_limit`, which is not a valid value. This path is traced by reading only.
3. `scalarString(node)` (`src/workflow/parse.ts:1973`) is matched against the constant `ON_LIMIT = ['end_turn', 'fail']` (`src/workflow/requirements.ts:39`, used at `src/workflow/parse.ts:1981`). No match gives the error.

The value check runs before the context check, so an invalid value always reports this message, not the context messages.

**Other `on_limit` messages from the same function (for disambiguation).** These fire only when the value is valid:

- `src/workflow/parse.ts:1990`: `on_limit is only allowed on a prompt, prompt_file or workflow step` (no action).
- `src/workflow/parse.ts:1992`: `on_limit is not allowed on a for_each step`.
- `src/workflow/parse.ts:1994`: `on_limit needs a timeout, max_turns or budget to end the turn at` (prompt).
- `src/workflow/parse.ts:1996`: `on_limit on a workflow step needs a timeout or budget, which its prompts spend` (workflow).

**Position.** The diagnostic is attached to the node at `src/workflow/parse.ts:1976` with the path `${field}.on_limit` (`src/workflow/parse.ts:748`).

**Not verified.**

- `locate` (`src/workflow/parse-context.ts:12-24`) returns `{ file, line, column, field, message }`. `line` and `column` come from the node's range, or 1 and 1 when there is none.
- `scalarString` (`src/workflow/parse-context.ts:40-42`) is `scalarOf` with a string schema, and `scalarOf` returns undefined for any non-scalar node (`:33-35`). So a mapping or sequence gives undefined, and the same message is pushed.
