# 76. Deep Branches, Round 32
<!-- search-anchor: Deep Branches, Round 32, src/pull.ts, src/workflow-commands.ts, src/doctor.ts, src/types.ts, src/doctor-git-exclude.ts, src/config.ts, src/workflow/runtimes/sandbox-profiles.ts, src/workflow/run-location.ts, src/workflow/runtimes/layers.ts, src/doctor-agent-models.ts, projectRoot, getUserHome, reportedByPull, workflowControl, getUserManagedHooksPath, workflowRespond, workflowRetry, workflowCancel, autoDetectInit, refusalOf, resolveHookScope, selfWithRoot -->
## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: doctor source split, post-pull filter, workflow control and config hop, duplicate sandbox profile refusal, hooks base directory |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

Scope: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (verified with `git rev-parse HEAD`). Read-only: Read and grep only; no build, test run, doctor, pull, workflow or hooks command, and no write to `~/.teamai` or the team repo. Every `file:line` below was read with the Read tool in this round unless a line says otherwise. Line numbers refer to that commit.

---

## 1. Doctor local and provider source split

**Rule.** Every check carries a required `source` of `'local'` or `'provider'` (`src/doctor.ts:91`, field at `src/doctor.ts:100`). A `provider` check shells out to a provider CLI or the network; a `local` check only reads this machine (`src/doctor.ts:84-90`).

**Selection condition.** Provider checks are added only when the provider name matches. The name is `localConfig.provider ?? teamConfig?.provider` (`src/doctor.ts:860`), with `buildChecks(ctx, stage)` defined at `src/doctor.ts:857`. Each branch is an `if`/`else if` on that name:

| Provider name | Provider checks added | Lines |
|---|---|---|
| `tgit` | `gf CLI is installed`, `gf CLI is authenticated` | `src/doctor.ts:864`, `:870`, `:876` |
| `github` | `gh CLI is installed`, `gh CLI is authenticated` | `src/doctor.ts:881`, `:887`, `:893` |
| `gitlab` | `GitLab token is configured` | `src/doctor.ts:898`, `:903` |
| `gitcode` | `GitCode token is configured` | `src/doctor.ts:908`, `:913` |

That is six provider checks, all in `src/doctor.ts`. A grep for `source: 'provider'` across `src/` (excluding tests) found no other occurrence.

**Local checks.** Every other check is `source: 'local'`, for example `Team repo exists locally` (`src/doctor.ts:923`) and `Team config (teamai.yaml) is valid` (`src/doctor.ts:928-931`), whose check calls `loadTeamConfig(localConfig.repo.localPath, localConfig)`, so a missing or unparsable file fails the check. The delivery modules tag theirs local too, for example `src/doctor-git-exclude.ts:180`, `:212`, `:220`, `:231`, `:250`.

**Stage is a separate axis.** `CheckStage` is `'pull' | 'doctor'` (`src/doctor.ts:838`). The stage gates some checks, not the source:

- Rules, agents, instruction and sandbox-profile delivery checks are built only for `doctor` (`src/doctor.ts:996-999`).
- Git hook status is read only for `doctor` (`src/doctor.ts:1049`).
- The agent-model check takes its `pull` branch when `stage === 'pull'` (`src/doctor-agent-models.ts:120`).

The stage gate does not touch provider checks. They are pushed on the provider name alone, whatever the stage.

**Result.** `teamai doctor` runs the whole list with no source filter: `runChecks([...await buildChecks(ctx), ...codexTrust.checks], ...)` (`src/doctor.ts:1250`). `runChecks` calls each `check()` in order and records the outcome (`src/doctor.ts:1120-1134`). The post-pull pass filters to `local` only (`src/pull.ts:4723`, see item 2), so provider checks run only under `teamai doctor`.

**Not verified.** The bodies of the provider probes (`isGfInstalled`, `ghIsAuthenticated`, `gitlabIsAuthenticated`, `gitcodeIsAuthenticated`) were not read. Only the names and the selection were traced.

---

## 2. Post-pull filter

**Rule.** After an explicit pull, the pull re-runs a subset of the doctor registry. It keeps only `local` checks, and drops any check whose `reportedByPull` topic this run already reported (`src/pull.ts:4721-4724`). Provider checks are left out because the pull just used the provider (`src/pull.ts:4678-4680`).

