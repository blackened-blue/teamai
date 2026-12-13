# Deep branches, round 15
<!-- search-anchor: Deep branches, round 15, src/pull.ts, src/skill-content.ts, src/local-agent.ts, src/init.ts, src/hook-handlers.ts, src/api-key.ts, config.json, src/types.ts, src/utils/git.ts, src/utils/fs.ts, skillGet, gitPullHandler, post-checkout, post-rewrite, fetchTimeoutMs, pullForScope, refreshTeamRepo, post-merge, transitionTeamRepo, TeamFetchTimeout, initHttp, getUserHome -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: fetch timeout path into pull, files written by init for HTTP token and local-agent config, skill get lookup order |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. Read and grep only. Paths are relative to the repository root. Every `file:line` below was read or matched in a grep whose output showed that line.

Items: 1 the 5-second fetch cap on the git-pull hook, 2 files written by `teamai init --http --token`, 3 lookup order of `teamai skill get`. The stale marker in file 18 (around line 618) is fixed in that file, see the last section.

## 1. The 5-second fetch cap on the git-pull hook

**Rule.** A `post-checkout`, `post-merge` or `post-rewrite` git hook refreshes the team repo inline, and `git pull` waits for it. The refresh is capped at `GIT_PULL_FETCH_CAP_MS = 5_000` ms (`src/hook-handlers.ts:345`). The doc comment says it is "How long `git pull` waits for its hook's team repo fetch" (`src/hook-handlers.ts:344`).

**Constant and its only setter.** `fetchTimeoutMs` is a `GlobalOptions` field (`src/types.ts:1938`). Across `src/` (tests excluded) the only assignment is `src/hook-handlers.ts:384`, inside `gitPullHandler`. Other `5000` literals in `src/` (for example `src/push.ts:464`, `src/pull.ts:4282`, `src/pull.ts:4670`) are unrelated timeouts.

**Call chain into pull.**
1. Git runs the hook. `GIT_HOOK_EVENTS` lists `post-checkout`, `post-merge`, `post-rewrite` (`src/git-hook.ts:35`). The hook runs `teamai hook-dispatch <event> --tool git` (`src/git-hook.ts:3`).
2. `src/hook-dispatch-cli.ts:502` sets `fromGit`, and `:506` clears the repository environment for git hooks.
3. The registry maps the three events to `gitPullHandler` (`src/hook-handlers.ts:1445-1447`, handler defined at `:356`). Their hook timeout is `PULL_TIMEOUT_MS = 120_000` (`src/hook-handlers.ts:109`). That is the hook's own wall-clock limit and is separate from the 5-second cap.
4. `gitPullHandler` returns early for a non-project scope and for some rebase and own-checkout cases (`src/hook-handlers.ts:357-369`, not read in full). It then imports `pull` and calls `pull({ silent: true, inline: true, gitHook: event, fetchTimeoutMs: GIT_PULL_FETCH_CAP_MS })` (`src/hook-handlers.ts:383-385`). Afterwards it calls `spawnDetachedPull(cwd, event)` whenever the mode is not self (`src/hook-handlers.ts:387`).
5. `pull()` is at `src/pull.ts:3777`. It takes the hook event from the environment when none was passed (`src/pull.ts:3809`). It calls `pullForScope` for each scope (`src/pull.ts:4016`, `:4030`, `:4060`).
6. `pullForScope` is at `src/pull.ts:1866` and calls `refreshTeamRepo(localConfig, options)` at `src/pull.ts:1916`. `refreshTeamRepo` accepts `fetchTimeoutMs` in its options `Pick` (`src/pull.ts:174-176`).
7. Inside `refreshTeamRepo`, `cap = AbortSignal.timeout(options.fetchTimeoutMs)` (`src/pull.ts:251`). That signal goes to `transitionTeamRepo(localConfig, options, cap)` (`src/pull.ts:253`).
8. `transitionTeamRepo` is at `src/team-ref.ts:94-97`. With no ref it calls `pullRepo(localPath, signal)` (`src/team-ref.ts:102-103`), which runs `git pull --ff-only` through `createGitWithBlockTimeout` with the abort signal (`src/utils/git.ts:819-825`). With a ref, or when `pullRepo` throws `DetachedTeamRepoError`, it runs `createGitWithBlockTimeout(localPath, signal).fetch([...])` (`src/team-ref.ts:108-109`).
9. The git helpers take the abort signal: `createGit(basePath, abort)` (`src/utils/git.ts:227`) and `createGitWithBlockTimeout(basePath, abort)` (`src/utils/git.ts:308`).
10. The submodule step in the same refresh reuses the cap: `createGit(localConfig.repo.localPath, cap)` (`src/pull.ts:312`).