**Code path.**

1. The call site is the post-conditions step of `pull()` (`src/pull.ts:4371-4378`). `pull()` starts at `src/pull.ts:3777`, and the `reported` set is declared inside it (`src/pull.ts:3816`).
2. `reportPostPullChecks` returns early when `options.silent || options.dryRun` (`src/pull.ts:4699`).
3. It returns early when another process held a scope lock, `contended` (`src/pull.ts:4701-4707`).
4. It resolves a doctor context (`src/pull.ts:4709-4713`).
5. Inside `withTimeout` with a 5000 ms budget (`src/pull.ts:4670`, `:4720-4730`), it calls `buildChecks(ctx, 'pull')`, then filters:
   - `.filter((c) => c.source === 'local')` (`src/pull.ts:4723`)
   - `.filter((c) => !c.reportedByPull || !reported.has(c.reportedByPull))` (`src/pull.ts:4724`)
6. It runs the survivors with `runChecks` (`src/pull.ts:4726`).

**Stage effect.** Under `'pull'` the doctor-only checks are not built (see item 1, `src/doctor.ts:996-999`). The agent-model check is built in its pull form (`src/doctor-agent-models.ts:120`).

**Topics `reported` can hold.** Each `reportedByPull` topic is both set in `pull.ts` and read by a doctor check:

| Topic | Check (`reportedByPull`) | Set in pull |
|---|---|---|
| `pending-learnings` | `src/doctor.ts:945` | `src/pull.ts:2008` |
| `workspace-children` | `src/doctor.ts:1032` | `src/pull.ts:3989`, only when `!options.silent` (`src/pull.ts:3986`) |
| `git-hook-failure` | `src/doctor.ts:1072` | `src/pull.ts:3766` |
| `model-aliases` | `src/doctor-agent-models.ts:118` | `src/pull.ts:1752`, `:2883` |
| `git-exclude-sync` | `src/doctor-git-exclude.ts:180`, `:212` | `src/pull.ts:4328`, `:4335` |
| `git-exclude-foreign` | `src/doctor-git-exclude.ts:220` | `src/pull.ts:4330` |
| `git-exclude-failure` | `src/doctor-git-exclude.ts:231` | `src/pull.ts:4325` |
| `local-agent-git-exclude-failure` | `src/doctor-git-exclude.ts:250` | `src/pull.ts:4317` |

The `reportedByPull` doc comment says a topic the pull stayed silent about is not suppressed, since the scope may have aborted before reaching it (`src/doctor.ts:101-110`, and `src/pull.ts:4683-4684`).

**Result.** Failures and warnings are split. `informational` failures are kept out of the blocking count (`src/pull.ts:4742-4744`). Blocking failures print as `Pull finished, but N check(s) failed:` (`src/pull.ts:4746-4748`). Informational failures and warnings print as dim lines (`src/pull.ts:4757-4762`). A pass with no failures and no warnings prints nothing (`src/pull.ts:4736`). Any exception is caught, so the diagnostic never undoes a successful sync (`src/pull.ts:4765-4766`).

**Not verified.** The exact set of `reported.add` calls inside helpers that take `reported` as a parameter was not traced to their callers beyond the lines listed. The `teamai doctor` run itself was not executed.

---

## 3. Workflow control and config-loading hop

**Rule.** A workflow command that changes a run (respond, retry, cancel) reaches `workflowControl`, which resolves the run's owning config and env before it runs the operation.

**Hops, in order.**

1. **CLI command.** `workflow respond` calls `workflowRespond` (`src/index.ts:937-939`). `workflow retry` calls `workflowRetry` (`src/index.ts:945-947`). `workflow cancel` calls `workflowCancel` (`src/index.ts:983-985`). Each imports `./workflow-commands.js` lazily.
2. **Command wrapper.** `workflowRespond` (`src/workflow-commands.ts:1286`) ends in `workflowControl(runId, ...)` (`src/workflow-commands.ts:1337`). `workflowRetry` (`src/workflow-commands.ts:1343-1344`) and `workflowCancel` (`src/workflow-commands.ts:1360-1361`) do the same.
3. **`workflowControl`** (`src/workflow-commands.ts:1267`):
   - Sends stderr only (`src/workflow-commands.ts:1268`).
   - Refuses a nested call (`src/workflow-commands.ts:1270`).
   - Calls `readyRunConfig(runId)` (`src/workflow-commands.ts:1271`).
   - Refuses when the result has no `config` (`src/workflow-commands.ts:1273-1277`).
   - Runs `operation(loaded.config, loaded.secrets)` and writes the envelope (`src/workflow-commands.ts:1279`).