**Other branches that read `fetchTimeoutMs`.**
- The inline TTL skip is off when a cap is set: `src/pull.ts:230-231` requires `options.fetchTimeoutMs === undefined`. A git hook therefore always fetches, even inside the fetch TTL. The session-start cooldown is off for the same reason (`src/pull.ts:241-243`).
- The scope lock wait for an inline run is `options.fetchTimeoutMs ?? INLINE_LOCK_WAIT_MS` (`src/pull.ts:3880`, default `src/pull.ts:138` = 60 s). A git hook therefore waits at most 5 s for the lock. The cap starts later, at `src/pull.ts:251`, so lock wait and fetch cap are separate budgets.

**Result when the cap fires.**
- If `cap.aborted` is true when `transitionTeamRepo` rejects, `refreshTeamRepo` throws `team repo fetch exceeded 5000 ms, left to the detached pull` (`src/pull.ts:254-255`). Its `name` is `TeamFetchTimeout` (`src/pull.ts:257`, constant at `src/pull.ts:144`).
- `pullForScope` catches it (`src/pull.ts:1931-1946`). A hook is not a person's pull, so the process exit code is not set (`src/pull.ts:1934`, `:1936`). For a project-scope git hook, it records `{ kind: 'fetch-timeout', capMs }` through `recordGitHookFailure` (`src/pull.ts:1938-1942`) and returns (`src/pull.ts:1946`).
- After the hook's pull returns, non-self mode always spawns a detached pull (`src/hook-handlers.ts:387`). The code does not condition this on a timeout. The comment at `src/hook-handlers.ts:352` says the detached pull takes over "past the cap", which is only partly true.

**Submodule branch (a different outcome).** The submodule update is inside the same `try` as the cap (`src/pull.ts:312` onward). A cap abort there is not wrapped as `TeamFetchTimeout`. It reaches the catch at `src/pull.ts:344`, which sets `submodulesFailed = true` (`src/pull.ts:345`) and logs a warning. The fetch stamp is written only when `submodulesFailed` is false (`src/pull.ts:351`), so the next pull retries.

**Not verified.**
- When the cap fires, simple-git calls the child's `kill`. The override ends git with its whole process tree: the tree is listed, then git and the listed processes still running get SIGTERM, not SIGKILL (`src/utils/git.ts:362-372`, `endProcessTree` at `:430-443`). On Windows `taskkill /T /F` ends the tree. The git HTTP helper ends a second later through curl's low-speed limit (`:313-318`).
- `gitPullHandler` (`src/hook-handlers.ts:356`) returns early for a `post-rewrite` that is not a rebase (`:366`) and for a `post-checkout` that is not a rebase fast-forward (`:369-372`). It also returns when the cwd is inside teamai's own checkouts, or, outside self mode, inside the team repo (`:378-380`).

## 2. Files written by `teamai init --http --token`

**Rule.** `teamai init --http <url> --token <key>` runs `initHttp` (`src/init.ts:936`, ends `:1188`). It saves the key, writes a team-repo stub and a local config, then configures the HTTP local agent (`src/init.ts:1169` calls `initLocalAgentHttp`). Path roots: the user home is `getUserHome()` (`packages/shared/src/home.ts:42-44`). The `~/.teamai` directory is `getUserHome()/.teamai` in both helpers (`src/api-key.ts:22-24`, `src/types.ts:1975-1977`). Project-scope data homes differ and are not covered here.

**Order of writes in `initHttp`.**
1. `src/init.ts:1022-1025`: when a token is given or a key already exists, `prepareLocalAgentHttpEndpointReplacement` runs. It writes only if `config.json` already exists (`src/local-agent.ts:7034-7037`).
2. `src/init.ts:1030-1031`: `saveApiKey(options.token)` writes `~/.teamai/apikey`.
3. `src/init.ts:1045-1050`: team-repo stub `team-repo/teamai.yaml` with `{ team, repo, sharing }`. It holds no token.
4. `src/init.ts:1060` comment: "only the URL is stored, never the key". The config object is at `src/init.ts:1061-1069`, saved at `src/init.ts:1130` (project scope, `saveLocalConfigForScope`) or `:1133` (user scope, `saveLocalConfig`).
5. `src/init.ts:1169`: `initLocalAgentHttp({ endpoint, token, ... })`.

**Files written for the token and the local-agent config.**

| Path | Written by | Mode | Holds the token |
|---|---|---|---|
| `~/.teamai/apikey` | `saveApiKey` (`src/api-key.ts:49-58`), called from `src/init.ts:1031` | `0600`, set at create (`src/api-key.ts:55`) and re-applied with `chmodSync` (`src/api-key.ts:57`) | Yes, the key itself |
| `~/.teamai/token` | `writeTokenFile` (`src/local-agent.ts:6854-6856`), called from `src/local-agent.ts:7185-7186` only when a token is given | `0600` (`src/local-agent.ts:6855`), then `chmod 0600` (`:6856`) | Yes: the agent's own token if one was named with `--agent`, else the token (`src/local-agent.ts:7186`) |
| `~/.teamai/local-agent/config.json` | `saveLocalAgentConfig` (`src/local-agent.ts:1131-1135`), called at `src/local-agent.ts:7183` | `writeJsonAtomic` (`src/utils/fs.ts:392-422`): `0600` when the file is new; an existing file keeps its mode (`src/utils/fs.ts:400`, `:402-408`) | Yes: shared `token` (`src/local-agent.ts:220`) and per-agent `agentTokens` (`src/local-agent.ts:226`) |
| `~/.teamai/local-agent/hermes-a2a-owner.json` | `writeJsonAtomic` (`src/local-agent.ts:7190-7191`), only for a Hermes profile | Same as `config.json` | No: endpoint and profile |
| `~/.teamai/team-repo/teamai.yaml` | `writeFile` (`src/init.ts:1050`) | Not traced | No |
| `<data home>/config.yaml` | `saveLocalConfigForScope` (`src/config.ts:996-1005`) or `saveLocalConfig` (`src/config.ts:788-790`), via `writeFileAtomic` (`src/utils/fs.ts:272-283`, mode at `:279`) | Same as `writeFileAtomic` | No by the code comment (`src/init.ts:1060`). `src/config.ts` has no `token` text (grep). The serializer body was not read. |

Path helpers: `getLocalAgentHome` is `~/.teamai/local-agent` (`src/local-agent.ts:505-511`, root at `:505-507`, `LOCAL_AGENT_DIR` at `:151`). `getConfigPath` is `<local-agent>/config.json` (`src/local-agent.ts:541-543`, `CONFIG_FILE` at `:152`). `getTokenPath` is `~/.teamai/token` (`src/types.ts:2014-2016`). `getHermesA2aOwnerPath` is `src/local-agent.ts:545-547`.

**Conditional write: `config.json` backfill.** `loadLocalAgentConfig` (`src/local-agent.ts:1032`) writes `config.json` when it is missing and a legacy `~/.teamai/config.yaml` names an HTTP repo (`src/local-agent.ts:1084`, legacy read `:1089`). The token is `resolveApiKey()` (`src/local-agent.ts:1093`, save at `:1105`). `configureLocalAgentHttp` calls `loadLocalAgentConfig` at `src/local-agent.ts:7058`, so an init run can write `config.json` twice. The second write, at `:7183`, replaces the first. Whether the backfill fires depends on whether the legacy file names HTTP at that moment. I did not trace the ordering beyond these lines.

**Where the key comes from.** `resolveApiKey` reads `TEAMAI_API_TOKEN`, then `TEAMAI_API_KEY` (`src/api-key.ts:31-33`), then `~/.teamai/apikey` (`src/api-key.ts:36`). So the backfill can store an env-supplied key in `config.json`, even with no `--token`.

**Lock.** `configureLocalAgentHttpLocked` takes `acquireLocalAgentLock(30_000)` (`src/local-agent.ts:7040-7046`, lock at `src/local-agent.ts:513-515`, path `~/.teamai/.local-agent-sync-lock`).

**Not verified.**
- `injectHooksToAllTools` (`src/local-agent.ts:7023`, defined at `src/hooks.ts:4059`) takes no token: its parameters are the tool paths, a base directory, the filters, the tool roots and the Codex trust. The team config it receives comes from `createLocalAgentTeamConfig(endpoint)` (`src/local-agent.ts:1139-1145`), which holds only the endpoint and fixed fields, so no token reaches the tool hook files through this call.
- `teamai.yaml` is written with `writeFile` and no mode (`src/init.ts:1050`, `src/utils/fs.ts:224-228`), so its mode is the process default. The update lock is a temp file hard-linked to its name, or an exclusive `wx` write when the link fails, with no mode either (`src/update.ts:575-594`).
- `config.yaml` is written by `serializeLocalConfig` (`src/config.ts:745`) from the schema's fields. `config.ts` has no `token` field, and default object parsing drops keys the schema does not know (`src/types.ts:1125-1126`), so a token is not written there.
- `getUserHome` returns `installHome` when one is set, else `memberHome()` (`packages/shared/src/home.ts:42-44`). `memberHome` (`:62-70`) takes `HOME`, then `USERPROFILE`, then `os.homedir()`, and throws when none is set.

## 3. Lookup order of `teamai skill get`