4. **`readyRunConfig`** (`src/workflow-commands.ts:413-417`) calls `runOwner(runId, options)` (`src/workflow-commands.ts:414`). It then resolves the env with `resolveWorkflowEnv(owner.config)` (`src/workflow-commands.ts:416`), defined at `src/env-resolution.ts:475-483`.
5. **`runOwner`** (`src/workflow-commands.ts:391-410`):
   - `allowRefusal()` (`src/workflow-commands.ts:392`). This reads `machineWorkflowAllowProblem()` (`src/workflow-commands.ts:352-355`, `src/config.ts:532-543`) and refuses while the machine's `workflows.allow` cannot be read.
   - `loadConfig(true)` (`src/workflow-commands.ts:395`). This calls `autoDetectInit` with `dryRun: true, selfHeal: false, suppressMigrationNotice: true` (`src/workflow-commands.ts:308-322`, `:311`), defined at `src/config.ts:1535-1557`.
   - `findRunConfig(runId, current)` (`src/workflow-commands.ts:396`), defined at `src/workflow/run-location.ts:63-77`. It loads the user config (`src/workflow/run-location.ts:66`) and each project partition (`src/workflow/run-location.ts:70-77`).
   - Not found: returns the found error, or the current config when `allowRemote` and the error is `run_not_found` (`src/workflow-commands.ts:398-401`).
   - Same data home and business root as the current config: reuses the current team config (`src/workflow-commands.ts:404`).
   - Otherwise loads that team's config with `loadTeamConfig` (`src/workflow-commands.ts:405`, defined at `src/config.ts:309`). A missing team config returns `not_initialized` (`src/workflow-commands.ts:407`).

**Result.** `workflowControl` receives a `LocalConfig` for the run's owning team, and the env and secrets resolved for it. Each refusal along the way is returned as a `WorkflowEnvelope` with an error code, not thrown.

**Not verified.** `autoDetectInit` calls `detectProjectConfig` (`src/config.ts:1538`) and `requireInit` (`src/config.ts:1556`). Their bodies are outside this note. `findRunConfig` calls `loadLocalConfigForScope` (`src/workflow/run-location.ts:66`), not read. Searched: `grep -rn "export .*function \(detectProjectConfig\|requireInit\|loadLocalConfigForScope\)" src`. The definitions were located at `src/config.ts:1181`, `:875`, `:950`, and not read.

---

## 4. Duplicate personal sandbox profile

**Rule.** A personal sandbox profile is defined in `~/.teamai/sandboxes/`. A profile may be a file `<name>.yaml` or a folder `<name>/` that holds `SANDBOX.yaml` (`src/workflow/runtimes/sandbox-profiles.ts:17-18`, `src/folder-markers.ts:30`). If both exist, the profile is refused as a duplicate.

**Trigger.** In `fromPersonal`, the file and the folder are checked. The folder counts only when its marker file exists (`src/workflow/runtimes/layers.ts:114-123`). Both present gives `{ kind: 'refused', layer: 'personal', refusal: { kind: 'duplicate', first: file, second: location } }` (`src/workflow/runtimes/layers.ts:125`). The `first` value is `~/.teamai/sandboxes/<name>.yaml` (`layers.ts:116`), and `second` is the folder with a trailing separator (`layers.ts:117-118`).

A folder without its marker does not trigger this. If the file exists alone, it is found (`src/workflow/runtimes/layers.ts:127`).

**Propagation.** `findInLayers` returns a refused step at once, so no later layer answers (`src/workflow/runtimes/layers.ts:209`). `locateSandboxProfile` maps a `refused` result to `refusalOf` (`src/workflow/runtimes/sandbox-profiles.ts:168-169`).

**Refusal.** `refusalOf` sets the code and message (`src/workflow/runtimes/sandbox-profiles.ts:122-126`):