**Rule.** `teamai skill get <names...> [--full] [--all]` is registered at `src/index.ts:332-341` and calls `skillGet` (`src/index.ts:341`). `skillGet` (`src/skill-content.ts:499`) reads only the packaged roots. There are no other sources: no team repo, no user directory, no MCP. The roots are `skills/` (deployable stubs) and `skill-data/` (served content), both under `packageRoot()` (`src/skill-content.ts:248-253`; `src/package-info.ts:38-46`).

**Steps, in order.**
1. Listing. `skillGet` lists servable skills (`src/skill-content.ts:501`). `listServableSkills` reads `skill-data/` only (`src/skill-content.ts:281-283`). An entry is listed only if `SKILL.md` exists in it (`src/skill-content.ts:272`). If the list is empty, `rootsMissing` prints an error (`src/skill-content.ts:504`, function at `:471`).
2. Flags. A name starting with `-` is dropped with a warning (`src/skill-content.ts:515`, `requested` at `:512`). An unknown flag never fails the command.
3. Candidate set, `resolvePackagedSkill` (`src/skill-content.ts:289-309`):
   - `servable` = `skill-data/*` (`src/skill-content.ts:293`).
   - `deployed` = `skills/*` (`src/skill-content.ts:294`).
   - `candidates` = `servable`, then deployed names not already in `servable` (`src/skill-content.ts:295`). So skill-data wins a name clash, and the deployed stub stays reachable by its exact name.
4. Exact name. `candidates.find(name)` (`src/skill-content.ts:297-299`).
5. Alias. If no exact match, `SKILL_ALIASES.get(name)` (`src/skill-content.ts:301`). The map is at `src/skill-content.ts:44-51`: `default` to `core`, `onboarding` and `join` to `setup`, `codebase` and `team-wiki-codebase` to `wiki`, `learning`, `learnings` and `teamai-share-learnings` to `share`. The alias target is looked up in the same `candidates` (`src/skill-content.ts:303-306`).
6. Not found. `resolveServableSkill` returns `not-found` (`src/skill-content.ts:337-339`). `skillGet` calls `notFound` and returns (`src/skill-content.ts:548-552`, function at `:464-469`). The message lists the available skills.
7. Gate. `resolveServableSkill` calls `blockReason(skill.name)` with the canonical directory name (`src/skill-content.ts:340`). `blockReason` applies only to `RECALL_DEPENDENT_SKILLS` (`src/skill-content.ts:65`, currently `share`; check at `:224`), using `shareGate` or `gateFor` (`src/skill-content.ts:227`). Because the gate uses the canonical name, an alias of `share` is gated too.
8. Blocked. `refuseBlocked` (`src/skill-content.ts:483`) is called and `skillGet` returns (`src/skill-content.ts:554-557`).
9. Render. Each target goes through `renderSkill` (`src/skill-content.ts:444`) and the outputs are joined with `\n---\n\n` onto stdout.

**Result.** `skill-data/` holds `core`, `setup`, `share`, `wiki`, `workflow`, `workflow-local`. `skills/` holds `teamai`. So `teamai skill get teamai` resolves to the deployed stub, because no servable `teamai` exists. `teamai skill get default` resolves to `core`, and `teamai skill get learning` resolves to `share`, which is then gated by recall or read-only mode.

**Not verified.**
- `rootsMissing` (`src/skill-content.ts:471-476`) prints that the packaged skill content is not found and says to reinstall, then sets exit code 1.
- `renderSkill` (`src/skill-content.ts:444`) reads `SKILL.md`, replaces each `{SKILL_DIR}` with the packaged directory, and with `--full` appends each supplementary file under a `--- <path> ---` header.
- `shareGate` (`src/skill-content.ts:153`) detects the team and passes it to `gateFor` (`:158-165`): no team gives no block, an unusable config gives a `config` block, and otherwise `shareBlock` (`:171-181`) blocks an HTTP source (read-only) and a team whose recall is off. All of it is in `skill-content.ts`.

## Change made to file 18

File `/Users/blackened-blue/Desktop/codespaces/knowledge/18_CLI_Behaviour_Machine_and_Hooks.md`, paragraph under `teamai hooks inject`, `**Writes.**` (line 618). The open note for the Codex trust file and the sentence "Whether `trustCodexForScope` writes `config.toml` was not traced" were replaced. The verified fact: `trustCodexForScope` (`src/hooks.ts:4999`) does not write `config.toml`. It sends `config/batchWrite` edits of `hooks.state` to `codex app-server` (`src/codex-trust.ts:468-477`, `:612`, `:689-701`). Codex reads trust from `$CODEX_HOME/config.toml` (`src/codex-trust.ts:21-23`). teamai saves its own trust state with `saveStateForScope` (`src/hooks.ts:5009-5010`, `:5035`, `:5055`). Where Codex persists the edit is outside this repo, so this document does not describe it. No other line in file 18 changed.