- Error code: `sandbox_profile_invalid` (`src/workflow/runtimes/sandbox-profiles.ts:125`). The code is listed in `src/workflow/failure-codes.ts:100-101`.
- Message for the `duplicate` kind at the personal layer (`src/workflow/runtimes/sandbox-profiles.ts:129-131`):

  `Sandbox profile "<resource>" is defined twice in your own sandboxes (<first> and <second>). Keep one, and start again.`

The team-layer variant of the same kind uses a different sentence (`src/workflow/runtimes/sandbox-profiles.ts:132`). That path is not traced here.

**Not verified.** The team-layer trigger path (which produces the `duplicate` kind for a team's own folder) is outside this note. Searched: `grep -rn "'duplicate'" src` (hits in `src/namespaced-entries.ts`, `src/namespace-resolver.ts`, `src/doctor-git-exclude.ts`, not the sandbox path). No driver was run to produce the message, so the exact text is taken from the source only.

---

## 5. Hooks base directory

**Rule.** `resolveHookScope` returns the base directory, the managed-hooks manifest path, and the scope the tool paths resolve at (`src/types.ts:4091-4095`, `:4097-4099`).

**Condition and result, per scope.**

| Config | Base dir | Manifest | Scope returned | Lines |
|---|---|---|---|---|
| `scope: 'project'`, not self mode with a `projectRoot` | `getUserHome()` (HOME) | `~/.teamai/managed-hooks.json` | `'user'` | `src/types.ts:4100`, `:4102`, `:4108` |
| `scope: 'project'`, self mode, `projectRoot` set | `projectRoot` | data home `workspaces/<id>/managed-hooks.json` | `'project'` | `src/types.ts:4100`, `:4111-4115` |
| `scope: 'user'` | `getUserHome()` (HOME) | `~/.teamai/managed-hooks.json` | `'user'` | `src/types.ts:4111-4115` |

Details for each part:

- **Project-scope case that uses HOME.** The branch condition is `localConfig.scope === 'project' && !selfWithRoot` (`src/types.ts:4102`). `selfWithRoot` is `isSelfMode(localConfig) && !!localConfig.projectRoot` (`src/types.ts:4100`). `isSelfMode` is `repo.kind === 'self'` (`src/types.ts:3762-3764`). The branch returns `getUserHome()` and `getUserManagedHooksPath()`, with scope `'user'` (`src/types.ts:4108`). The comment gives the reason: tool paths must resolve at user scope too, since a tool's user prefix can differ from its project prefix (`src/types.ts:4103-4107`).
- **Self mode without `projectRoot`.** `selfWithRoot` is false, so this case also falls to HOME (`src/types.ts:4085-4088`).
- **Else branch.** `baseDir` is `resolveBaseDir(localConfig)` (`src/types.ts:4112`). For `project` it returns `projectRoot`, and throws if `projectRoot` is missing (`src/types.ts:2974-2982`). For any other scope it returns `getUserHome()` (`src/types.ts:2985`). `manifestPath` is `getManagedHooksPath(localConfig)` (`src/types.ts:4113`). It returns `getUserManagedHooksPath()` for any non-project scope (`src/types.ts:4038`). For a project scope, it returns the data-home path under `workspaces/<id>/managed-hooks.json` (`src/types.ts:4044-4046`).
- **`getUserManagedHooksPath`** is `path.join(getTeamaiHome('user'), 'managed-hooks.json')` (`src/types.ts:4050-4051`). `getTeamaiHome('user')` returns `path.join(getUserHome(), '.teamai')` (`src/types.ts:3962-3974`).
- **`getUserHome()`** returns `installHome ?? memberHome()` (`packages/shared/src/home.ts:42-43`). `installHome` is set by `useInstallHome` (`packages/shared/src/home.ts:52-53`). `memberHome()` reads `HOME`, then `USERPROFILE`, then `os.homedir()` (`packages/shared/src/home.ts:62-65`).

**Not verified.** The data-home prefix of the self-mode project manifest is `getDataHome` (`src/types.ts:3876-3884`), which returns `dataHome` when set and otherwise the scope's home. Searched: `grep -rn "export .*function getDataHome" src`, which located it only. Callers of `resolveHookScope` were not traced.
