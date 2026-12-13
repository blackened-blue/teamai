# 32. Module Detail: root `src/` files a to e
<!-- search-anchor: Module Detail: root src/ files a to e, src/dashboard-collector.ts, src/config.ts, src/doctor-delivery.ts, src/index.ts, src/contribute-check.ts, src/doctor.ts, src/coauthor-reconcile.ts, src/autocompact-reconcile.ts, src/codebase-cmd.ts, src/codebase-wiki-lint.ts, readFileSafe, removeAll, startDeepEnrich, reconcileDshHooks, envSet, getAgentVersion, teamai-recall, dryRun, writeFile, shallowClone, remoteHeadSha, queryCodeKnowledge -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for src files a to e: data read and written, config, failure conditions, state paths, callers. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Companion to [21_Module_Index_Root_A.md](./21_Module_Index_Root_A.md). The index gives each file's role; this page gives the internal detail for the same files.

**Scope:** the 70 non-test `.ts` files directly in `src/` whose names start with a, b, c, d or e. Subfolders and `*.test.ts` files are excluded.
**Commit baseline:** 56fabd9e8e7493efc140133ed095131e6ef26f8f (read-only; no command wrote to `~/.teamai` or the team repo).
**Citation form:** `src/<file>:<line>`, relative to the repository root. Each cited line was checked with Read. A completion pass read the ranges that earlier passes had only located by grep or left untraced (bin entry, cache roots, state and team-hook paths, Codex trust bodies, the digest read and print, the dashboard bind address). Items the code does not show are omitted. Coverage is per cited range, not per file: a section states only what its cited lines show. Of the 70 files (30,721 lines), the largest were not read end to end and are covered only by their cited ranges: `doctor-delivery.ts` (3,218 lines), `dashboard-collector.ts` (2,830), `config.ts` (1,557), `codebase-extract.ts` (1,367), `doctor.ts` (1,345), `deep-enrich.ts` (1,337) and `dashboard.ts` (1,065). No open item from the completion pass remains; the pass is recorded in `knowledge/_review/completion-log-32-36.md`.

## Table of contents

- [agent-observation.ts](#agent-observationts)
- [agent-skills.ts](#agent-skillsts)
- [agent-version.ts](#agent-versionts)
- [agy-hook-io.ts](#agy-hook-iots)
- [agy-hooks.ts](#agy-hooksts)
- [api-key.ts](#api-keyts)
- [autocompact-reconcile.ts](#autocompact-reconcilets)
- [bin.ts](#bints)
- [bootstrap.ts](#bootstrapts)
- [bridged-team-hooks.ts](#bridged-team-hooksts)
- [builtin-agents.ts](#builtin-agentsts)
- [builtin-hooks.ts](#builtin-hooksts)
- [builtin-rules.ts](#builtin-rulests)
- [builtin-skills.ts](#builtin-skillsts)
- [bundled-runtime.ts](#bundled-runtimets)
- [cache-cmd.ts](#cache-cmdts)
- [checkout-roles.ts](#checkout-rolests)
- [claude-hook-host.ts](#claude-hook-hostts)
- [cli-int.ts](#cli-intts)
- [cli-skill-names.ts](#cli-skill-namests)
- [cli.ts](#clits)
- [clone.ts](#clonets)
- [coauthor-reconcile.ts](#coauthor-reconcilets)
- [code-knowledge-recall.ts](#code-knowledge-recallts)
- [codebase-cmd.ts](#codebase-cmdts)
- [codebase-extract.ts](#codebase-extractts)
- [codebase-freshness.ts](#codebase-freshnessts)
- [codebase-upgrade-wiki.ts](#codebase-upgrade-wikits)
- [codebase-wiki-lint.ts](#codebase-wiki-lintts)
- [codebase.ts](#codebasets)
- [codebuddy-team-hooks.ts](#codebuddy-team-hookster)
- [codex-project-trust.ts](#codex-project-trustts)
- [codex-team-hooks.ts](#codex-team-hookster)
- [codex-trust.ts](#codex-trustts)
- [command-shell.ts](#command-shellts)
- [config.ts](#configts)
- [contribute-check.ts](#contribute-checkts)
- [contribute.ts](#contributets)
- [copilot-hook-claim.ts](#copilot-hook-claimts)
- [cursor-user-rules.ts](#cursor-user-rulests)
- [dashboard-collector.ts](#dashboard-collectorts)
- [dashboard-html.ts](#dashboard-htmlts)
- [dashboard-scope.ts](#dashboard-scopets)
- [dashboard.ts](#dashboardts)
- [deep-enrich.ts](#deep-enrichts)
- [default-driver.ts](#default-driverts)
- [default-drivers.ts](#default-driversts)
- [default-folders.ts](#default-folderts)
- [default-scorers.ts](#default-scorersts)
- [default-workflows.ts](#default-workflowsts)
- [digest-failures.ts](#digest-failurests)
- [digest.ts](#digestts)
- [doctor-agent-models.ts](#doctor-agent-modelsts)
- [doctor-delivery.ts](#doctor-deliveryts)
- [doctor-git-exclude.ts](#doctor-git-excludets)
- [doctor-sandboxes.ts](#doctor-sandboxests)
- [doctor-scorers.ts](#doctor-scorersts)
- [doctor.ts](#doctorts)
- [driver-identity.ts](#driver-identityts)
- [dry-run-guard.ts](#dry-run-guardts)
- [dsh-hooks.ts](#dsh-hooksts)
- [enrich-with-ai.ts](#enrich-with-aits)
- [env-advisories.ts](#env-advisoriests)
- [env-commands.ts](#env-commandsts)
- [env-exec.ts](#env-exects)
- [env-listing.ts](#env-listingts)
- [env-reserved.ts](#env-reservedts)
- [env-resolution.ts](#env-resolutionts)
- [env-sh-exports.ts](#env-sh-exportsts)
- [exclude.ts](#excludets)

---

## agent-observation.ts

- **`settleObservation(report, definition)`** (`src/agent-observation.ts:246`): turns a driver's report and the step's definition name into an `AgentObservation`, or returns `undefined` when the report has no agent or its tool is not label-shaped (`:253`). It keeps model and effort values only when they are shaped like a name or a label (`:255-261`), keeps `team` and `project` only when their revision or commit matches `COMMIT` (`:262-263`), and stamps the teamai version and the driver kind (`:288`). It adds `fingerprint` only when `fingerprintOf` returns one (`:292-294`, `:297-300`). Callers: `src/session-flow/captures.ts:133`, `:229`, `:471`; `src/workflow/engine.ts:3671`.
- **`UsedSchema`** (`src/agent-observation.ts:78`): zod object `{ skills: string[] }` for the team skills a pass or session loaded. An absent value means nothing observed them; `[]` means none was loaded.
- **`ReportedAgentSchema`** (`src/agent-observation.ts:88`): the shape a driver may report: `recall`, `definition.applied`, `tool`, `model`, `effort`, `team` and `project`. It has no key the engine owns (`definition.name`, `teamai`, `driver`), and zod strips those if a driver sends them (`:83-86`). A value not shaped like a name is dropped when the pass settles, not rejected.
- **`ReportedAgent`** (`src/agent-observation.ts:99`): the type of `ReportedAgentSchema`.
- **`PreparedAgentSchema`** (`src/agent-observation.ts:102`): `ReportedAgentSchema` with a `team` that also has `selection`. It is what teamai observed in a clone it prepared, including the role that clone ran with.
- **`PreparedAgent`** (`src/agent-observation.ts:106`): the type of `PreparedAgentSchema`.
- **`isRecordableName(value)`** (`src/agent-observation.ts:116`): true when the value matches `NAME`.
- **`isRecordableLabel(value)`** (`src/agent-observation.ts:120`): true when the value matches `LABEL`.
- **`observedModel(values)`** (`src/agent-observation.ts:219`): keeps the model-shaped `requested`, `reported` and `alias` values. Returns `undefined` when none is left.
- **`observedEffort(values)`** (`src/agent-observation.ts:224`): keeps the effort-shaped `requested` and `reported` values. Returns `undefined` when none is left.
- **`parseReportedAgent`** (`src/agent-observation.ts:335`): the parser for a report's `agent` field. A wrong JSON type gives an `invalid_report` message.
- **`agentHarnessOf(agent)`** (`src/agent-observation.ts:355`): the harness that an `agent` names. It is `undefined` when no tool was observed, as in a record written before #1176.
- **`HarnessChange`** (`src/agent-observation.ts:391`): one part of the harness that differs between two passes. `from` or `to` is absent when that pass recorded none.
- **`harnessChanges(before, after)`** (`src/agent-observation.ts:411`): the differences from `before` to `after`, in the order the harness line names the parts.
- **`readRecordedAgent`** (`src/agent-observation.ts:436`): the parser for a published entry's `agent`, old or new. A string becomes `{ definition: { name } }`, and an observation is kept as it is.
- **`parseReportedUsed`** (`src/agent-observation.ts:451`): the parser for a report's `used` field. A wrong shape fails with `used must be an object whose skills is an array of skill names`.

- `ObservedEffortSchema` has two optional `Label` fields: `requested` and `reported` (src/agent-observation.ts:51).
Role (from index): schema for what one workflow step pass ran as, with a fingerprint for comparing passes.

- **Data shape:** `AgentObservationSchema` is a zod object with `v: 1`, optional `definition`, `tool` (name, optional version), optional `model`. [src/agent-observation.ts:61](../teamai-cli/src/agent-observation.ts#L61)
- **Validation constants:** `NAME` regex (a letter or digit first, then letters, digits, `.`, `_`, `:`, `@`, `/` or `-`, at most 80 characters in all; no drive letter, no `:/`, no `..`) at [src/agent-observation.ts:30](../teamai-cli/src/agent-observation.ts#L30); `LABEL` regex at [src/agent-observation.ts:33](../teamai-cli/src/agent-observation.ts#L33); `COMMIT` is a 40-hex SHA with an optional 24-hex suffix at [src/agent-observation.ts:34](../teamai-cli/src/agent-observation.ts#L34).
- **Never throws on observation:** `observeLaunch` is documented as never throwing; fields it cannot observe are left out. [src/agent-observation.ts:151](../teamai-cli/src/agent-observation.ts#L151)
- **Composition:** `observeLaunch` runs `getAgentVersion` and `observeCheckout` in parallel, then sets `tool.version` only when a version is returned, and merges the checkout result. [src/agent-observation.ts:152](../teamai-cli/src/agent-observation.ts#L152) to [src/agent-observation.ts:158](../teamai-cli/src/agent-observation.ts#L158)
- **Cache or state paths:** none in this file. The version comes from the in-process cache in [src/agent-version.ts:17](../teamai-cli/src/agent-version.ts#L17).
- **Callers:**
  - `observeLaunch`: [src/workflow/steps/prompt.ts:9](../teamai-cli/src/workflow/steps/prompt.ts#L9) (import)
  - `observeCheckout`: [src/benchmark/start.ts:10](../teamai-cli/src/benchmark/start.ts#L10) (import)

## agent-skills.ts

Role (from index): scans each local agent's skills folder and tags every skill with its origin.

- **Entry:** `scanAgentSkills` builds one view per agent. [src/agent-skills.ts:161](../teamai-cli/src/agent-skills.ts#L161); the installed-agent scan is `scanInstalledAgents` ([src/agent-skills.ts:218](../teamai-cli/src/agent-skills.ts#L218)). For an agent that is not installed, or whose skills folder does not exist, it returns the agent with an empty `skills` list before listing any folder ([src/agent-skills.ts:164-170](../teamai-cli/src/agent-skills.ts#L164)).
- **Reads:** a skill's `SKILL.md` through `readFileSafe` to get its `description` (block scalars folded to one line). [src/agent-skills.ts:239](../teamai-cli/src/agent-skills.ts#L239) to [src/agent-skills.ts:240](../teamai-cli/src/agent-skills.ts#L240)
- **Origin tagging:** `classifySkill` returns a `SkillSource` for a name and optional path. [src/agent-skills.ts:109](../teamai-cli/src/agent-skills.ts#L109). It tests in order: a CLI-owned name is `builtin`; a name the team repo has is `team`, with its namespace; a source install at the skill path, or a recorded source name (only when no path is given, or that source does not track paths), is `source`; anything else is `local-only` ([src/agent-skills.ts:109-129](../teamai-cli/src/agent-skills.ts#L109)). It never returns `workflow`; `classifyInstalledSkill` does (see the Classify bullet).
- **Symlinks:** recorded names also find symlinked installs whose physical path may sit elsewhere. [src/agent-skills.ts:175](../teamai-cli/src/agent-skills.ts#L175)
- **Config and constants:** none found in the lines read. `readFileSafe` folds every read error, a missing file included, into `null` [src/utils/fs.ts:198-204](../teamai-cli/src/utils/fs.ts#L198). Its sibling `readFileIfExists` returns `null` only for a missing file and throws other errors [src/utils/fs.ts:206-216](../teamai-cli/src/utils/fs.ts#L206).
- **Installed-agent scan:** `scanInstalledAgents(localConfig, teamConfig)` ([src/agent-skills.ts:218-232](../teamai-cli/src/agent-skills.ts#L218)) detects the installed agents, builds the classification context once, and returns one `AgentSkillsView` per installed agent. An agent without `installed` set is skipped, so it appears in no output ([src/agent-skills.ts:226-228](../teamai-cli/src/agent-skills.ts#L226)).
- **Types:** `AgentSkill` (`src/agent-skills.ts:29`) is one skill: `name` (relative to the skills root, nesting included), `description`, `path` and `source`. `AgentSkillsView` is one agent with its `skills` ([src/agent-skills.ts:40](../teamai-cli/src/agent-skills.ts#L40)). `ClassifyContext` holds four lookups: team skills by name, source skills, verified source install paths, and the sources that track paths ([src/agent-skills.ts:45](../teamai-cli/src/agent-skills.ts#L45)).
- **Context:** `buildClassifyContext(localConfig)` ([src/agent-skills.ts:60](../teamai-cli/src/agent-skills.ts#L60)) fills the team skills from `collectTeamRepoSkills` ([src/agent-skills.ts:96](../teamai-cli/src/agent-skills.ts#L96)), which keeps the first entry of each name. A failure reading source provenance logs a warning and leaves `sourceSkills` empty ([src/agent-skills.ts:85-87](../teamai-cli/src/agent-skills.ts#L85)).
- **Classify:** `classifyInstalledSkill(name, ctx, skillDir)` ([src/agent-skills.ts:136](../teamai-cli/src/agent-skills.ts#L136)) returns `workflow` when the skill's folder carries pull's generated marker, and otherwise calls `classifySkill`. `formatSkillSource` ([src/agent-skills.ts:141](../teamai-cli/src/agent-skills.ts#L141)) prints the tag: `[team:<namespace>]` or `[team]`, `[builtin]`, `[source:<name>]`, `[workflow]` or `[local-only]`.
- **Description:** `readSkillDescription(skillMdPath)` ([src/agent-skills.ts:239](../teamai-cli/src/agent-skills.ts#L239)) returns a SKILL.md description.
- **`truncate(text, max)`** (`src/agent-skills.ts:253`): a text longer than `max` is cut to `max` characters, the last three being `...`.
- **Callers:**
  - `scanAgentSkills`: [src/status.ts:680](../teamai-cli/src/status.ts#L680)

## agent-version.ts

Role (from index): best-effort detection of an installed agent's version.

- **Cache:** an in-process `Map`, `VERSION_CACHE`, keyed by agent type. [src/agent-version.ts:17](../teamai-cli/src/agent-version.ts#L17). `getAgentVersion` returns the cached value when present, and caches results for the process lifetime. [src/agent-version.ts:61](../teamai-cli/src/agent-version.ts#L61) to [src/agent-version.ts:64](../teamai-cli/src/agent-version.ts#L64)
- **Failure:** returns `''` when there is no detector or the probe throws; the failure is cached too. [src/agent-version.ts:66](../teamai-cli/src/agent-version.ts#L66) to [src/agent-version.ts:77](../teamai-cli/src/agent-version.ts#L77)
- **Clear:** `clearVersionCache` empties the map (labelled for testing). [src/agent-version.ts:84](../teamai-cli/src/agent-version.ts#L84)
- **Config:** `DETECTORS` maps each tool id to a detector or `null`. [src/agent-version.ts:24](../teamai-cli/src/agent-version.ts#L24)
- **Callers:**
  - `getAgentVersion`: [src/read-gates.ts:144](../teamai-cli/src/read-gates.ts#L144), [src/agent-observation.ts:153](../teamai-cli/src/agent-observation.ts#L153), [src/doctor-delivery.ts:3035](../teamai-cli/src/doctor-delivery.ts#L3035), [src/local-agent.ts:3386](../teamai-cli/src/local-agent.ts#L3386), [src/builtin-hooks.ts:578](../teamai-cli/src/builtin-hooks.ts#L578), and `addToolVersion` in [src/session-flow/captures.ts:271](../teamai-cli/src/session-flow/captures.ts#L271)

## agy-hook-io.ts

Role (from index): translates Antigravity CLI (agy) hook stdin and stdout to and from the Claude Code shape.

- **Stdin translation:** `agyHookPayload` returns `null` only for a `prompt-submit` after the first invocation (`invocationNum > 0`). Other events return the Claude-shaped payload with the mapped event name, and the conversation id and workspace copied in. [src/agy-hook-io.ts:92-104](../teamai-cli/src/agy-hook-io.ts#L92)
- **Stdout translation:** `agyHookReply` parses the team decision with `BridgeDecision.safeParse`. [src/agy-hook-io.ts:152](../teamai-cli/src/agy-hook-io.ts#L152) to [src/agy-hook-io.ts:154](../teamai-cli/src/agy-hook-io.ts#L154). A pre-tool block is emitted as `{"decision":"deny","reason":...}`. [src/agy-hook-io.ts:156](../teamai-cli/src/agy-hook-io.ts#L156)
- **Tool list:** `agyToolsFor` parses the tool list with `AgentToolListSchema`, which accepts an array or one comma-separated string and yields an empty list for anything else (`.catch([])`, src/agy-hook-io.ts:43-46, :54). It then maps each Claude tool name to its agy tool name through `CLAUDE_TOOL`, drops the names agy has none for, and removes duplicates (src/agy-hook-io.ts:53-58).
- **Constants:** `CLAUDE_EVENT` maps teamai dispatch events to Claude Code event names. [src/agy-hook-io.ts:17](../teamai-cli/src/agy-hook-io.ts#L17) to [src/agy-hook-io.ts:18](../teamai-cli/src/agy-hook-io.ts#L18). `BridgeDecision` is the zod shape `{block?, context?}`. [src/agy-hook-io.ts:130](../teamai-cli/src/agy-hook-io.ts#L130)
- **Reply shape:** `AgyHookResult` ([src/agy-hook-io.ts:119-124](../teamai-cli/src/agy-hook-io.ts#L119)) holds `builtin`, the built-in pass's stdout, and `team`, the team hooks' decision as the bridge prints it.
- **Cache or state paths:** none in this file.
- **Callers:**
  - `agyHookPayload`: [src/hook-dispatch-cli.ts:519](../teamai-cli/src/hook-dispatch-cli.ts#L519)
  - `agyToolsFor`: [src/resources/agent-format.ts:501](../teamai-cli/src/resources/agent-format.ts#L501)

## agy-hooks.ts
- `hasAgyHooks()` returns false when the hook file is missing or not a readable JSON object, and true only when teamai's named hook is present (src/agy-hooks.ts:80-83).
- `reconcileAgyHooks({ removeAll: true })` deletes only teamai's named hook and returns without writing when it is absent (src/agy-hooks.ts:62-78). An invalid or non-object hooks.json throws at `src/agy-hooks.ts:66` before the `removeAll` branch runs, so nothing is removed.

- **Callers of `reconcileAgyHooks`:** `hooks-cmd.ts:476` (with `removeAll`), `uninstall.ts:3073` (with `removeAll`), and `hooks.ts:3425`, `:4082` and `:4389`.
- **Folder:** `hooks.json` sits in the Antigravity tool home, `hookAdapterDir('agy-hooks')` (src/locate.ts:1535-1536). The module comment names it as `~/.gemini/config/hooks.json` (src/agy-hooks.ts:6-8).

Role (from index): writes, reconciles and checks teamai's one named hook in the Antigravity `hooks.json`.

- **File:** `agyHookFile()` returns `<hookAdapterDir('agy-hooks')>/hooks.json`. [src/agy-hooks.ts:13](../teamai-cli/src/agy-hooks.ts#L13) to [src/agy-hooks.ts:14](../teamai-cli/src/agy-hooks.ts#L14)
- **Constants:** `HOOK_NAME = 'teamai'` at [src/agy-hooks.ts:11](../teamai-cli/src/agy-hooks.ts#L11); `BUILTIN_TIMEOUT = 60` seconds at [src/agy-hooks.ts:23](../teamai-cli/src/agy-hooks.ts#L23).
- **Write path:** `reconcileAgyHooks` reads the file with `readJsonObject`. [src/agy-hooks.ts:62](../teamai-cli/src/agy-hooks.ts#L62) to [src/agy-hooks.ts:64](../teamai-cli/src/agy-hooks.ts#L64). The doc comment says a file that is not a JSON object is left as it is, but the code does not do this: `readJsonObject` reports a non-object file as `invalid`, so line 66 throws for it too (see the Failure bullet). [src/agy-hooks.ts:61](../teamai-cli/src/agy-hooks.ts#L61)
- **Failure:** throws when `hooks.json` is not valid JSON or not a JSON object, with a message asking the member to fix it. [src/agy-hooks.ts:66](../teamai-cli/src/agy-hooks.ts#L66)
- **Hook command:** `dispatchCommand(event)` ([src/agy-hooks.ts:18](../teamai-cli/src/agy-hooks.ts#L18) to [src/agy-hooks.ts:20](../teamai-cli/src/agy-hooks.ts#L20)) builds the command agy runs for an event: `teamai hook-dispatch <event> --tool agy` on Windows, and `getDispatchCommand(event, 'agy')` elsewhere. Each entry's `timeout` is `Math.max(BUILTIN_TIMEOUT, slowest team hook on that event)` ([src/agy-hooks.ts:31](../teamai-cli/src/agy-hooks.ts#L31) to [src/agy-hooks.ts:34](../teamai-cli/src/agy-hooks.ts#L34)). How agy enforces that timeout is not shown in the code.
- **Add path:** without `removeAll`, `reconcileAgyHooks` sets `hooks.teamai` to `teamaiHook(await bridgedTeamHookEvents('agy'))` and writes the whole object back with `writeJsonAtomic`, so the other named hooks stay as they are ([src/agy-hooks.ts:72](../teamai-cli/src/agy-hooks.ts#L72) to [src/agy-hooks.ts:76](../teamai-cli/src/agy-hooks.ts#L76)).
- **Cache or state paths:** none in this file.
- **Callers:**
  - `reconcileAgyHooks({ removeAll: true })`: [src/hooks-cmd.ts:476](../teamai-cli/src/hooks-cmd.ts#L476)
  - `hasAgyHooks`: [src/doctor.ts:513](../teamai-cli/src/doctor.ts#L513)

## api-key.ts

Role (from index): resolves and saves the Bearer API key for the HTTP team repo and the agent status reporter.

- **Key file:** `getApiKeyPath()` returns `<user home>/.teamai/apikey`. [src/api-key.ts:22](../teamai-cli/src/api-key.ts#L22) to [src/api-key.ts:23](../teamai-cli/src/api-key.ts#L23)
- **Env first:** `resolveApiKey` takes `TEAMAI_API_TOKEN` when it is any non-empty string, even blanks; `TEAMAI_API_KEY` is read only when the token is empty (`||`). A value that is blank after trimming is not a key: the key file is read next, and `TEAMAI_API_KEY` is not tried. [src/api-key.ts:31](../teamai-cli/src/api-key.ts#L31) to [src/api-key.ts:33](../teamai-cli/src/api-key.ts#L33)
- **File fallback:** reads the key file through `readRegularFileSync`. [src/api-key.ts:36](../teamai-cli/src/api-key.ts#L36) to [src/api-key.ts:38](../teamai-cli/src/api-key.ts#L38)
- **Missing key:** returns `null`; the read error is swallowed. [src/api-key.ts:39](../teamai-cli/src/api-key.ts#L39) to [src/api-key.ts:43](../teamai-cli/src/api-key.ts#L43)
- **Save:** `saveApiKey` trims the key, throws on an empty key, creates the parent folder, writes with mode `0600`, then re-asserts the mode with `chmodSync`. [src/api-key.ts:49](../teamai-cli/src/api-key.ts#L49) to [src/api-key.ts:57](../teamai-cli/src/api-key.ts#L57)
- **Callers:**
  - `saveApiKey`: [src/init.ts:1031](../teamai-cli/src/init.ts#L1031)
  - `resolveApiKey`: [src/init.ts:1022](../teamai-cli/src/init.ts#L1022), [src/init.ts:1035](../teamai-cli/src/init.ts#L1035), [src/local-agent.ts:1093](../teamai-cli/src/local-agent.ts#L1093), [src/pull.ts:180](../teamai-cli/src/pull.ts#L180)

## autocompact-reconcile.ts
- `autoCompactRecordPath()` returns `~/.teamai/autocompact-managed.json` under the user's home (src/autocompact-reconcile.ts:99-101).
- `loadAutoCompactRecord()` returns an empty record for any read that is not `ok`: a missing file, or JSON that does not parse or is not an object ([src/utils/fs.ts:331-345](../teamai-cli/src/utils/fs.ts#L331), [src/autocompact-reconcile.ts:103-106](../teamai-cli/src/autocompact-reconcile.ts#L103)). Otherwise it keeps only string values and drops the rest without a warning ([src/autocompact-reconcile.ts:108-112](../teamai-cli/src/autocompact-reconcile.ts#L108)).
- **Callers of `resolveAutoCompactTokens`** (defined at [src/types.ts:397](../teamai-cli/src/types.ts#L397)): `reconcileAutoCompactForConfig` ([src/autocompact-reconcile.ts:544](../teamai-cli/src/autocompact-reconcile.ts#L544)) and [src/member-settings-report.ts:431](../teamai-cli/src/member-settings-report.ts#L431).

Role (from index): translates the team's auto-compact threshold into each installed tool's own config.

- **Per-tool file:** `FILE_OF` maps `claude` and `buddy` to `settings.json`, `codex` to `config.toml`, `dsh` to `cordis.patch.yml`. [src/autocompact-reconcile.ts:56](../teamai-cli/src/autocompact-reconcile.ts#L56)
- **Constants:** window bounds `WINDOW_MIN = 100_000` and `WINDOW_MAX = 1_000_000` at [src/autocompact-reconcile.ts:58](../teamai-cli/src/autocompact-reconcile.ts#L58) to [src/autocompact-reconcile.ts:59](../teamai-cli/src/autocompact-reconcile.ts#L59); `CLAUDE_BUFFER = 33_000` at [src/autocompact-reconcile.ts:62](../teamai-cli/src/autocompact-reconcile.ts#L62); `BUDDY_DEFAULT_RATIO = 0.92` at [src/autocompact-reconcile.ts:63](../teamai-cli/src/autocompact-reconcile.ts#L63); `DSH_RETAIN_RATIO = 0.16` at [src/autocompact-reconcile.ts:65](../teamai-cli/src/autocompact-reconcile.ts#L65); `DSH_DEFAULT_RATIO = 0.8` at [src/autocompact-reconcile.ts:66](../teamai-cli/src/autocompact-reconcile.ts#L66); `CODEX_KEY = 'model_auto_compact_token_limit'` at [src/autocompact-reconcile.ts:351](../teamai-cli/src/autocompact-reconcile.ts#L351).
- **Lock and record:** `reconcileAutoCompactLocked` takes `<autoCompactRecordPath()>.lock` with `RECORD_LOCK_WAIT = { attempts: 20, delayMs: 100 }` (defined at [src/autocompact-reconcile.ts:119](../teamai-cli/src/autocompact-reconcile.ts#L119)). [src/autocompact-reconcile.ts:126](../teamai-cli/src/autocompact-reconcile.ts#L126) to [src/autocompact-reconcile.ts:130](../teamai-cli/src/autocompact-reconcile.ts#L130). Returns `null` when another process holds the lock, and nothing is written. [src/autocompact-reconcile.ts:122](../teamai-cli/src/autocompact-reconcile.ts#L122) to [src/autocompact-reconcile.ts:125](../teamai-cli/src/autocompact-reconcile.ts#L125)
- **Cache read (Buddy):** `buddyRatio` reads `<home>/cache`, keeps files matching `acc-product-config-v3*.json`, and sorts them newest first by mtime. [src/autocompact-reconcile.ts:209](../teamai-cli/src/autocompact-reconcile.ts#L209) to [src/autocompact-reconcile.ts:217](../teamai-cli/src/autocompact-reconcile.ts#L217)
- **Write paths:** the Codex target splices a number or `null` into the TOML text and writes it. [src/autocompact-reconcile.ts:511](../teamai-cli/src/autocompact-reconcile.ts#L511) to [src/autocompact-reconcile.ts:513](../teamai-cli/src/autocompact-reconcile.ts#L513). The dsh target edits the YAML row list, and writes `[]` when the list is empty and has no comments. [src/autocompact-reconcile.ts:518](../teamai-cli/src/autocompact-reconcile.ts#L518) to [src/autocompact-reconcile.ts:528](../teamai-cli/src/autocompact-reconcile.ts#L528)
- **Failure:** throws when the dsh file does not hold a YAML list of rows. [src/autocompact-reconcile.ts:523](../teamai-cli/src/autocompact-reconcile.ts#L523)
- **`parseRows(source)`:** not exported. A `null` source gives `[]`; a YAML parse error gives `null`; an empty document gives `[]`; rows that fail the row schema give `null` ([src/autocompact-reconcile.ts:338-349](../teamai-cli/src/autocompact-reconcile.ts#L338)).
- **`reconcileAutoCompactForConfig`:** returns `{ changes, managed }`, the changes and the next record. Per target, an unreadable file is skipped and left as it is ([src/autocompact-reconcile.ts:551-553](../teamai-cli/src/autocompact-reconcile.ts#L551)). A set value that differs from the recorded one is skipped as `the member set their own value`, and its record entry is dropped ([src/autocompact-reconcile.ts:557](../teamai-cli/src/autocompact-reconcile.ts#L557)). A target with no policy, or one that declines, has teamai's value removed when the file still holds it, or is skipped with the reason; its record entry is dropped either way. A value already in place is `already applied`; otherwise the value is written, then recorded ([src/autocompact-reconcile.ts:537](../teamai-cli/src/autocompact-reconcile.ts#L537)).
- **Callers:**
  - `reconcileAutoCompactLocked`: [src/pull.ts:5102](../teamai-cli/src/pull.ts#L5102) to [src/pull.ts:5103](../teamai-cli/src/pull.ts#L5103)
</content>

## bin.ts

Role (from index): executable entry that answers login-deferred and background-only hooks before the CLI bundle loads.

- **Login-deferred hook:** runs `runLoginDeferredHook` on `process.argv` with `env`, `platform` and `stdin`, and exits with its code when it returns non-null. [src/bin.ts:6](../teamai-cli/src/bin.ts#L6), [src/bin.ts:8](../teamai-cli/src/bin.ts#L8)
- **Background-only hook:** `runHookFastPath` is given `entry` set to this file's URL; a `'done'` result exits 0. [src/bin.ts:13](../teamai-cli/src/bin.ts#L13) to [src/bin.ts:20](../teamai-cli/src/bin.ts#L20)
- **Compile cache:** calls `module.enableCompileCache` only when it exists (Node 22.1+). [src/bin.ts:30](../teamai-cli/src/bin.ts#L30)
- **Load of the CLI:** `await import(new URL('./cli.js', import.meta.url).href)`. [src/bin.ts:33](../teamai-cli/src/bin.ts#L33)
- **Failure:** no try/catch in this file.
- **Package link:** `package.json` maps `teamai` to `dist/index.js` (package.json:7). The build makes `src/bin.ts` the `index` entry, so `dist/index.js` is this file [tsup.config.ts:52-53](../teamai-cli/tsup.config.ts#L52). Its `cli.js` import resolves beside it at run time (src/bin.ts:33).
- **Callers:** none found by grep for an import of `bin.ts` in `src/`; it is an entry module.

## bootstrap.ts
- `BootstrapResult` (`src/bootstrap.ts:34`): what the bootstrap reports: `bootstrapped`, `already` (a config exists once the lock is held), or `skip` (the lock is held by another bootstrap, or planning finds nothing).
- `previewSelfBootstrap(dir)` returns null when the directory has no self-mode marker, because no pending bootstrap is found (src/bootstrap.ts:229-236).

- `previewSelfBootstrap(dir)` returns `null` when there is no pending self-mode bootstrap or no plan, and otherwise the config the bootstrap would write (src/bootstrap.ts:229-244).
Role (from index): self-mode bootstrap that restores a teammate's machine-local config after cloning a `mode: self` repo.

- **Read:** `readSelfModeMarker(dir)` reads `<dir>/.teamai/teamai.yaml` and returns `null` when the content is falsy. [src/bootstrap.ts:48](../teamai-cli/src/bootstrap.ts#L48) to [src/bootstrap.ts:52](../teamai-cli/src/bootstrap.ts#L52)
- **Write:** saves the project config with `saveLocalConfigForScope(localConfig, 'project', businessRepoRoot)`. [src/bootstrap.ts:290](../teamai-cli/src/bootstrap.ts#L290)
- **Write:** member registration writes `memberPath` with `YAML.stringify(config)`. [src/bootstrap.ts:356](../teamai-cli/src/bootstrap.ts#L356)
- **Lock:** `<businessRepoRoot>/.teamai/<BOOTSTRAP_LOCK_FILENAME>`, taken with `acquireLock`; a busy lock logs and skips. [src/bootstrap.ts:266](../teamai-cli/src/bootstrap.ts#L266) to [src/bootstrap.ts:271](../teamai-cli/src/bootstrap.ts#L271). Released in `finally`. [src/bootstrap.ts:371](../teamai-cli/src/bootstrap.ts#L371) to [src/bootstrap.ts:372](../teamai-cli/src/bootstrap.ts#L372)
- **Cache:** a comment at the save step says the pull cache is invalidated so the next pull does a full sync. [src/bootstrap.ts:292](../teamai-cli/src/bootstrap.ts#L292). The invalidation is a state write: it loads the scope's state, sets `lastPullRev` to `null`, and saves it back [src/bootstrap.ts:293-297](../teamai-cli/src/bootstrap.ts#L293). The state file is `state.json` in the scope's data home [src/types.ts:4014-4016](../teamai-cli/src/types.ts#L4014), read and saved by `loadStateForScope` and `saveStateForScope` [src/config.ts:1035-1050](../teamai-cli/src/config.ts#L1035). A failure in the block is caught and ignored [src/bootstrap.ts:297-299](../teamai-cli/src/bootstrap.ts#L297).
- **Failure:** non-blocking by design. Member registration errors are logged and skipped. [src/bootstrap.ts:360](../teamai-cli/src/bootstrap.ts#L360) to [src/bootstrap.ts:362](../teamai-cli/src/bootstrap.ts#L362). The outer catch logs and returns `'skip'`. [src/bootstrap.ts:367](../teamai-cli/src/bootstrap.ts#L367) to [src/bootstrap.ts:370](../teamai-cli/src/bootstrap.ts#L370)
- **Callers:**
  - `previewSelfBootstrap`: [src/config.ts:1382](../teamai-cli/src/config.ts#L1382) to [src/config.ts:1383](../teamai-cli/src/config.ts#L1383)
  - `readSelfModeMarker`: [src/init.ts:2070](../teamai-cli/src/init.ts#L2070)

## bridged-team-hooks.ts

- `isBridgedTeamHookTool(tool)` is true when the tool has a bridge (src/bridged-team-hooks.ts:91-93).
Role (from index): runs team hooks for tools whose host cannot load a Claude hook file, from one Claude-shaped file per tool.

- **Events:** `BRIDGED_TEAM_HOOK_EVENTS` is the five events a bridge runs team hooks on: SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop. [src/bridged-team-hooks.ts:82](../teamai-cli/src/bridged-team-hooks.ts#L82)
- **Bridge table:** `BRIDGES` (src/bridged-team-hooks.ts:42) is a non-exported map from hook adapter ID to a `Bridge`, or `null` when the host runs its own Claude file. A `Bridge` has a reply format, `bridge`, `kiro` or `hermes` (src/bridged-team-hooks.ts:27-33), and a map from the host's tool names to Claude's names, such as `bash` to `Bash` (src/bridged-team-hooks.ts:35-39, :46). `dsh-hooks` is `null` (src/bridged-team-hooks.ts:78). The lookup is at src/bridged-team-hooks.ts:87.
- **Hermes working directory:** the payload `cwd` is replaced by `TERMINAL_CWD` when set. [src/bridged-team-hooks.ts:201](../teamai-cli/src/bridged-team-hooks.ts#L201) to [src/bridged-team-hooks.ts:203](../teamai-cli/src/bridged-team-hooks.ts#L203)
- **Block decision:** exit code 2 with stderr blocks; the reason is trimmed stderr or `Blocked by team hook <id>`. [src/bridged-team-hooks.ts:232](../teamai-cli/src/bridged-team-hooks.ts#L232)
- **Throws:** `runBridgedTeamHooks` throws an `Error` whose message is `<tool> does not run team hooks through teamai's bridge` when the tool has no bridge. [src/bridged-team-hooks.ts:379](../teamai-cli/src/bridged-team-hooks.ts#L379)
- **bridgedTeamHookEvents:** returns a map from each event the file has hooks on to the longest of their timeouts (60 s when one has none). A missing file gives an empty map, silently. An invalid file gives an empty map and a `log.warn` with `teamai: <file> is not a hook file (<schema issues>), so no team hook runs. Delete it, then run teamai pull to write it again.` [src/bridged-team-hooks.ts:140-148](../teamai-cli/src/bridged-team-hooks.ts#L140)
- **Reply:** `BridgeReply` (src/bridged-team-hooks.ts:291) is what the dispatcher prints and exits with: `code`, `stdout` and `stderr`. `runBridgedTeamHooks` returns one. [src/bridged-team-hooks.ts:376](../teamai-cli/src/bridged-team-hooks.ts#L376) An invalid team-hook file gives empty `stdout` and the invalid-file message on `stderr`, with `code` 0 (1 for Hermes, because its `stderr` is not empty) [src/bridged-team-hooks.ts:382](../teamai-cli/src/bridged-team-hooks.ts#L382), [src/bridged-team-hooks.ts:300](../teamai-cli/src/bridged-team-hooks.ts#L300).
- **Cache or state paths:** `readTeamHooks(tool)` reads `bridgedTeamHookFile(tool)`, which is `<teamai home>/team-hooks/<tool>.json` for the tools the bridge serves. Kiro is read the same way, from `team-hooks/kiro.json` (`bridgedTeamHookEvents('kiro')`, `src/kiro-hooks.ts:65-75`). It writes its own output, `teamai-team.json` under `hookAdapterDir('kiro-hooks')` (`src/kiro-hooks.ts:34-35`), not a file under `team-hooks/`. [src/bridged-team-hooks.ts:96-102](../teamai-cli/src/bridged-team-hooks.ts#L96). The teamai home is `~/.teamai` [src/types.ts:1975-1977](../teamai-cli/src/types.ts#L1975). A missing file means no hooks; a file that fails the hook-file schema is `invalid`, with the schema issues as the error [src/bridged-team-hooks.ts:117-128](../teamai-cli/src/bridged-team-hooks.ts#L117).
- **Callers:**
  - `runBridgedTeamHooks` from the `--team-hooks` command: [src/index.ts:1504](../teamai-cli/src/index.ts#L1504). The agy branch of `hook-dispatch-cli` is at [src/hook-dispatch-cli.ts:691](../teamai-cli/src/hook-dispatch-cli.ts#L691) to [src/hook-dispatch-cli.ts:692](../teamai-cli/src/hook-dispatch-cli.ts#L692).
  - `bridgedTeamHookEvents`: [src/hermes-hooks.ts:378](../teamai-cli/src/hermes-hooks.ts#L378), [src/kiro-hooks.ts:72](../teamai-cli/src/kiro-hooks.ts#L72), [src/agy-hooks.ts:73](../teamai-cli/src/agy-hooks.ts#L73), and [src/openclaw-hooks.ts:529](../teamai-cli/src/openclaw-hooks.ts#L529)

## builtin-agents.ts

Role (from index): deploys the shipped subagent `teamai-recall` into each tool's agents folder on pull.
- **Return and dry run:** `deployBuiltinAgents` returns the number of deployments (`src/builtin-agents.ts:350`). It returns 0 when the built-in agents directory is missing or unreadable (`src/builtin-agents.ts:240`, `:248`), or when no built-in agent file is left after the `skipRecall` filter (`src/builtin-agents.ts:258`). Under `dryRun` it skips creating directories and writes nothing, but still counts each deployment it would make (`src/builtin-agents.ts:293`, `:317-319`). A file that fails is logged as a warning and skipped while the rest still deploy (`src/builtin-agents.ts:342-346`), and a destination that holds the member's edit is kept with a warning (`src/builtin-agents.ts:328-331`).
- **Callers of `shippedAgentRender`:** `src/resources/agents.ts:482` and `:2466`.
- **Unknown stem:** `shippedAgentRender` returns `undefined` before it reads any file, when `stem` is not in `BUILTIN_AGENT_NAMES`. [src/builtin-agents.ts:160](../teamai-cli/src/builtin-agents.ts#L160) to [src/builtin-agents.ts:161](../teamai-cli/src/builtin-agents.ts#L161)
- **Unreadable source:** `shippedAgentRender` returns `undefined` when the bundled file cannot be read (a dev checkout without the bundled agents), and the caller then throws `cannot read <src>` as described below. [src/builtin-agents.ts:165](../teamai-cli/src/builtin-agents.ts#L165) to [src/builtin-agents.ts:169](../teamai-cli/src/builtin-agents.ts#L169)

- **Name:** `RECALL_AGENT = 'teamai-recall'`. [src/builtin-agents.ts:42](../teamai-cli/src/builtin-agents.ts#L42)
- **Set:** `BUILTIN_AGENT_NAMES` is a `Set<string>` that holds only `RECALL_AGENT`. [src/builtin-agents.ts:49](../teamai-cli/src/builtin-agents.ts#L49) Its doc comment ([src/builtin-agents.ts:44](../teamai-cli/src/builtin-agents.ts#L44) to [src/builtin-agents.ts:48](../teamai-cli/src/builtin-agents.ts#L48)) says a push leaves a copy of one of these agents out unless a team agent of that name replaces it.
- **Source read:** lists the built-in agents folder with `fs.promises.readdir`, and catches the failure. [src/builtin-agents.ts:245](../teamai-cli/src/builtin-agents.ts#L245) to [src/builtin-agents.ts:247](../teamai-cli/src/builtin-agents.ts#L247)
- **Throws:** an invalid built-in agent file throws with its stem and reason. [src/builtin-agents.ts:173](../teamai-cli/src/builtin-agents.ts#L173). A source that cannot be rendered throws `cannot read <src>`. [src/builtin-agents.ts:308](../teamai-cli/src/builtin-agents.ts#L308)
- **Write:** removes stale sibling files for the tool's native extension, then `writeFile(dest, rendered.content)`. [src/builtin-agents.ts:336](../teamai-cli/src/builtin-agents.ts#L336) to [src/builtin-agents.ts:337](../teamai-cli/src/builtin-agents.ts#L337)
- **Callers:**
  - `deployBuiltinAgents`, `builtinAgentsReplacedByTeam`: [src/recall-toggle.ts:122](../teamai-cli/src/recall-toggle.ts#L122), [src/recall-toggle.ts:129](../teamai-cli/src/recall-toggle.ts#L129)
  - `deployBuiltinAgents` is also imported dynamically in `pull.ts` at lines 2403 and 3115 [src/pull.ts:2403](../teamai-cli/src/pull.ts#L2403) and [src/pull.ts:3115](../teamai-cli/src/pull.ts#L3115).

## builtin-hooks.ts

- `resolveCliEntry()` is called by 11 modules, among them `doctor.ts`, `hook-dispatch-cli.ts`, `hook-handlers.ts`, the hook installers (`hermes-hooks.ts`, `omp-hooks.ts`, `pi-hooks.ts`, `openclaw-hooks.ts`, `opencode-hooks.ts`), and the skill driver and place clone (`workflow/drivers/skill/`, `workflow/place/clone.ts`). `resolveCliEntry()` (src/builtin-hooks.ts:107-109) returns `process.argv[1]`, or the bundle's own entry script when argv is empty. A hook launcher can leave `argv[1]` empty, and a spawn with an empty script path fails silently, so a re-run of the CLI resolves through this function.

Role (from index): holds the CLI's fixed operational hooks as data, the `teamai` wrapper script, and the dispatch command builder.

- **Constants:** `TEAMAI_BIN_DIR = '.teamai/bin'` at [src/builtin-hooks.ts:39](../teamai-cli/src/builtin-hooks.ts#L39); `WRAPPER_NAME = 'teamai'` at [src/builtin-hooks.ts:40](../teamai-cli/src/builtin-hooks.ts#L40); `CODEBUDDY_HOOK_WRAPPER` at [src/builtin-hooks.ts:41](../teamai-cli/src/builtin-hooks.ts#L41).
- **Shell check and cache:** `hasShell()` caches `fs.existsSync('/bin/sh')` in a module variable; a read error sets `false`. [src/builtin-hooks.ts:64](../teamai-cli/src/builtin-hooks.ts#L64) to [src/builtin-hooks.ts:75](../teamai-cli/src/builtin-hooks.ts#L75). `_resetShellCache` clears it and the bundled-runtime cache, for tests. [src/builtin-hooks.ts:79](../teamai-cli/src/builtin-hooks.ts#L79) to [src/builtin-hooks.ts:82](../teamai-cli/src/builtin-hooks.ts#L82)
- **Wrapper write:** creates `binDir`, skips the write when `isWrapperCurrent` holds, otherwise writes `<wrapper>.<pid>.tmp` with mode `0755` and renames it over the wrapper. [src/builtin-hooks.ts:177](../teamai-cli/src/builtin-hooks.ts#L177) to [src/builtin-hooks.ts:184](../teamai-cli/src/builtin-hooks.ts#L184)
- **Command builder:** `getDispatchCommand(event, tool, matcher?, binPath?)`. [src/builtin-hooks.ts:291](../teamai-cli/src/builtin-hooks.ts#L291)
- **Wrapper source:** `teamaiWrapperSource({ node, entry })`. [src/builtin-hooks.ts:117](../teamai-cli/src/builtin-hooks.ts#L117)
- **Callers:**
  - `ensureTeamaiWrapper`: [src/git-hook.ts:244](../teamai-cli/src/git-hook.ts#L244)
  - `teamaiWrapperSource`: [src/doctor.ts:613](../teamai-cli/src/doctor.ts#L613)

- **Exports not described above:** `resolveTeamaiEntryScript(): string | null` (src/builtin-hooks.ts:89), `teamaiWrapperPath(): string` (:112), `skipToolsWithoutShell(tools)`, which returns a `Set` of tool names (:227), `getTeamHookDispatchCommand(event, tool)` (:344), `getCodebuddyTeamHookDispatchCommand` (:358), `getTeamHookDispatchCommandWindows(event, tool)` (:380), `RETIRED_TODOWRITE_HOOK_KEY` = `'Hook dispatch post-tool-use TodoWrite'` (:464), `retiredBuiltinHookDefs(tool)` (:537), the `BuiltinHookForm` type with `unwaited` and `loginDeferred` (:546), `WAITED_LOGIN_FORM`, the form with both flags false (:549), `BUILTIN_HOOK_FORMS`, the list of forms (:552), `builtinHookForm(tool, destination)`, which returns a promise of a form (:562), `recognisedBuiltinHookDefs(tool)` (:599), `installedBuiltinHookDefs(tool, settingsDriven)` (:742), `takesAllBuiltins(tool)` (:771) and the `BuiltinHookOverride` interface (:776).
- **`builtinHookForm` results:** for a `user` destination off Windows, a tool without `unwaitedSince` gets `unwaited: false`. Otherwise `unwaited` is true only when the tool's version (`getAgentVersion`, or the oldest Codex build for `codex-builds`) is at least `unwaitedSince`; an unreadable version is `''`, so `unwaited` is false. `loginDeferred` is the tool's `loginDeferrable` flag. A `project` destination, or Windows, gets `WAITED_LOGIN_FORM`, which has both flags false (`src/builtin-hooks.ts:549`, `:562-571`, `:573-593`).

## builtin-rules.ts
- `TEAMAI_CONTEXT_RULE_NAME` is `'teamai-context'` (src/builtin-rules.ts:47).
- `isDeployedRecallRule(content)` is true when the SHA-256 of the content is one of the known deployed recall rule hashes; empty content is not among them (src/builtin-rules.ts:197-199). Its caller is `src/resources/rules.ts:1490`, which counts a tool's `teamai-recall` file as owned when its content is a deployed recall rule or a record of a team replacement exists for it, and as edited otherwise.

Role (from index): deploys the built-in rules to each tool on pull. Its rule list holds only `teamai-recall` (src/builtin-rules.ts:85-87); `teamai-context` is teamai's own instruction file (see `42_Module_Detail_Tool_Packages.md`), not a rule this function writes.

- **Name:** `RECALL_RULE_NAME = 'teamai-recall'`. [src/builtin-rules.ts:202](../teamai-cli/src/builtin-rules.ts#L202)
- **Write:** each built-in rule goes to `rulesDir/<name><ext>` through `writeFile`. [src/builtin-rules.ts:122](../teamai-cli/src/builtin-rules.ts#L122) to [src/builtin-rules.ts:124](../teamai-cli/src/builtin-rules.ts#L124). A hash is recorded when `rule.replaced` and a ledger is given. [src/builtin-rules.ts:127](../teamai-cli/src/builtin-rules.ts#L127)
- **Delete (legacy `.md`):** when the tool's extension is not `.md`, `unlink` removes `<name>.md` and swallows the error. [src/builtin-rules.ts:131](../teamai-cli/src/builtin-rules.ts#L131) to [src/builtin-rules.ts:137](../teamai-cli/src/builtin-rules.ts#L137)
- **Exports not described above:** `BUILTIN_RULE_NAMES` (src/builtin-rules.ts:38), the set of built-in rule names that push leaves out of the team repo (currently `teamai-recall`); `RecallTexts` (:208), the recall rule and its blocks for one language, as pull writes them (`rule`, `block`, `directBlock`); `RecallFolder` (:220), a recall folder's `dir`, its `path` from the repo root, and whether it is the team's (`team`); `RecallResolution` (:284), the recall texts that apply, teamai's folder, the team's folder (in force, or refused with what pull prints) and the stray files (`texts`, `teamai`, `team`, `strays`), the team's files that replace no file of teamai's (`:292`).
- **Delete (legacy names):** `LEGACY_RULE_NAMES` files are unlinked for both extensions, errors swallowed. [src/builtin-rules.ts:142](../teamai-cli/src/builtin-rules.ts#L142) to [src/builtin-rules.ts:147](../teamai-cli/src/builtin-rules.ts#L147)
- **Result:** `deployBuiltinRules` returns the number of tools it deployed to, not rule names (`deployed`, src/builtin-rules.ts:163). A dry run counts a tool it would have written to and writes nothing (src/builtin-rules.ts:105-111). A tool is skipped when it has no writable own rules directory (src/builtin-rules.ts:92-98) or when its rules directory does not exist (`:102`). A write failure for one tool is logged, not thrown; the tool is added to `toolsMissingRules` and not counted (src/builtin-rules.ts:156-159).
- **Throws:** when teamai's recall folder cannot be read, `resolveRecall` throws and asks for a reinstall. [src/builtin-rules.ts:254](../teamai-cli/src/builtin-rules.ts#L254)
- **Callers:**
  - `deployBuiltinRules`: [src/recall-toggle.ts:121](../teamai-cli/src/recall-toggle.ts#L121), [src/recall-toggle.ts:127](../teamai-cli/src/recall-toggle.ts#L127), [src/pull.ts:2407](../teamai-cli/src/pull.ts#L2407), [src/pull.ts:3103](../teamai-cli/src/pull.ts#L3103)
  - `resolveRecall`: [src/status.ts:580](../teamai-cli/src/status.ts#L580), [src/review-branch.ts:248](../teamai-cli/src/review-branch.ts#L248), [src/dashboard/layered-resources.ts:545](../teamai-cli/src/dashboard/layered-resources.ts#L545)

## builtin-skills.ts

Role (from index): deploys the one shipped skill (the `teamai` stub) and prunes legacy built-in skills.

- **Packaged files:** `PACKAGED_SKILL_FILES` is a map from skill name to its file list, built from `PACKAGED_SKILL_DIGESTS`. [src/builtin-skills.ts:54](../teamai-cli/src/builtin-skills.ts#L54) to [src/builtin-skills.ts:55](../teamai-cli/src/builtin-skills.ts#L55)
- **Kept stub:** `keptStubLine(destDir, skillName)` returns null when the destination has no `SKILL.md`, or when the file there is one teamai owns. Otherwise it returns a line saying the file is tracked or holds member instructions; the deploy logs it and skips that skill for that tool ([src/builtin-skills.ts:238](../teamai-cli/src/builtin-skills.ts#L238) to [src/builtin-skills.ts:246](../teamai-cli/src/builtin-skills.ts#L246); skip at [src/builtin-skills.ts:334](../teamai-cli/src/builtin-skills.ts#L334) to [src/builtin-skills.ts:339](../teamai-cli/src/builtin-skills.ts#L339)). The doctor check calls it too, through a dynamic import ([src/doctor-delivery.ts:565](../teamai-cli/src/doctor-delivery.ts#L565)) and at [src/doctor-delivery.ts:570](../teamai-cli/src/doctor-delivery.ts#L570).
- **Prune run id:** `PRUNE_RUN_ID` is an ISO timestamp plus the process id. [src/builtin-skills.ts:62](../teamai-cli/src/builtin-skills.ts#L62)
- **Symlink guard:** a legacy skill whose folder is reached through a symlink is skipped with a warning; nothing is read, copied or removed. [src/builtin-skills.ts:152](../teamai-cli/src/builtin-skills.ts#L152) to [src/builtin-skills.ts:154](../teamai-cli/src/builtin-skills.ts#L154)
- **Source read:** `fs.promises.readdir(builtinDir)` inside a try. [src/builtin-skills.ts:218](../teamai-cli/src/builtin-skills.ts#L218) to [src/builtin-skills.ts:219](../teamai-cli/src/builtin-skills.ts#L219)
- **Blocked folders:** `findSkillDirectoryBlock` checks each target; a block is reported once. [src/builtin-skills.ts:327](../teamai-cli/src/builtin-skills.ts#L327) to [src/builtin-skills.ts:330](../teamai-cli/src/builtin-skills.ts#L330)
- **Callers:**
  - `deployBuiltinSkills`: [src/recall-toggle.ts:136](../teamai-cli/src/recall-toggle.ts#L136)
  - `pruneLegacyBuiltinSkills`: [src/recall-toggle.ts:90](../teamai-cli/src/recall-toggle.ts#L90)

## cache-cmd.ts

Role (from index): implements the `teamai import --cache-status` and `--cache-gc` options: status, and garbage collection by size and age. The options sit on the `import` command, which returns after `cacheCmd` (`src/index.ts:1695-1715`).

- **Options:** `CacheCmdOptions` (src/cache-cmd.ts:9) extends `GlobalOptions` and has `status`, `gc`, `maxBytes`, `staleDays`, `dryRun` and `json`.
- **Dispatch:** `cacheCmd` runs `runGc` when `opts.gc` is true, otherwise `runStatus`. [src/cache-cmd.ts:72](../teamai-cli/src/cache-cmd.ts#L72) to [src/cache-cmd.ts:80](../teamai-cli/src/cache-cmd.ts#L80)
- **Status:** calls `getCacheStatus()` from `utils/cache-index.js`. [src/cache-cmd.ts:82](../teamai-cli/src/cache-cmd.ts#L82) to [src/cache-cmd.ts:83](../teamai-cli/src/cache-cmd.ts#L83). The cache root is `TEAMAI_CACHE_DIR`, or `~/.teamai/cache/repos` when unset [src/utils/cache-index.ts:96-98](../teamai-cli/src/utils/cache-index.ts#L96). The index is `.cache-index.json` in that root [src/utils/cache-index.ts:13](../teamai-cli/src/utils/cache-index.ts#L13). `getCacheStatus` also writes: it drops index entries whose directory is gone and saves the index when any were dropped [src/utils/cache-index.ts:436-463](../teamai-cli/src/utils/cache-index.ts#L436).
- **GC options:** `--max-bytes` and `--stale-days` are parsed with `parseGcOption`; an unparsable value returns early without GC. [src/cache-cmd.ts:138](../teamai-cli/src/cache-cmd.ts#L138) to [src/cache-cmd.ts:150](../teamai-cli/src/cache-cmd.ts#L150). A value that is not a positive integer logs `<option> must be a positive integer; received "<value>"`, sets `process.exitCode` to 2, and returns `undefined` [src/cache-cmd.ts:52-61](../teamai-cli/src/cache-cmd.ts#L52).
- **GC run:** `gcCache(gcOpts)` with `dryRun` passed through. [src/cache-cmd.ts:152](../teamai-cli/src/cache-cmd.ts#L152) to [src/cache-cmd.ts:159](../teamai-cli/src/cache-cmd.ts#L159)
- **Callers:**
  - `cacheCmd`: [src/index.ts:1704](../teamai-cli/src/index.ts#L1704) to [src/index.ts:1705](../teamai-cli/src/index.ts#L1705)

## checkout-roles.ts

Role (from index): records the team role a workflow copy runs with in `checkout-roles.json` and applies it to that copy's config on every load.

- **File:** `getCheckoutRolesPath(config)` from `types.ts`, a map of `{ [copy real path]: role }` (module header). [src/checkout-roles.ts:2](../teamai-cli/src/checkout-roles.ts#L2) to [src/checkout-roles.ts:3](../teamai-cli/src/checkout-roles.ts#L3). Shape: `z.record` of non-empty strings. [src/checkout-roles.ts:15](../teamai-cli/src/checkout-roles.ts#L15)
- **Lock wait:** `CHECKOUT_ROLES_LOCK_WAIT = { attempts: 50, delayMs: 100 }`. [src/checkout-roles.ts:20](../teamai-cli/src/checkout-roles.ts#L20). `withFileLock` ([src/update.ts:845-873](../teamai-cli/src/update.ts#L845)) makes those 50 attempts and sleeps `delayMs` after each failed one, so a writer retries 49 times and reports `busy` after about 5 s. Writers take `<file>.lock`; readers take none. [src/checkout-roles.ts:5](../teamai-cli/src/checkout-roles.ts#L5)
- **Write:** `recordCheckoutRole` takes the lock, returns `unreadable` when the file cannot be read, and otherwise writes `{ ...live entries, [copy key]: role }` atomically with `writeJsonAtomic`. A failed write throws; it is not returned as a result. [src/checkout-roles.ts:59](../teamai-cli/src/checkout-roles.ts#L59) to [src/checkout-roles.ts:71](../teamai-cli/src/checkout-roles.ts#L71)
- **Busy lock:** returns `{ kind: 'busy', lock }` when the lock is still held after the wait. [src/checkout-roles.ts:73](../teamai-cli/src/checkout-roles.ts#L73)
- **Clear:** `clearCheckoutRole` takes no lock when there is nothing to clear. [src/checkout-roles.ts:78](../teamai-cli/src/checkout-roles.ts#L78) to [src/checkout-roles.ts:80](../teamai-cli/src/checkout-roles.ts#L80)
- **Apply on load:** `withCheckoutRole` replaces the config's `stepRole` with the copy's recorded role. [src/checkout-roles.ts:105](../teamai-cli/src/checkout-roles.ts#L105) to [src/checkout-roles.ts:106](../teamai-cli/src/checkout-roles.ts#L106)
- **Result:** `CheckoutRoleWrite` ([src/checkout-roles.ts:23-26](../teamai-cli/src/checkout-roles.ts#L23)) is `recorded`, `busy` with the lock path, or `unreadable` with the file and the error.
- **Callers:**
  - `recordCheckoutRole`: [src/workflow/place/clone.ts:681](../teamai-cli/src/workflow/place/clone.ts#L681), [src/workflow/place/role-copy.ts:358](../teamai-cli/src/workflow/place/role-copy.ts#L358)
  - `clearCheckoutRole`: [src/workflow/place/role-copy.ts:326](../teamai-cli/src/workflow/place/role-copy.ts#L326), [src/workflow/place/role-copy.ts:449](../teamai-cli/src/workflow/place/role-copy.ts#L449)
  - `withCheckoutRole`: [src/config.ts:145](../teamai-cli/src/config.ts#L145), [src/workflow/place/clone.ts:276](../teamai-cli/src/workflow/place/clone.ts#L276), [src/workflow/place/role-copy.ts:127](../teamai-cli/src/workflow/place/role-copy.ts#L127)

## claude-hook-host.ts
- `claudeHookOtherHostSkip(...)` returns the skip-guard shell text. When the hook does not use PowerShell and has no Copilot event, it returns `CURSOR_HOOK_SKIP` alone (src/claude-hook-host.ts:161-170).

Role (from index): decides whether a Claude settings hook is skipped because another host runs it, and whether it runs under PowerShell.

- **Markers:** `CURSOR_MARKER = '--tool cursor'` and `COPILOT_MARKER = '--tool copilot'`. [src/claude-hook-host.ts:24](../teamai-cli/src/claude-hook-host.ts#L24) to [src/claude-hook-host.ts:25](../teamai-cli/src/claude-hook-host.ts#L25)
- **Copilot check script:** `PROJECT_COPILOT_COPY_CHECK` is a Node one-liner run outside the CLI. It reads every `.json` file in the directory named by `argv[1]` and exits 0 when one holds a run with the key in `argv[2]`, otherwise 1. [src/claude-hook-host.ts:84](../teamai-cli/src/claude-hook-host.ts#L84) to [src/claude-hook-host.ts:95](../teamai-cli/src/claude-hook-host.ts#L95)
- **Directory read:** `copilotHooksInstalled(dir)` lists `dir` and checks `.json` names; a read error is caught. [src/claude-hook-host.ts:207](../teamai-cli/src/claude-hook-host.ts#L207) to [src/claude-hook-host.ts:211](../teamai-cli/src/claude-hook-host.ts#L211)
- **Decision entry:** `claudeHookRunsInAnotherHost(tool, env, includeGlobalCopilot, place?)`. [src/claude-hook-host.ts:265](../teamai-cli/src/claude-hook-host.ts#L265). Its skip sibling is `claudeHookOtherHostSkip`. [src/claude-hook-host.ts:161](../teamai-cli/src/claude-hook-host.ts#L161)
- **Callers:**
  - `claudeHookRunsInAnotherHost`: [src/hook-dispatch-cli.ts:494](../teamai-cli/src/hook-dispatch-cli.ts#L494) and [src/hook-dispatch-cli.ts:606](../teamai-cli/src/hook-dispatch-cli.ts#L606) (the second also passes `place`)
  - `claudeHookOtherHostSkip`: imported by `hooks.ts` [src/hooks.ts:50](../teamai-cli/src/hooks.ts#L50), re-exported there [src/hooks.ts:69](../teamai-cli/src/hooks.ts#L69), and called in `skipWhenAnotherHostLoadsClaudeSettings` [src/hooks.ts:1250](../teamai-cli/src/hooks.ts#L1250).

- `copilotRunsEntries(data)` (src/claude-hook-host.ts:34) returns, from a parsed hook file, one `[event, matcher, run]` tuple for each of `bash`, `powershell` and `command` that an entry sets; `run` is that string. Only version 1 files count, and none run under `disableAllHooks`.
- `COPILOT_RUNS_ENTRIES_SOURCE` (src/claude-hook-host.ts:76) is `copilotRunsEntries` as plain JavaScript text for the shell guard. It is a fixed string, because the bundler could rename the function's locals and change every Claude team hook command and its hash.
- `LEGACY_CLAUDE_HOOK_OTHER_HOST_SKIP` (src/claude-hook-host.ts:154) is the POSIX prefix that releases before #1498 wrote, and it is always POSIX. Keeping it recognisable lets a current pull replace the old entry instead of adding a duplicate.
- `readsClaudeSettings(tool, where)` (src/claude-hook-host.ts:247) tells whether a tool's hooks sit in a Claude Code settings file, which Cursor and Copilot also load. It reads `where.file`, or the file the hooks are written to at `where.place`.

## cli-int.ts

Role (from index): parses integer CLI options and throws a readable error for NaN, fractions or out-of-range values.

- **Parse:** `parseIntOption(name, value, min, max)` accepts a string of digits with optional surrounding whitespace, reads it with `Number`, and returns that number when it is a safe integer within `[min, max]`. So `' 8080 '` with min 1 and max 65535 returns `8080`. [src/cli-int.ts:7](../teamai-cli/src/cli-int.ts#L7) to [src/cli-int.ts:15](../teamai-cli/src/cli-int.ts#L15)
- **Failure:** throws `<name> must be an integer >= <min>` (no upper bound) or `an integer between <min> and <max>`. [src/cli-int.ts:11](../teamai-cli/src/cli-int.ts#L11) to [src/cli-int.ts:12](../teamai-cli/src/cli-int.ts#L12)
- **Callers:**
  - `parseIntOption('--port', ..., 0, 65535)`: [src/index.ts:1456](../teamai-cli/src/index.ts#L1456)
  - imported at [src/index.ts:18](../teamai-cli/src/index.ts#L18)

## cli-skill-names.ts

Role (from index): lists the CLI-owned skill names, current and legacy, that push, pull cleanup and uninstall must not treat as a member's own skill.

- **Current names:** `BUILTIN_SKILL_NAMES = new Set(['teamai'])`. [src/cli-skill-names.ts:7](../teamai-cli/src/cli-skill-names.ts#L7)
- **Legacy names:** `LEGACY_BUILTIN_SKILL_NAMES` holds `teamai-share-learnings` and `team-wiki-codebase`. [src/cli-skill-names.ts:19](../teamai-cli/src/cli-skill-names.ts#L19) to [src/cli-skill-names.ts:22](../teamai-cli/src/cli-skill-names.ts#L22). The comment says `teamai-workflow` and `teamai-import` were never packaged, so those names belong to the member. [src/cli-skill-names.ts:14](../teamai-cli/src/cli-skill-names.ts#L14) to [src/cli-skill-names.ts:17](../teamai-cli/src/cli-skill-names.ts#L17)
- **Recall-only legacy:** `LEGACY_RECALL_SKILL_NAMES = new Set(['teamai-share-learnings'])`, removed by `teamai recall disable`. [src/cli-skill-names.ts:29](../teamai-cli/src/cli-skill-names.ts#L29)
- **Check:** `isCliOwnedSkillName(name)` is a membership test over both sets. [src/cli-skill-names.ts:36](../teamai-cli/src/cli-skill-names.ts#L36) to [src/cli-skill-names.ts:37](../teamai-cli/src/cli-skill-names.ts#L37)
- **Callers:**
  - `isCliOwnedSkillName`: [src/push.ts:2390](../teamai-cli/src/push.ts#L2390)
  - `BUILTIN_SKILL_NAMES` and `LEGACY_BUILTIN_SKILL_NAMES`: [src/source.ts:1502](../teamai-cli/src/source.ts#L1502) (loop over both), [src/uninstall.ts:81](../teamai-cli/src/uninstall.ts#L81) (import)

## cli.ts

Role (from index): CLI bundle (`dist/cli.js`); loads the command table from `index.ts`, or in fleet-guardian mode runs the guardian instead.

- **Mode switch:** `FLEET_GUARDIAN_ENV` is read from the environment. [src/cli.ts:6](../teamai-cli/src/cli.ts#L6). Unset loads `./index.js`. [src/cli.ts:8](../teamai-cli/src/cli.ts#L8) to [src/cli.ts:9](../teamai-cli/src/cli.ts#L9)
- **Guardian path:** deletes the variable so a child teamai runs as itself, then runs `runFleetGuardian(guardian)` from `workflow/fleet/guardian-stop.js`. [src/cli.ts:10](../teamai-cli/src/cli.ts#L10) to [src/cli.ts:14](../teamai-cli/src/cli.ts#L14)
- **Failure:** none in this file.
- **Callers:**
  - loaded by URL from the executable: [src/bin.ts:33](../teamai-cli/src/bin.ts#L33) (`./cli.js`)

## clone.ts

Role (from index): shallow clone and fetch of a git repo, returning the HEAD SHA.

- **Cache paths:** clone targets are checked with `assertSafeRepoCachePath` before removal. `removeCachedClone` runs it, then `fs.remove`. [src/clone.ts:253](../teamai-cli/src/clone.ts#L253) to [src/clone.ts:255](../teamai-cli/src/clone.ts#L255). A failed clone removes its target. [src/clone.ts:307](../teamai-cli/src/clone.ts#L307) to [src/clone.ts:310](../teamai-cli/src/clone.ts#L310)
- **Clone target:** `shallowClone` removes whatever is at `localPath` and creates the directory before it clones ([src/clone.ts:283](../teamai-cli/src/clone.ts#L283) to [:284](../teamai-cli/src/clone.ts#L284)). A clone that exits non-zero throws `git clone failed (exit N): <stderr, token redacted>` ([src/clone.ts:310](../teamai-cli/src/clone.ts#L310)).
- **Entry points:** `shallowClone` [src/clone.ts:271](../teamai-cli/src/clone.ts#L271), `shallowFetch` [src/clone.ts:376](../teamai-cli/src/clone.ts#L376), `remoteHeadSha` [src/clone.ts:408](../teamai-cli/src/clone.ts#L408).
- **shallowFetch:** `shallowFetch(localPath, opts)` ([src/clone.ts:376](../teamai-cli/src/clone.ts#L376)) fetches a cached clone. It reads the current branch, runs `git fetch --depth=50 origin` (with the provider's token header for github, gitlab and gitcode), then `git reset --hard origin/<branch>`, and returns `{ sha }` for the new HEAD. The branch read, the fetch and the reset use `timeoutMs`, which defaults to 180 s ([src/clone.ts:380](../teamai-cli/src/clone.ts#L380)).
- **Cached-repo branch:** `remoteHeadSha` with `cachedRepoPath` reads the branch from the cached checkout. [src/clone.ts:414](../teamai-cli/src/clone.ts#L414) to [src/clone.ts:419](../teamai-cli/src/clone.ts#L419): the cached path runs `git rev-parse --abbrev-ref HEAD` in the cached checkout.
- **Failure messages:** a non-zero git exit throws `git <cmd> failed (exit N)` with the stderr token redacted. [src/clone.ts:145](../teamai-cli/src/clone.ts#L145) to [src/clone.ts:146](../teamai-cli/src/clone.ts#L146). `ls-remote` failures use the same pattern. [src/clone.ts:439](../teamai-cli/src/clone.ts#L439) to [src/clone.ts:440](../teamai-cli/src/clone.ts#L440). A ref not found throws. [src/clone.ts:468](../teamai-cli/src/clone.ts#L468). A failed clone command throws. [src/clone.ts:310](../teamai-cli/src/clone.ts#L310)
- **Callers:**
  - `src/import-repo.ts` imports `remoteHeadSha`, `shallowClone` and `shallowFetch` ([src/import-repo.ts:6](../teamai-cli/src/import-repo.ts#L6)) and calls `remoteHeadSha` ([:280](../teamai-cli/src/import-repo.ts#L280), [:286](../teamai-cli/src/import-repo.ts#L286)), `shallowClone` ([:327](../teamai-cli/src/import-repo.ts#L327)) and `shallowFetch` ([:339](../teamai-cli/src/import-repo.ts#L339)).

## coauthor-reconcile.ts

Role (from index): applies the team's co-author intent (the AI attribution trailer on commits) to each tool's config file, idempotently.

- **Tool scope:** `CURSOR_TOOLS = new Set(['cursor'])`. [src/coauthor-reconcile.ts:64](../teamai-cli/src/coauthor-reconcile.ts#L64)
- **Cursor write:** `applyCursor` (`src/coauthor-reconcile.ts:465`) sets `attribution.attributeCommitsToAgent` to `false` when the trailer is stripped (`enabled` false), and deletes that key when the trailer is kept. It drops an `attribution` object left empty, and throws when `cli-config.json` is not a JSON object (`src/coauthor-reconcile.ts:465-491`). The code comment calls the setting best-effort: a known upstream bug may make the local executor ignore it (`src/coauthor-reconcile.ts:58-62`).
- **Entry:** `reconcileCoAuthorForConfig(teamConfig, localConfig, state)`. [src/coauthor-reconcile.ts:535](../teamai-cli/src/coauthor-reconcile.ts#L535)
- **Write pass:** with no intent from the user or team, the function only settles the pre-fix shared files, then returns the changes and the managed map (`src/coauthor-reconcile.ts:553-588`). Otherwise a target whose managed record already holds the intent is skipped as `already applied` (`src/coauthor-reconcile.ts:594-597`), and a write that throws is kept as `skipped` with `failed: true` (`src/coauthor-reconcile.ts:614-616`).
- **Text removal helper:** `removeTopLevelJsonMember(source, key)` (`src/coauthor-reconcile.ts:284`, not exported) deletes one top-level member of a JSON object by text, with one adjoining comma. It returns null when the document is not an object or the key is held other than exactly once (`src/coauthor-reconcile.ts:280-283`, `:345-347`). Otherwise it returns the document text with that member and one adjoining comma removed (`src/coauthor-reconcile.ts:348-359`).
- **Types:** `CoAuthorChange` is one file's result: its `tool` and `file`, the intent `enabled` (true keeps the trailer), an `action` of `updated`, `removed` (a pre-#993 value taken out of a shared project settings file), `moved` (the same, sent to `settings.local.json`) or `skipped`, and `failed` when the write threw. [src/coauthor-reconcile.ts:79-92](../teamai-cli/src/coauthor-reconcile.ts#L79) `CoAuthorReconcileResult` holds the `changes` and the `managed` map that the caller persists as `state.coAuthorManaged`. [src/coauthor-reconcile.ts:94-98](../teamai-cli/src/coauthor-reconcile.ts#L94)
- **Codex write:** reads the file with `readFileSafe` (empty when missing), splices the attribution with `spliceCodexAttribution`, returns `false` with no write when the text is unchanged, otherwise `writeFile`. [src/coauthor-reconcile.ts:450](../teamai-cli/src/coauthor-reconcile.ts#L450) to [src/coauthor-reconcile.ts:455](../teamai-cli/src/coauthor-reconcile.ts#L455)
- **Codex splice:** `spliceCodexAttribution(source, enabled)` (`src/coauthor-reconcile.ts:414`) edits only the text before the first `[table]` header. With `enabled` false it sets the top-level `commit_attribution = ""`, replacing an existing top-level line or inserting one at the end of that region (at the end of the file when there is no table). With `enabled` true it removes that top-level line, and otherwise returns the source unchanged. Text after the first table, and a `commit_attribution` nested under a table, is never edited (`src/coauthor-reconcile.ts:414-448`).
- **Strip before a move:** `withoutPreFixAttribution` reads the file and returns `stripped`, `none` or `unreadable`. [src/coauthor-reconcile.ts:244](../teamai-cli/src/coauthor-reconcile.ts#L244) to [src/coauthor-reconcile.ts:245](../teamai-cli/src/coauthor-reconcile.ts#L245)
- **Write (JSON tools):** `writeFile(file, next.text)` after a move check. [src/coauthor-reconcile.ts:576](../teamai-cli/src/coauthor-reconcile.ts#L576) to [src/coauthor-reconcile.ts:577](../teamai-cli/src/coauthor-reconcile.ts#L577)
- **Failure:** `writeStripUnlessSet` throws when a JSON config is not a JSON object ([src/coauthor-reconcile.ts:271](../teamai-cli/src/coauthor-reconcile.ts#L271)). `applyClaude` and `applyCursor` throw the same way, with the message `left as it is` ([src/coauthor-reconcile.ts:376](../teamai-cli/src/coauthor-reconcile.ts#L376), [src/coauthor-reconcile.ts:468](../teamai-cli/src/coauthor-reconcile.ts#L468)). For these files, `reconcileCoAuthorForConfig` does not rethrow: it records the file as `skipped` with `failed: true` ([src/coauthor-reconcile.ts:579-582](../teamai-cli/src/coauthor-reconcile.ts#L579) for a pre-fix file, [src/coauthor-reconcile.ts:614-616](../teamai-cli/src/coauthor-reconcile.ts#L614) for a target).
- **Callers:**
  - `reconcileCoAuthorForConfig`: [src/pull.ts:5184](../teamai-cli/src/pull.ts#L5184) to [src/pull.ts:5186](../teamai-cli/src/pull.ts#L5186)
- **Project settings files:** `coAuthorLocalSettingsFiles` ([src/coauthor-reconcile.ts:501](../teamai-cli/src/coauthor-reconcile.ts#L501)) returns nothing outside project scope. In project scope it checks each Claude `settings.local.json` whose state record says teamai wrote the strip value (`false`). A file that is not valid JSON gives `{ kind: 'unreadable', file }`; one whose `attribution` matches the empty-trailer schema gives `{ kind: 'holds', file }` ([src/coauthor-reconcile.ts:501-527](../teamai-cli/src/coauthor-reconcile.ts#L501-L527)). A file that parses but is not a JSON object (an array, for example) also gives `{ kind: 'unreadable', file }`, since `readJsonObject` reports it as invalid (`src/utils/fs.ts:339-341`, `src/coauthor-reconcile.ts:516-518`). Pull reads the result at [src/pull.ts:5190](../teamai-cli/src/pull.ts#L5190).

## code-knowledge-recall.ts

- `queryCodeKnowledge` returns `[]` when no wiki page loads (src/code-knowledge-recall.ts:643-645).
- **Route depth:** `depth: 'route'` runs no search. It returns the first loaded page as one routing suggestion with score 10 and its first 800 characters ([src/code-knowledge-recall.ts:647](../teamai-cli/src/code-knowledge-recall.ts#L647) to [:658](../teamai-cli/src/code-knowledge-recall.ts#L658)). Only `context` (the default) and `lookup` score pages with BM25 and the graph boost.

Role (from index): BM25 recall over codebase knowledge pages with a graph-neighbour boost.

- **Scoring constants:** `BM25_B = 0.75`, `TITLE_BOOST = 3.0`, `RELATION_WEIGHT` (DEPENDS_ON 3, REFERENCES 2, MAPS_TO 2, CONTAINS 1), `ENTRY_NODE_BOOST = 8`. [src/code-knowledge-recall.ts:53](../teamai-cli/src/code-knowledge-recall.ts#L53) to [src/code-knowledge-recall.ts:56](../teamai-cli/src/code-knowledge-recall.ts#L56)
- **Navigation files:** `router.md`, `index.md`, `hot.md` are excluded in context mode. [src/code-knowledge-recall.ts:59](../teamai-cli/src/code-knowledge-recall.ts#L59)
- **Recursion cap:** `MAX_RECURSION_DEPTH = 10`. [src/code-knowledge-recall.ts:416](../teamai-cli/src/code-knowledge-recall.ts#L416)
- **Reads:** lists the evidence directory with `readdir(evidenceDir, { withFileTypes: true })` and keeps the subdirectories as project names. [src/code-knowledge-recall.ts:392](../teamai-cli/src/code-knowledge-recall.ts#L392) to [src/code-knowledge-recall.ts:394](../teamai-cli/src/code-knowledge-recall.ts#L394). A second `readdir(dir, ...)` is in the recursive page loader `loadPagesRecursive`, which reads each directory with `.catch(() => [])` and recurses to depth 10 [src/code-knowledge-recall.ts:538](../teamai-cli/src/code-knowledge-recall.ts#L538), [src/code-knowledge-recall.ts:416](../teamai-cli/src/code-knowledge-recall.ts#L416). It is called per project with `evidence/code/<project>` as its root [src/code-knowledge-recall.ts:407-410](../teamai-cli/src/code-knowledge-recall.ts#L407).
- **Entry:** `queryCodeKnowledge(query, options)`. [src/code-knowledge-recall.ts:637](../teamai-cli/src/code-knowledge-recall.ts#L637). `extractSourceDescriptions(sources, pageContent)` builds source anchors. [src/code-knowledge-recall.ts:455](../teamai-cli/src/code-knowledge-recall.ts#L455) Each source gets `{ path, desc }`. The match is the first line that contains the full source path, else a line with a `` `file: `` marker and the basename, else a line with the basename ([src/code-knowledge-recall.ts:464-487](../teamai-cli/src/code-knowledge-recall.ts#L464)). `desc` is the first non-blank line after the nearest `### ` heading at or above the match, cut to 40 characters. The result is `{ path }` alone when there is no match, no heading, or that line starts with `#`, `-` or a backtick ([src/code-knowledge-recall.ts:489-519](../teamai-cli/src/code-knowledge-recall.ts#L489)).
- **Callers:**
  - `queryCodeKnowledge`: [src/recall.ts:15](../teamai-cli/src/recall.ts#L15) (import)

- `CodeKnowledgeResult` (src/code-knowledge-recall.ts:27) is one result from `queryCodeKnowledge`: `page`, `title`, `score`, `snippet`, `kind: 'codebase'`, and optional `sources` (a SourceAnchor list) and `relatedFiles`.
- `QueryCodeKnowledgeOptions` (src/code-knowledge-recall.ts:628) holds the options for `queryCodeKnowledge`: `wikiRoot`, `limit`, `depth` (`route`, `context` or `lookup`), and `withheldCodebases`, the codebase slugs a role or project declared but did not activate (#912).

## codebase-cmd.ts

Role (from index): implements `teamai codebase` and starts deep enrichment of a project under the team repo import lock.

- **Options:** `CodebaseCmdOptions` (src/codebase-cmd.ts:19) extends `GlobalOptions` (src/types.ts:1870) with the command's own fields, among them `lint`, `fix`, `upgradeWiki`, `severity`, `json`, `output` and `project` (src/codebase-cmd.ts:19-26).
- **Entry:** `codebaseCmd(opts)` uses `process.cwd()` as the working root. [src/codebase-cmd.ts:114](../teamai-cli/src/codebase-cmd.ts#L114) to [src/codebase-cmd.ts:115](../teamai-cli/src/codebase-cmd.ts#L115)
- **Upgrade path:** `--upgrade-wiki` runs `upgradeCodebaseWiki({ cwd, dryRun, json })`; a `DetachedTeamRepoError` is logged and sets `process.exitCode = 1`. [src/codebase-cmd.ts:117](../teamai-cli/src/codebase-cmd.ts#L117) to [src/codebase-cmd.ts:125](../teamai-cli/src/codebase-cmd.ts#L125)
- **After the target:** the handler resolves the teamwiki target, then runs `--deep-enrich`, `--reconcile` or `--lint` (`src/codebase-cmd.ts:153-315`). `--status` prints the Knowledge-base baseline from `source-manifest.json` and returns (`src/codebase-cmd.ts:131-135`, `:361-412`). With none of the action flags it prints usage and returns (`src/codebase-cmd.ts:137-151`). Lint sets `process.exitCode` to 1 when its report has a high-severity issue (`src/codebase-cmd.ts:314`).
- **Lint path:** `lintTeamwiki` and `formatWikiLintReport` are loaded from `codebase-wiki-lint.js`, and `lintResourceGraphForMember` (`src/codebase-cmd.ts:349-353`) is called from the lint paths at `:303` and `:323`, and it calls `lintResourceGraph` (`src/lint-resource-graph.ts:295`) at `src/codebase-cmd.ts:352`. [src/codebase-cmd.ts:301](../teamai-cli/src/codebase-cmd.ts#L301) to [src/codebase-cmd.ts:304](../teamai-cli/src/codebase-cmd.ts#L304)
- **Lock:** `startDeepEnrich` takes `lockTeamwiki(target)` before the run. [src/codebase-cmd.ts:58](../teamai-cli/src/codebase-cmd.ts#L58), [src/codebase-cmd.ts:64](../teamai-cli/src/codebase-cmd.ts#L64). Writes in the team repo take the same lock. [src/codebase-cmd.ts:254](../teamai-cli/src/codebase-cmd.ts#L254) to [src/codebase-cmd.ts:255](../teamai-cli/src/codebase-cmd.ts#L255)
- **Run:** `startDeepEnrich` loads the `teamai-codebase-deep-enrich` default folder for its `concurrency` parameter and starts the run through `runShortcut` (imported from `workflow-commands.js`). [src/codebase-cmd.ts:59](../teamai-cli/src/codebase-cmd.ts#L59), [src/codebase-cmd.ts:63](../teamai-cli/src/codebase-cmd.ts#L63). Each component's `ask` step is capped at 600 s, as are the architecture and scenarios asks (`workflows/teamai-codebase-deep-enrich/WORKFLOW.yaml:33`, `:58`, `:88`); components run with `max_parallel` set to `concurrency`, a whole number from 1 to 20 (`src/default-folders.ts:90`)
- **Callers:**
  - `codebaseCmd`: [src/index.ts:1962](../teamai-cli/src/index.ts#L1962) to [src/index.ts:1963](../teamai-cli/src/index.ts#L1963)
  - `startDeepEnrich`: [src/codebase-cmd.ts:242](../teamai-cli/src/codebase-cmd.ts#L242) (also `hiddenDeepEnrichTarget` and `startDeepEnrich` are imported at [src/index.ts:2251](../teamai-cli/src/index.ts#L2251)); [src/index.ts:2255](../teamai-cli/src/index.ts#L2255) calls it from the hidden `deep-enrich` command, whose action starts at [src/index.ts:2250](../teamai-cli/src/index.ts#L2250).

## codebase-extract.ts

- **Callers of `checkoutName`:** `src/import-from-repo.ts:351`, which takes it with `defaultProjectSlug` for the directory slug and the checkout slug.

- `checkoutName(dir)` (src/codebase-extract.ts:636-639) is the slug `--dir` gave a checkout before its origin named it. For a checkout root with repo anchors it is the repo's name; otherwise it is the directory's own name. A directory that does not exist has no anchors, so it also gets its own name (`src/codebase-extract.ts:643-644`).

- `defaultProjectSlug(dir)` (src/codebase-extract.ts:611-616) returns the folder name when the checkout has no repo anchor. With an `origin` remote, it returns the slug that `--from-repo` gives that repo.

Role (from index): extracts code facts, source metadata and the project slug from a repository into the team wiki's evidence pages.

- **Entry:** `extractCodebase(opts)` resolves the root, the project slug (`defaultProjectSlug` when no project is given), and the source metadata, with `maxFiles` defaulting to 200. It returns false when nothing is written: an incremental run finds no changes ([src/codebase-extract.ts:863-870](../teamai-cli/src/codebase-extract.ts#L863)), or the source has no extractable files ([src/codebase-extract.ts:940-943](../teamai-cli/src/codebase-extract.ts#L940)). [src/codebase-extract.ts:807](../teamai-cli/src/codebase-extract.ts#L807) to [src/codebase-extract.ts:811](../teamai-cli/src/codebase-extract.ts#L811)
- **Slug:** `defaultProjectSlug(dir)`. [src/codebase-extract.ts:611](../teamai-cli/src/codebase-extract.ts#L611)
- **Source metadata:** `sourceRepositoryMetadata(root, repoUrl)`. [src/codebase-extract.ts:749](../teamai-cli/src/codebase-extract.ts#L749)
- **Sidecar guard:** the project manifest sidecar is `lstat`ed (ENOENT tolerated), and a symbolic link throws `Refusing to write source manifest through a symbolic link`. [src/codebase-extract.ts:820](../teamai-cli/src/codebase-extract.ts#L820) to [src/codebase-extract.ts:829](../teamai-cli/src/codebase-extract.ts#L829)
- **Facts and interfaces caches:** the incremental path loads the facts cache from `indicesDir` when `changedFiles` is set. [src/codebase-extract.ts:895](../teamai-cli/src/codebase-extract.ts#L895) to [src/codebase-extract.ts:896](../teamai-cli/src/codebase-extract.ts#L896). The interfaces cache is loaded at [src/codebase-extract.ts:984](../teamai-cli/src/codebase-extract.ts#L984). Both are saved at [src/codebase-extract.ts:1230](../teamai-cli/src/codebase-extract.ts#L1230) to [src/codebase-extract.ts:1231](../teamai-cli/src/codebase-extract.ts#L1231). `indicesDir` is `<wikiRoot>/.indices` [src/codebase-extract.ts:892](../teamai-cli/src/codebase-extract.ts#L892). The facts cache is `facts-cache.json` and the interfaces cache is `interfaces-cache.json` in that folder [src/wiki-engine/code-knowledge/code-incremental.ts:124-125](../teamai-cli/src/wiki-engine/code-knowledge/code-incremental.ts#L124). A missing, unreadable or non-array facts file loads as an empty list, and a missing or unreadable interfaces file loads as an empty inventory [src/wiki-engine/code-knowledge/code-incremental.ts:127-156](../teamai-cli/src/wiki-engine/code-knowledge/code-incremental.ts#L127).
- **Writes:** `mkdir(evidenceDir)` at [src/codebase-extract.ts:1094](../teamai-cli/src/codebase-extract.ts#L1094). The root and per-project manifests are written with `writeFile`, after `assertSafePath` for the sidecar. [src/codebase-extract.ts:1311](../teamai-cli/src/codebase-extract.ts#L1311) to [src/codebase-extract.ts:1316](../teamai-cli/src/codebase-extract.ts#L1316)
- **Callers:**
  - `extractCodebase`, `sourceRepositoryMetadata`: [src/import-codebase.ts:7](../teamai-cli/src/import-codebase.ts#L7)
  - `defaultProjectSlug`: [src/import-from-repo.ts:244](../teamai-cli/src/import-from-repo.ts#L244) (dynamic import)

## codebase-freshness.ts

Role (from index): read-only check of whether each codebase page's sources are current, stale, missing or unknown against a local git checkout.

- **Entry:** `annotateCodebaseSourceFreshness(results, wikiRoot)`. [src/codebase-freshness.ts:342](../teamai-cli/src/codebase-freshness.ts#L342)
- **Manifest probe:** `lstat(manifestPath)` distinguishes an absent manifest from a dangling symlink. [src/codebase-freshness.ts:121](../teamai-cli/src/codebase-freshness.ts#L121) to [src/codebase-freshness.ts:123](../teamai-cli/src/codebase-freshness.ts#L123)
- **Containment:** a checkout outside `wikiRoot` returns `null`. [src/codebase-freshness.ts:143](../teamai-cli/src/codebase-freshness.ts#L143) to [src/codebase-freshness.ts:144](../teamai-cli/src/codebase-freshness.ts#L144)
- **Path normalising:** `safeRelativePath` (`src/codebase-freshness.ts:37-50`) returns null, refusing the value, when it holds a NUL byte, starts with `/` or a drive letter, is empty or `.` unless `allowEmpty`, or has a `.` or `..` segment. Backslashes become slashes and empty segments are dropped, so `a//b/c/` gives `a/b/c`. Callers: `src/codebase-freshness.ts:260`, `:263`, `:291`.
- **Callers:**
  - `annotateCodebaseSourceFreshness`: [src/recall.ts:1507](../teamai-cli/src/recall.ts#L1507) (called after the `--check` early return, per the comment at [src/recall.ts:1506](../teamai-cli/src/recall.ts#L1506))

- `CodebaseFreshnessResult` (src/codebase-freshness.ts:19) is the entry a checked codebase page returns: its `entry.filename`, whether it came from a codebase (`fromCodebase`), and its `sources` anchors.

## codebase-upgrade-wiki.ts

Role (from index): migrates legacy `docs/team-codebase/repos/*.md` pages by re-importing each source repo into `teamwiki/`, and supports dry run.

- **Source folder:** `<cwd>/docs/team-codebase/repos`. [src/codebase-upgrade-wiki.ts:26](../teamai-cli/src/codebase-upgrade-wiki.ts#L26) to [src/codebase-upgrade-wiki.ts:27](../teamai-cli/src/codebase-upgrade-wiki.ts#L27)
- **Read:** `readdir(teamCodebaseDir)` and keeps `.md` names. [src/codebase-upgrade-wiki.ts:39](../teamai-cli/src/codebase-upgrade-wiki.ts#L39) to [src/codebase-upgrade-wiki.ts:40](../teamai-cli/src/codebase-upgrade-wiki.ts#L40)
- **Missing folder:** when `docs/team-codebase/repos` does not exist, the function logs that no migration is needed (with `--json`, a `nothing-to-migrate` status) and returns without an error ([src/codebase-upgrade-wiki.ts:29-37](../teamai-cli/src/codebase-upgrade-wiki.ts#L29)). A folder with no `.md` files returns the same way ([src/codebase-upgrade-wiki.ts:42-50](../teamai-cli/src/codebase-upgrade-wiki.ts#L42)).
- **Options:** `UpgradeCodebaseWikiOptions` (`src/codebase-upgrade-wiki.ts:14-18`) has `cwd`, an optional `dryRun` and an optional `json`. `upgradeCodebaseWiki` (`src/codebase-upgrade-wiki.ts:26`) takes it as its only argument.
- **Callers:**
  - `upgradeCodebaseWiki`: [src/codebase-cmd.ts:118](../teamai-cli/src/codebase-cmd.ts#L118) to [src/codebase-cmd.ts:121](../teamai-cli/src/codebase-cmd.ts#L121)

## codebase-wiki-lint.ts
- `WikiLintSeverity` is the severity set `'high' | 'medium' | 'low' | 'info'` (`src/codebase-wiki-lint.ts:17`). `WikiLintIssue` is one issue, with `severity`, `category`, `location` and `message` (`src/codebase-wiki-lint.ts:19`).
- `formatResourceGraphLine` is called from `src/codebase-cmd.ts` as well as this file.

Role (from index): lints the team wiki (issues with their severity, graph health) and formats the report.

- **Entry:** `lintTeamwiki(opts)` takes `cwd`, `wikiRoot` and `severity` ([src/codebase-wiki-lint.ts:54](../teamai-cli/src/codebase-wiki-lint.ts#L54) to [src/codebase-wiki-lint.ts:56](../teamai-cli/src/codebase-wiki-lint.ts#L56)) and returns `{ issues, summary, graphHealth }` ([src/codebase-wiki-lint.ts:244](../teamai-cli/src/codebase-wiki-lint.ts#L244)). Issues below `severity` are dropped as they are added ([src/codebase-wiki-lint.ts:65](../teamai-cli/src/codebase-wiki-lint.ts#L65) to [src/codebase-wiki-lint.ts:68](../teamai-cli/src/codebase-wiki-lint.ts#L68)). `graphHealth` is `null` when `graph-index.json` is missing or does not parse, so a JSON reader does not take it for a measured 0% ([src/codebase-wiki-lint.ts:192](../teamai-cli/src/codebase-wiki-lint.ts#L192) to [src/codebase-wiki-lint.ts:194](../teamai-cli/src/codebase-wiki-lint.ts#L194)).
- **Checks:** `graph-missing` and `graph-corrupt` (high) for `.indices/graph-index.json` ([src/codebase-wiki-lint.ts:71](../teamai-cli/src/codebase-wiki-lint.ts#L71) to [src/codebase-wiki-lint.ts:94](../teamai-cli/src/codebase-wiki-lint.ts#L94)); `evidence-missing` (high), `evidence-empty` (medium), `stat-failed` and `missing-index` (low) for `evidence/code` ([src/codebase-wiki-lint.ts:96](../teamai-cli/src/codebase-wiki-lint.ts#L96) to [src/codebase-wiki-lint.ts:141](../teamai-cli/src/codebase-wiki-lint.ts#L141)); `nav-missing` (low) for `router.md`, `index.md` and `hot.md` ([src/codebase-wiki-lint.ts:143](../teamai-cli/src/codebase-wiki-lint.ts#L143) to [src/codebase-wiki-lint.ts:153](../teamai-cli/src/codebase-wiki-lint.ts#L153)); `manifest-missing` (low), `stale-manifest` (medium) and `manifest-corrupt` (low) for `source-manifest.json` ([src/codebase-wiki-lint.ts:155](../teamai-cli/src/codebase-wiki-lint.ts#L155) to [src/codebase-wiki-lint.ts:190](../teamai-cli/src/codebase-wiki-lint.ts#L190)); and, only when the graph parsed, `low-connectivity` (medium, under 30%) and `no-edges` (high, more than 10 nodes and no edges) ([src/codebase-wiki-lint.ts:217](../teamai-cli/src/codebase-wiki-lint.ts#L217) to [src/codebase-wiki-lint.ts:233](../teamai-cli/src/codebase-wiki-lint.ts#L233))
- **Reads:** `readdir(evidenceDir)` lists projects, and `readdir(projectDir)` lists each project's files. [src/codebase-wiki-lint.ts:107](../teamai-cli/src/codebase-wiki-lint.ts#L107), [src/codebase-wiki-lint.ts:130](../teamai-cli/src/codebase-wiki-lint.ts#L130)
- **Formatter:** `formatWikiLintReport(report)`. [src/codebase-wiki-lint.ts:247](../teamai-cli/src/codebase-wiki-lint.ts#L247)
- **Layout:** issues are grouped by category, each group headed `[category] (count)`, with one line per issue tagged with its severity, then a total per severity ([src/codebase-wiki-lint.ts:265](../teamai-cli/src/codebase-wiki-lint.ts#L265) to [src/codebase-wiki-lint.ts:290](../teamai-cli/src/codebase-wiki-lint.ts#L290)). The graph line reads `graph: not checked` when the graph was not read ([src/codebase-wiki-lint.ts:253](../teamai-cli/src/codebase-wiki-lint.ts#L253) to [src/codebase-wiki-lint.ts:254](../teamai-cli/src/codebase-wiki-lint.ts#L254)). A resource line is appended when `resourceGraph` is set ([src/codebase-wiki-lint.ts:292](../teamai-cli/src/codebase-wiki-lint.ts#L292) to [src/codebase-wiki-lint.ts:294](../teamai-cli/src/codebase-wiki-lint.ts#L294)).
- **Writes:** none in this file.
- **Callers:**
  - `lintTeamwiki`, `formatWikiLintReport`: [src/codebase-cmd.ts:301](../teamai-cli/src/codebase-cmd.ts#L301) to [src/codebase-cmd.ts:304](../teamai-cli/src/codebase-cmd.ts#L304); report printed at [src/codebase-cmd.ts:311](../teamai-cli/src/codebase-cmd.ts#L311)

## codebase.ts

Role (from index): gathers repository context for the AI narrative under size caps.

- **Caps:** `FILE_TREE_MAX_CHARS = 5000`, `DOC_MAX_CHARS = 2000`, `DOCS_MAX_FILES = 3`, `GIT_LOG_MAX_COUNT = 20`, `META_MAX_CHARS = 2500`. [src/codebase.ts:10](../teamai-cli/src/codebase.ts#L10) to [src/codebase.ts:22](../teamai-cli/src/codebase.ts#L22)
- **Entry:** `gatherRepoContext(repoPath)`. [src/codebase.ts:33](../teamai-cli/src/codebase.ts#L33)
- **Reads:** `package.json` when it exists ([src/codebase.ts:76](../teamai-cli/src/codebase.ts#L76)), and the docs folder when it exists ([src/codebase.ts:127](../teamai-cli/src/codebase.ts#L127)). The types file and the file-tree command (a shell `find` with `__pycache__` excluded) are at [src/codebase.ts:56](../teamai-cli/src/codebase.ts#L56) and [src/codebase.ts:106](../teamai-cli/src/codebase.ts#L106).
- **Callers:**
  - `gatherRepoContext`: [src/import-from-repo.ts:231](../teamai-cli/src/import-from-repo.ts#L231) to [src/import-from-repo.ts:234](../teamai-cli/src/import-from-repo.ts#L234)

## codebuddy-team-hooks.ts

Role (from index): renders and parses CodeBuddy project-scoped team hook commands on Windows, carrying the project gate in base64url arguments.

- **Gate encoding:** `encodeCodebuddyProjectGate(root, children)` encodes path data as one shell-safe argument (base64url). [src/codebuddy-team-hooks.ts:21](../teamai-cli/src/codebuddy-team-hooks.ts#L21) to [src/codebuddy-team-hooks.ts:22](../teamai-cli/src/codebuddy-team-hooks.ts#L22)
- **Command shape:** `CODEBUDDY_TEAM_GATE_RE` is the literal command shape teamai writes for a CodeBuddy Windows gate (hook id, gate, command, optional timeout). [src/codebuddy-team-hooks.ts:37](../teamai-cli/src/codebuddy-team-hooks.ts#L37) to [src/codebuddy-team-hooks.ts:38](../teamai-cli/src/codebuddy-team-hooks.ts#L38)
- **Run:** `runCodebuddyTeamHook(encodedGate, ...)` returns 1 and writes `teamai: invalid CodeBuddy project hook gate` to stderr when the gate does not decode. It does nothing and returns 0 when the cwd is outside the gate's project root, and also when it is inside one of the gate's child scopes (`gate.children`). Otherwise it runs the payload, forwards its stdout, stderr and exit status unchanged, and returns 1 on timeout. [src/codebuddy-team-hooks.ts:159](../teamai-cli/src/codebuddy-team-hooks.ts#L159) to [src/codebuddy-team-hooks.ts:191](../teamai-cli/src/codebuddy-team-hooks.ts#L191)
- **Payload:** `readHookPayload` (src/codebuddy-team-hooks.ts:118-145, not exported) reads the host's stdin for `runCodebuddyTeamHook`. A TTY stdin gives an empty payload at once. Otherwise the read ends when stdin closes or after 1 s (the timer at :134). At 1 s stdin is destroyed, and the bytes received so far are passed on as the command's stdin (:142-144, :181).
- **Shells:** the gate and command arguments are base64url, so they hold only letters, digits, `-` and `_`. The file header says the CodeBuddy IDE runs the shared entry through cmd.exe and the CLI through Git Bash (src/codebuddy-team-hooks.ts:4-5). The comment on `getCodebuddyTeamHookDispatchCommand` says cmd.exe and Bash both pass these arguments through without interpreting them ([src/builtin-hooks.ts:354-356](../teamai-cli/src/builtin-hooks.ts#L354)), so the code alone does not settle whether the command runs on a given Windows machine.
- **Gate decoding:** `decodeCodebuddyProjectGate(value)` (src/codebuddy-team-hooks.ts:27-35) returns the `{ root, children }` gate that `CodebuddyProjectGate` (:19) describes, when the argument is base64url-encoded JSON with a string `root` and an array of strings `children`. Any other input, whether not base64url-encoded JSON or JSON that does not match the schema, returns `null`.
- **Parsing:** `parseCodebuddyTeamGate(command)` (src/codebuddy-team-hooks.ts:50-72) returns a `RenderedCodebuddyTeamGate` (:40-47: `event`, `id`, `gate`, `encodedGate`, `encodedCommand` and an optional `timeout`) for a complete teamai-rendered CodeBuddy dispatcher command. It returns `null` for any other command, for an undecodable gate, and for a timeout that is not a positive finite number.
- **Helpers:** `codebuddyTeamHookPayload(command)` (src/codebuddy-team-hooks.ts:75-79) returns the decoded team command of a rendered command, or `null`. `regateCodebuddyTeamHookCommand(command, root, children)` (:82-92) swaps the gate argument for one that encodes the given root and children, and returns `null` for a command that is not rendered. `isCodebuddyTeamGateForProject(command, root)` (:111-115) tells whether a rendered command's gate root is `root`, so callers rewrite only the entries their project owns. Its caller outside the file is [src/hooks.ts:1220](../teamai-cli/src/hooks.ts#L1220).
- **Invalid gate:** an undecodable gate writes `teamai: invalid CodeBuddy project hook gate` to stderr and returns 1 (src/codebuddy-team-hooks.ts:159-163).
- **Callers:**
  - `runCodebuddyTeamHook`: [src/index.ts:1517](../teamai-cli/src/index.ts#L1517) to [src/index.ts:1518](../teamai-cli/src/index.ts#L1518)
  - `encodeCodebuddyProjectGate`: [src/hooks.ts:2021](../teamai-cli/src/hooks.ts#L2021) to [src/hooks.ts:2022](../teamai-cli/src/hooks.ts#L2022) (Windows and dual-runner branch)

## codex-project-trust.ts

Role (from index): read-only verdict on whether Codex trusts a project, for resources Codex reads only in trusted projects.

- **Config read:** `codexProjectTrust(gate)` returns `untrusted` when the Codex config file does not exist, and `unreadable` when `readFileSafe` returns `null`. [src/codex-project-trust.ts:38](../teamai-cli/src/codex-project-trust.ts#L38) to [src/codex-project-trust.ts:41](../teamai-cli/src/codex-project-trust.ts#L41)
- **Directories checked:** the checkout's real path, the workspace root and the main checkout, from `resolveAnchors`. [src/codex-project-trust.ts:31](../teamai-cli/src/codex-project-trust.ts#L31) to [src/codex-project-trust.ts:36](../teamai-cli/src/codex-project-trust.ts#L36)
- **Fix text:** `codexTrustFix(trust, gate, cause)` builds the manual fix sentence. [src/codex-project-trust.ts:64](../teamai-cli/src/codex-project-trust.ts#L64) to [src/codex-project-trust.ts:65](../teamai-cli/src/codex-project-trust.ts#L65)
- **Callers:**
  - `codexProjectTrust`: [src/read-gates.ts:78](../teamai-cli/src/read-gates.ts#L78)

## codex-team-hooks.ts

- Names not described above: `CodexTeamHook`, one team hook a project runs through the dispatcher, as pull resolved it (`src/codex-team-hooks.ts:33`); `isCodexTeamHookDispatcher(command)`, whether a Codex hook command is a team-hook dispatcher entry's (`:89`); `codexDispatcherProjects()`, every key the dispatcher index holds a record under (`:108`); `codexDispatcherCheckouts(project)`, the hooks each checkout of the project registered, or undefined for a record that holds one set for the whole project (`:113`).

Role (from index): runs Codex team hooks through a machine-wide dispatcher index when a project's `hooks.json` holds entries teamai does not own.

- **Validation:** `DISPATCHABLE_EVENT = /^[A-Za-z]+$/` and `DISPATCHER_COMMAND`, which matches `teamai hook-dispatch <event> --tool codex --team-hooks`. [src/codex-team-hooks.ts:83](../teamai-cli/src/codex-team-hooks.ts#L83) to [src/codex-team-hooks.ts:86](../teamai-cli/src/codex-team-hooks.ts#L86)
- **Lock:** `setCodexDispatcherHooks` updates the index under `<file>.lock`. It waits up to 3 seconds (`deadline = Date.now() + 3_000`), then returns `false`. [src/codex-team-hooks.ts:143](../teamai-cli/src/codex-team-hooks.ts#L143) to [src/codex-team-hooks.ts:148](../teamai-cli/src/codex-team-hooks.ts#L148). The lock is released in `finally`. [src/codex-team-hooks.ts:187](../teamai-cli/src/codex-team-hooks.ts#L187) to [src/codex-team-hooks.ts:188](../teamai-cli/src/codex-team-hooks.ts#L188)
- **Clear:** when no projects remain in the index, the index file is removed with `fs.promises.rm`; otherwise it is rewritten with `writeJsonAtomic`. [src/codex-team-hooks.ts:181](../teamai-cli/src/codex-team-hooks.ts#L181) to [src/codex-team-hooks.ts:183](../teamai-cli/src/codex-team-hooks.ts#L183)
- **Read:** `dispatchedCodexHooks(project, checkout?)` returns the team hooks the dispatcher runs for the project, or for one checkout. It returns `undefined` when the index holds no hooks for it, and `runsFromCodexDispatcher` is then false. [src/codex-team-hooks.ts:118](../teamai-cli/src/codex-team-hooks.ts#L118) to [src/codex-team-hooks.ts:125](../teamai-cli/src/codex-team-hooks.ts#L125)
- **Reconcile:** `reconcileCodexDispatchers` writes one dispatcher group per event that any recorded project has team hooks for, with the largest hook timeout (600 seconds by default, 1 for `SessionEnd`). It skips projects whose directory is gone, and writes nothing when no event needs a group and the file is missing. [src/codex-team-hooks.ts:193](../teamai-cli/src/codex-team-hooks.ts#L193) to [src/codex-team-hooks.ts:218](../teamai-cli/src/codex-team-hooks.ts#L218)
- **Entry:** `runCodexDispatcher(event)`. [src/codex-team-hooks.ts:300](../teamai-cli/src/codex-team-hooks.ts#L300)
- **Callers:**
  - `runCodexDispatcher`: [src/index.ts:1499](../teamai-cli/src/index.ts#L1499) to [src/index.ts:1500](../teamai-cli/src/index.ts#L1500)
  - `reconcileCodexDispatchers`: [src/hooks.ts:1629](../teamai-cli/src/hooks.ts#L1629) (in `stopCodexTeamHookDispatch`, passes `homeFile` and `codexTrustPolicy(localConfig)`); [src/hooks.ts:1818](../teamai-cli/src/hooks.ts#L1818) (passes `placement.homeFile` and `opts.codexTrust`); [src/hooks.ts:5421](../teamai-cli/src/hooks.ts#L5421) (in `reconcileTeamHooksForConfig`, passes `codexHome` and `codexTrust`).

## codex-trust.ts

- `trustCodexProject` (src/codex-trust.ts:503) reads the Codex projects table through the app server's `config/read`, parsed by `ProjectsReadSchema`. A response it cannot parse throws, and `ensureProjectTrusted` does not catch it (src/codex-trust.ts:484-487).

- `oldestCodexBuildVersion` returns the lowest semver among the Codex builds, and null when any build's version is unknown or there is none (src/codex-trust.ts:184-194). The hook form is gated on this floor.

- `probedVersions` (src/codex-trust.ts:165) is a process-wide map from a build's identity to its `--version` promise. `codexVersionOf` (src/codex-trust.ts:168-177) fills it, so each build is probed once per process.

- `pickCodexBuild` (src/codex-trust.ts:216-231) is the selection behind `resolveCodexBuild` (src/codex-trust.ts:207-214). A lone candidate is used without a probe. Otherwise every candidate is probed and the newest by semver wins; a build with no readable version ranks last, and a tie keeps candidate order. The result is memoized until the candidate identities change.

Role (from index): grants Codex trust to the hooks and project teamai writes, and reads the trust state back.

- **Timeout:** `REQUEST_TIMEOUT_MS = 10_000`. [src/codex-trust.ts:87](../teamai-cli/src/codex-trust.ts#L87)
- **Throwaway home:** `probeCodexVersion` runs `codex --version` under a temporary `CODEX_HOME` created with `mkdtemp`, removed in `finally`. [src/codex-trust.ts:150](../teamai-cli/src/codex-trust.ts#L150) to [src/codex-trust.ts:161](../teamai-cli/src/codex-trust.ts#L161)
- **Writes through the app server:** `config/batchWrite` failures throw `AppServerError` with the key path and status. [src/codex-trust.ts:474](../teamai-cli/src/codex-trust.ts#L474) to [src/codex-trust.ts:475](../teamai-cli/src/codex-trust.ts#L475)
- **Entries:** `trustCodexHooks` [src/codex-trust.ts:586](../teamai-cli/src/codex-trust.ts#L586), `trustCodexProject` [src/codex-trust.ts:503](../teamai-cli/src/codex-trust.ts#L503), `readCodexHookTrust` [src/codex-trust.ts:714](../teamai-cli/src/codex-trust.ts#L714). `trustCodexProject` asks the Codex app server to trust the project and returns `trusted` or `project-untrusted` [src/codex-trust.ts:503-512](../teamai-cli/src/codex-trust.ts#L503). `trustCodexHooks` lists the hooks the server loaded, compares Codex builds, and returns `failed` with a reason when a requested hook is not loaded [src/codex-trust.ts:586-601](../teamai-cli/src/codex-trust.ts#L586). `readCodexHookTrust` is read-only: it lists the hooks and returns each requested hook whose trust status is not `trusted` [src/codex-trust.ts:714-731](../teamai-cli/src/codex-trust.ts#L714).
- **Callers:**
  - `trustCodexHooks`: [src/hooks.ts:4835](../teamai-cli/src/hooks.ts#L4835) to [src/hooks.ts:4836](../teamai-cli/src/hooks.ts#L4836)
  - `readCodexHookTrust`: [src/hooks.ts:5089](../teamai-cli/src/hooks.ts#L5089), called from `readCodexHookTrustForScope` (src/hooks.ts:5079-5089)

## command-shell.ts

Role (from index): chooses the shell that runs team commands.

- **Windows rule:** on Windows, the shell is Git Bash found by install path, cached in `gitBash`. [src/command-shell.ts:4](../teamai-cli/src/command-shell.ts#L4), [src/command-shell.ts:12](../teamai-cli/src/command-shell.ts#L12) to [src/command-shell.ts:16](../teamai-cli/src/command-shell.ts#L16)
- **Fallback:** when Git Bash is not found, a warning is logged once and the platform shell (`shell: true`) is used. [src/command-shell.ts:18](../teamai-cli/src/command-shell.ts#L18) to [src/command-shell.ts:22](../teamai-cli/src/command-shell.ts#L22)
- **Non-Windows:** `{ shell: true, env }`. [src/command-shell.ts:13](../teamai-cli/src/command-shell.ts#L13)
- **Callers:**
  - `commandShell`: [src/workflow/place/setup.ts:169](../teamai-cli/src/workflow/place/setup.ts#L169)

## config.ts

Role (from index): loads and saves local and team configuration, member settings, the legacy role migration and the team agent language.

- **Team config read:** `loadTeamConfig(repoPath, member)` reads `<repoPath>/teamai.yaml`. [src/config.ts:309](../teamai-cli/src/config.ts#L309) to [src/config.ts:310](../teamai-cli/src/config.ts#L310)
- **Ephemeral config:** `loadLocalConfig` checks `EPHEMERAL_CONFIG_ENV` first. [src/config.ts:708](../teamai-cli/src/config.ts#L708) to [src/config.ts:709](../teamai-cli/src/config.ts#L709)
- **Legacy role migration:** `resolveLegacyRole(config)` (src/config.ts:86) returns the config unchanged when an assignment is set (src/config.ts:90-92). Otherwise it loads the repo's roles manifest. A missing manifest returns the config unchanged (src/config.ts:105). Any other read error logs `Legacy role migration skipped` and returns the config with `roleUnresolved: true` (src/config.ts:106-108). With no `hai` role in the manifest, the config is returned unchanged (src/config.ts:113-115). When there is a `hai` role, the result sets `primaryRole: 'hai'`, `additionalRoles` to the existing list or `[]`, and `resourceProfileVersion` to the manifest version (src/config.ts:117-122). It does not write anything.
- **Writes:** the legacy-role migration writes the migrated config atomically. [src/config.ts:79](../teamai-cli/src/config.ts#L79). The user-scope config is written at [src/config.ts:782](../teamai-cli/src/config.ts#L782) to [src/config.ts:784](../teamai-cli/src/config.ts#L784). Project and local configs go through `writeLocalConfig`. [src/config.ts:788](../teamai-cli/src/config.ts#L788) to [src/config.ts:789](../teamai-cli/src/config.ts#L789)
- **Guard:** saving throws when a member setting would be dropped without being marked as written. The config file is left unchanged. [src/config.ts:632](../teamai-cli/src/config.ts#L632) to [src/config.ts:635](../teamai-cli/src/config.ts#L635)
- **Other exports:** `markMemberSettingsWritten(config, written)` ([src/config.ts:640](../teamai-cli/src/config.ts#L640)) marks settings a command wrote deliberately, so a later save keeps them even when they equal a machine value. `loadState()` ([src/config.ts:803](../teamai-cli/src/config.ts#L803)) reads `~/.teamai/state.json` and returns the schema default when the file gives nothing to parse. `saveState(state)` ([src/config.ts:814](../teamai-cli/src/config.ts#L814)) writes it atomically, since a torn write would drop the pull and push bases. `hasUserScopeInstall()` ([src/config.ts:679](../teamai-cli/src/config.ts#L679)) is true when `~/.teamai/config.yaml` holds a user-scope install; a file that cannot be read or parsed counts as one. `isUninitialized(cwd?)` ([src/config.ts:862](../teamai-cli/src/config.ts#L862)) is true only when the dry-run auto-detect for `cwd` throws `NotInitializedError`. `TeamaiInit` ([src/config.ts:837](../teamai-cli/src/config.ts#L837)) is the `{ localConfig, teamConfig }` pair the init checks return. `resolveDataHomeForScope(scope, projectRoot?)` ([src/config.ts:1100](../teamai-cli/src/config.ts#L1100)) returns `~/.teamai` for user scope, else the detected project config's data home, else `<projectRoot>/.teamai`. `UnreadableConfigSink` ([src/config.ts:1179](../teamai-cli/src/config.ts#L1179)) is the callback `detectProjectConfig` calls for a project config that exists but cannot be used.
- **`loadMemberSettings(configPath)`** ([src/config.ts:497](../teamai-cli/src/config.ts#L497)) returns `{}` for an empty file and for a file that is not valid YAML.
- **`detectProjectConfig(cwd?, onUnreadable?, options?)`** ([src/config.ts:1181](../teamai-cli/src/config.ts#L1181)) returns the project config for `cwd` (default `process.cwd()`) with its legacy role resolved, or `null`. An `EPHEMERAL_CONFIG_ENV` config is read first. Otherwise, with git anchors resolved, the partition config wins over the workspace's `.teamai/` ([src/config.ts:1213-1237](../teamai-cli/src/config.ts#L1213)). In a git repository that cannot be read, only `<cwd>/.teamai` is read, so no other workspace is inherited ([src/config.ts:1240-1241](../teamai-cli/src/config.ts#L1240)). Outside git, the nearest `.teamai/` up the tree is read ([src/config.ts:1245-1256](../teamai-cli/src/config.ts#L1245)).
- **Failures:**
  - `throwMissingOrInvalid` throws `NotInitializedError` when no install is held. [src/config.ts:893](../teamai-cli/src/config.ts#L893) to [src/config.ts:895](../teamai-cli/src/config.ts#L895). Otherwise it throws `The teamai config at <path> could not be read: <why>`. [src/config.ts:904](../teamai-cli/src/config.ts#L904)
  - A missing team config throws `TeamConfigNotFoundError`. [src/config.ts:916](../teamai-cli/src/config.ts#L916) to [src/config.ts:917](../teamai-cli/src/config.ts#L917). An unreadable one throws. [src/config.ts:926](../teamai-cli/src/config.ts#L926)
  - An unreadable project config throws `UnreadableProjectConfigError`. [src/config.ts:1542](../teamai-cli/src/config.ts#L1542)
- **Constants:** `BROKEN_CONFIG_ADVICE` is at [src/config.ts:840](../teamai-cli/src/config.ts#L840). `MEMBER_SETTING_KEYS` is at [src/config.ts:376](../teamai-cli/src/config.ts#L376).
- **Callers:**
  - `loadLocalConfig`, `loadTeamConfig`: [src/doctor.ts:791](../teamai-cli/src/doctor.ts#L791) (`loadLocalConfig`); `source.ts:7` imports both loaders, and `init.ts:8` imports `loadTeamConfig` [src/source.ts:7](../teamai-cli/src/source.ts#L7), [src/init.ts:8](../teamai-cli/src/init.ts#L8)

## contribute-check.ts

Role (from index): Stop-hook check that decides whether to show a friction reminder to contribute a learning.

- **Constants:** `STALE_SESSION_MS` is 24 hours at [src/contribute-check.ts:199](../teamai-cli/src/contribute-check.ts#L199). `REMINDER_RECORD_DAYS = 30` at [src/contribute-check.ts:205](../teamai-cli/src/contribute-check.ts#L205), and `SWEPT_RECORD_MS` derives from it at [src/contribute-check.ts:206](../teamai-cli/src/contribute-check.ts#L206). `MAX_CONTRIBUTE_PROMPT_SUMMARY_CHARS = 160` at [src/contribute-check.ts:80](../teamai-cli/src/contribute-check.ts#L80).
- **Sweep:** lists the state folder and unlinks each file that is not the current session (the "skip current" guard, [src/contribute-check.ts:263](../teamai-cli/src/contribute-check.ts#L263)) and whose mtime is over 24 hours old ([src/contribute-check.ts:269](../teamai-cli/src/contribute-check.ts#L269)). A state file that parses leaves a swept record written at the sweep, so the record's 30 days start then ([src/contribute-check.ts:270-283](../teamai-cli/src/contribute-check.ts#L270)); every such file is unlinked ([src/contribute-check.ts:286](../teamai-cli/src/contribute-check.ts#L286)). The swept folder is pruned by mtime older than 30 days ([src/contribute-check.ts:293](../teamai-cli/src/contribute-check.ts#L293) to [src/contribute-check.ts:297](../teamai-cli/src/contribute-check.ts#L297)). So a record is removed at least 30 days after its state file goes stale (24 hours after its last write), with no fixed upper bound: the sweep runs only when a session writes its contribute state ([src/contribute-check.ts:193](../teamai-cli/src/contribute-check.ts#L193)). The folders are `~/.teamai/sessions` (the state folder that holds the `.json` files it sweeps) [src/types.ts:2009-2011](../teamai-cli/src/types.ts#L2009) and `sessions/swept` beneath it [src/contribute-check.ts:212-214](../teamai-cli/src/contribute-check.ts#L212).
- **Score:** `computeSmartScore(params, events, friction?)`. [src/contribute-check.ts:358](../teamai-cli/src/contribute-check.ts#L358)
- **Pending hint:** `takePendingHint(sessionId)` reads the contribute state and drops a stale nudge. [src/contribute-check.ts:826](../teamai-cli/src/contribute-check.ts#L826) to [src/contribute-check.ts:829](../teamai-cli/src/contribute-check.ts#L829)
- **Session id:** `sanitizeSessionId` ([src/contribute-check.ts:76-78](../teamai-cli/src/contribute-check.ts#L76)) replaces every character outside `[a-zA-Z0-9._-]` with `_`. It names the state file ([src/contribute-check.ts:115](../teamai-cli/src/contribute-check.ts#L115)) and gives the sweep its current-session basename ([src/contribute-check.ts:256](../teamai-cli/src/contribute-check.ts#L256)). `src/recall-quality.ts:39-41` and `src/pkg/pkg-hint.ts:125-127` keep private copies with the same regex.
- **State read:** `readContributeState(sessionId)` ([src/contribute-check.ts:146-155](../teamai-cli/src/contribute-check.ts#L146)) returns the state file's contents when it parses. With no state file, it reads the session's swept record and merges it over the default. With neither, it returns `defaultState()`, which is `{ contributed: false }` ([src/contribute-check.ts:136-140](../teamai-cli/src/contribute-check.ts#L136)). It does not throw: any error in the read ends in the outer `catch`, which returns `defaultState()` too ([src/contribute-check.ts:174-175](../teamai-cli/src/contribute-check.ts#L174)).
- **Offer facts:** `readOfferFacts(file, schema)` ([src/contribute-check.ts:228-239](../teamai-cli/src/contribute-check.ts#L228)) returns `undefined` when the file is missing or unreadable or fails the schema. Otherwise it returns `hinted` and `contributed` as booleans, and `offered` when the file has one. `readContributeState` reads the swept record through it ([src/contribute-check.ts:152](../teamai-cli/src/contribute-check.ts#L152)).
- **Sweep call:** `cleanupStaleSessions(dir, currentSessionId)` ([src/contribute-check.ts:252](../teamai-cli/src/contribute-check.ts#L252)) runs after every state write, from `writeContributeState` ([src/contribute-check.ts:193](../teamai-cli/src/contribute-check.ts#L193)).
- **Reminder decisions:** `readReminderDecisions()` ([src/contribute-check.ts:309](../teamai-cli/src/contribute-check.ts#L309)) maps each sanitized session id to whether its friction reminder fired, from the live state files and the swept records. Its only caller is [src/dashboard/scorers.ts:361](../teamai-cli/src/dashboard/scorers.ts#L361).
- **Friction params:** `FrictionReminderParams` ([src/contribute-check.ts:329](../teamai-cli/src/contribute-check.ts#L329)) is the parameter set of the `teamai-friction-reminder` hook folder. `computeSmartScore` ([src/contribute-check.ts:358](../teamai-cli/src/contribute-check.ts#L358)) and `applyPhase2Adjustments` take it.
- **Git commit check:** `hasGitCommitInSession(cwd, sessionStartIso)` ([src/contribute-check.ts:405-421](../teamai-cli/src/contribute-check.ts#L405)) is true when `git log --after` the session start, run in `cwd` with a 3-second timeout, lists a commit. A timestamp that is not `YYYY-MM-DDTHH:MM:SS`, with an optional fraction and an optional `Z` or `±HH:MM` offset, gives false before git runs (`src/contribute-check.ts:406-408`), and so does any git error (`src/contribute-check.ts:418-420`). The 3-second timeout (`src/contribute-check.ts:414`) is the only time bound the code sets on the call.
- **Phase 2:** `applyPhase2Adjustments` ([src/contribute-check.ts:427-461](../teamai-cli/src/contribute-check.ts#L427)) adds `knowledge_gap_bonus` when recall ran and missed every time, or `low_quality_bonus` when its top score is below the threshold and it hit something. It takes off the git-commit downweight when a commit was made and recall hit at least once. It returns `{ score, isKnowledgeGap, hasGitCommit }`, with the score floored at 0.
- **Debounce (Layer 1):** `contributeCheckForSession` (src/contribute-check.ts:680-692) returns no hint without reading `events.jsonl` when the state's last evaluation is under `CONTRIBUTE_FASTPATH_TTL_MS` (5 minutes, src/types.ts:2644) and the tool count is below the friction reminder's `min_tools`. Nothing in the code sets how often the Stop hook fires, so how often the debounce skips depends on the live session.
- **Callers:**
  - `contributeCheckForSession`: [src/hook-handlers.ts:703](../teamai-cli/src/hook-handlers.ts#L703) to [src/hook-handlers.ts:704](../teamai-cli/src/hook-handlers.ts#L704)
  - `takePendingHint`: [src/hook-handlers.ts:749](../teamai-cli/src/hook-handlers.ts#L749) to [src/hook-handlers.ts:750](../teamai-cli/src/hook-handlers.ts#L750)

## contribute.ts

Role (from index): writes a learning into the team repo's learnings subdirectory for `teamai contribute`.
- `KEPT_UNTIL_CHECKOUT_SETTLED` is also used by `src/import-from-mr.ts` (src/contribute.ts:124).
- `KEPT_FOR_ITS_INSTALL` is the text for a learning that stays in this install's queue: "It stays on this machine: in the queue, or where `teamai init` set that install's queue aside." (src/contribute.ts:120-121).

- **Namespace guard:** `resolveLearningsSubdir(localConfig)` uses the single active learnings namespace as the subdirectory, or none. [src/contribute.ts:45](../teamai-cli/src/contribute.ts#L45) to [src/contribute.ts:47](../teamai-cli/src/contribute.ts#L47). A namespace with a path separator or `..` throws `Invalid learnings namespace`. [src/contribute.ts:52](../teamai-cli/src/contribute.ts#L52) to [src/contribute.ts:53](../teamai-cli/src/contribute.ts#L53)
- **Filename:** `generateFilename(title?)` slugs the title, defaulting to `session-notes`. [src/contribute.ts:136](../teamai-cli/src/contribute.ts#L136) to [src/contribute.ts:137](../teamai-cli/src/contribute.ts#L137). Used by the write path at [src/contribute.ts:400](../teamai-cli/src/contribute.ts#L400).
- **Session attribution:** `ownSessionRun` reads `sessionRun(process.env)` and `markedAttempt(process.env)`. [src/contribute.ts:206](../teamai-cli/src/contribute.ts#L206) to [src/contribute.ts:208](../teamai-cli/src/contribute.ts#L208)
- **Related-link check:** a `related:` target counts as existing when it exists under the learning roots or the repo root. [src/contribute.ts:299](../teamai-cli/src/contribute.ts#L299) to [src/contribute.ts:301](../teamai-cli/src/contribute.ts#L301)
- **Callers:**
  - `resolveLearningsSubdir`: [src/import-from-mr.ts:253](../teamai-cli/src/import-from-mr.ts#L253)
  - `generateFilename`: `src/import-from-mr.ts:259` and `src/utils/learnings-publish.ts:295`. `generateFilename`, `resolveLearningsSubdir`: [src/utils/learnings-publish.ts:282](../teamai-cli/src/utils/learnings-publish.ts#L282) (dynamic import)

## copilot-hook-claim.ts

- Claims are kept under `<teamai home>/copilot-hook-claims` (`CLAIMS_DIR`, src/copilot-hook-claim.ts:21).

Role (from index): lets only the first of several loaded copies of a built-in Copilot hook run each event; the others exit.

- **Claims folder:** `<teamai home>/copilot-hook-claims/<day>/<key>`. [src/copilot-hook-claim.ts:21](../teamai-cli/src/copilot-hook-claim.ts#L21), [src/copilot-hook-claim.ts:64](../teamai-cli/src/copilot-hook-claim.ts#L64)
- **Retention:** `KEEP_DAYS = 2`. Day folders older than the cutoff are removed, except the current day. [src/copilot-hook-claim.ts:24](../teamai-cli/src/copilot-hook-claim.ts#L24), [src/copilot-hook-claim.ts:47](../teamai-cli/src/copilot-hook-claim.ts#L47) to [src/copilot-hook-claim.ts:53](../teamai-cli/src/copilot-hook-claim.ts#L53). Errors are swallowed. [src/copilot-hook-claim.ts:54](../teamai-cli/src/copilot-hook-claim.ts#L54) to [src/copilot-hook-claim.ts:56](../teamai-cli/src/copilot-hook-claim.ts#L56)
- **Day key:** read from the payload's `timestamp`. A payload that does not parse or has no finite time returns `null`, and the copy runs. [src/copilot-hook-claim.ts:29](../teamai-cli/src/copilot-hook-claim.ts#L29) to [src/copilot-hook-claim.ts:44](../teamai-cli/src/copilot-hook-claim.ts#L44), [src/copilot-hook-claim.ts:63](../teamai-cli/src/copilot-hook-claim.ts#L63)
- **Payload:** Copilot gives one payload, with its millisecond `timestamp`, to every hook of an event. The code says this was read from Copilot CLI 0.0.411; nothing in the code checks the timestamps a running Copilot sends. [src/copilot-hook-claim.ts:7-11](../teamai-cli/src/copilot-hook-claim.ts#L7)
- **Claim key:** SHA-256 of `[COPILOT_AGENT_SESSION_ID, event, matcher, raw]`. [src/copilot-hook-claim.ts:66](../teamai-cli/src/copilot-hook-claim.ts#L66)
- **Claim:** `mkdirSync` then `writeFileSync(..., { flag: 'wx' })`. An `EEXIST` means another copy claimed it and returns `false`; any other error returns `true`, so the copy runs. [src/copilot-hook-claim.ts:68](../teamai-cli/src/copilot-hook-claim.ts#L68) to [src/copilot-hook-claim.ts:75](../teamai-cli/src/copilot-hook-claim.ts#L75)
- **Callers:**
  - `claimCopilotHookEvent`: [src/hook-dispatch-cli.ts:616](../teamai-cli/src/hook-dispatch-cli.ts#L616)

## cursor-user-rules.ts

Role (from index): resolves Cursor user-scope rules stored outside the home directory.

- **Directory:** `cursorUserRulesDir` returns the path `locate('cursor', 'rules')` gives when it is a directory. [src/cursor-user-rules.ts:43](../teamai-cli/src/cursor-user-rules.ts#L43) to [src/cursor-user-rules.ts:46](../teamai-cli/src/cursor-user-rules.ts#L46)
- **Text:** `cursorUserRulesText` joins the instruction hook text and the team rules; returns `null` when both are empty. [src/cursor-user-rules.ts:50](../teamai-cli/src/cursor-user-rules.ts#L50) to [src/cursor-user-rules.ts:54](../teamai-cli/src/cursor-user-rules.ts#L54)
- **Session-start context:** `cursorUserRulesContext(workspace, config)` returns `null` when there is no user config or Cursor is excluded. It loads the team config from the user config's repo path. [src/cursor-user-rules.ts:63](../teamai-cli/src/cursor-user-rules.ts#L63) to [src/cursor-user-rules.ts:68](../teamai-cli/src/cursor-user-rules.ts#L68). The doc comment says the user scope is added when the walk up from the workspace does not reach their directory. [src/cursor-user-rules.ts:57](../teamai-cli/src/cursor-user-rules.ts#L57) to [src/cursor-user-rules.ts:61](../teamai-cli/src/cursor-user-rules.ts#L61)
- **Callers:**
  - `cursorUserRulesContext`: [src/hook-handlers.ts:1167](../teamai-cli/src/hook-handlers.ts#L1167) to [src/hook-handlers.ts:1168](../teamai-cli/src/hook-handlers.ts#L1168)

## dashboard-collector.ts

- `reconcileRequestLog(incoming, now)` trims `requests.jsonl` to the last `REQUEST_LOG_RETENTION_DAYS` (90) days, with the cutoff taken from `now`, under a lock file (src/dashboard-collector.ts:1441-1447).

Role (from index): turns hook events and transcripts into dashboard events.

- **Constants:** `TRANSCRIPT_TAIL_BYTES = 10240` at [src/dashboard-collector.ts:63](../teamai-cli/src/dashboard-collector.ts#L63); `STOPPED_OUTPUT_MAX_CHARS = 500` at [src/dashboard-collector.ts:66](../teamai-cli/src/dashboard-collector.ts#L66); `REQUEST_LOG_RETENTION_DAYS = 90` at [src/dashboard-collector.ts:150](../teamai-cli/src/dashboard-collector.ts#L150); Copilot read limits `COPILOT_USAGE_TAIL_BYTES` (256 KiB) and `COPILOT_RUN_SCAN_BYTES` (8 MiB) at [src/dashboard-collector.ts:461](../teamai-cli/src/dashboard-collector.ts#L461) to [src/dashboard-collector.ts:462](../teamai-cli/src/dashboard-collector.ts#L462). The Copilot session folder and file names are at [src/dashboard-collector.ts:466](../teamai-cli/src/dashboard-collector.ts#L466) to [src/dashboard-collector.ts:467](../teamai-cli/src/dashboard-collector.ts#L467).
- **Request log lock:** `<requests file>.lock`, opened with `wx` and mode `0600`, up to 10 attempts with a 10 ms wait. [src/dashboard-collector.ts:1446](../teamai-cli/src/dashboard-collector.ts#L1446) to [src/dashboard-collector.ts:1459](../teamai-cli/src/dashboard-collector.ts#L1459). Failure throws `request log is busy`. [src/dashboard-collector.ts:1462](../teamai-cli/src/dashboard-collector.ts#L1462)
- **Events lock:** `<events file>.lock` through `acquireLock`, looped `wait.attempts` times. [src/dashboard-collector.ts:1546](../teamai-cli/src/dashboard-collector.ts#L1546) to [src/dashboard-collector.ts:1549](../teamai-cli/src/dashboard-collector.ts#L1549). The comment says a stale owner's lock is reclaimed and a hook append waits about 250 ms. [src/dashboard-collector.ts:1526](../teamai-cli/src/dashboard-collector.ts#L1526) to [src/dashboard-collector.ts:1529](../teamai-cli/src/dashboard-collector.ts#L1529)
- **Entries:** `parseHookEvent` [src/dashboard-collector.ts:1075](../teamai-cli/src/dashboard-collector.ts#L1075); `scanTranscriptStop(transcriptPath)` sends an `index.json` to `scanCodebuddyIndex` first and falls back to `scanJsonlTranscriptOnce`, which streams the file line by line ([src/dashboard-collector.ts:297](../teamai-cli/src/dashboard-collector.ts#L297) to [src/dashboard-collector.ts:306](../teamai-cli/src/dashboard-collector.ts#L306)); a transcript over `INTERVENTION_SCAN_MAX_BYTES` is not streamed: it logs a warning and returns zero counts (lines [src/dashboard-collector.ts:384](../teamai-cli/src/dashboard-collector.ts#L384) to [src/dashboard-collector.ts:388](../teamai-cli/src/dashboard-collector.ts#L388)). The CodeBuddy index path has its own size guards: `readCodebuddyIndexPrompts` returns `null` for an empty or oversize file ([src/dashboard-collector.ts:769](../teamai-cli/src/dashboard-collector.ts#L769)), and `scanCodebuddyBlobs` skips an empty or oversize blob ([src/dashboard-collector.ts:866](../teamai-cli/src/dashboard-collector.ts#L866)), both called from `scanCodebuddyIndex` ([src/dashboard-collector.ts:937](../teamai-cli/src/dashboard-collector.ts#L937) to [src/dashboard-collector.ts:938](../teamai-cli/src/dashboard-collector.ts#L938)); `countInterventions` [src/dashboard-collector.ts:949](../teamai-cli/src/dashboard-collector.ts#L949).
- **Callers:**
  - `parseHookEvent`: [src/hook-handlers.ts:554](../teamai-cli/src/hook-handlers.ts#L554), [src/local-agent.ts:6819](../teamai-cli/src/local-agent.ts#L6819)
  - `scanTranscriptStop`: [src/contribute-check.ts:723](../teamai-cli/src/contribute-check.ts#L723)
- `parseHookEvent(raw, tool, options)` returns `null` for empty input, for JSON that does not parse (logged as an error), and for a payload that fails the schema or whose `hook_event_name` maps to no event type (logged at debug) ([src/dashboard-collector.ts:1080](../teamai-cli/src/dashboard-collector.ts#L1080) to [src/dashboard-collector.ts:1103](../teamai-cli/src/dashboard-collector.ts#L1103)). A Copilot payload whose session id is not path-safe gets a `pid-` session id, and a Copilot payload gets no `cwd` ([src/dashboard-collector.ts:1105](../teamai-cli/src/dashboard-collector.ts#L1105) to [src/dashboard-collector.ts:1113](../teamai-cli/src/dashboard-collector.ts#L1113)).
- `readLocalRequestRecords()` returns an empty Map when `requests.jsonl` is missing or cannot be read, including before the first request: the `catch` at [src/dashboard-collector.ts:1408](../teamai-cli/src/dashboard-collector.ts#L1408) swallows the error, and the map is returned as it is ([src/dashboard-collector.ts:1412](../teamai-cli/src/dashboard-collector.ts#L1412)).
- `INTERVENTION_SCAN_MAX_BYTES` is imported from `@teamai/tool-core/tokens` ([src/dashboard-collector.ts:19](../teamai-cli/src/dashboard-collector.ts#L19)); its value, `50 * 1024 * 1024`, is at [packages/tool-core/src/tokens.ts:101](../teamai-cli/packages/tool-core/src/tokens.ts#L101).

- `readLastAssistantOutput(transcriptPath)` (src/dashboard-collector.ts:79) returns the text of the last assistant message that has text in a Claude Code transcript, read from its last 10 KB (`TRANSCRIPT_TAIL_BYTES`, [src/dashboard-collector.ts:63](../teamai-cli/src/dashboard-collector.ts#L63)). The text is scrubbed with `redactWithEnv` and cut to 500 characters (`STOPPED_OUTPUT_MAX_CHARS`, [src/dashboard-collector.ts:66](../teamai-cli/src/dashboard-collector.ts#L66); [src/dashboard-collector.ts:119](../teamai-cli/src/dashboard-collector.ts#L119)). It returns `''` for an empty file and on any error, which it logs as a warning ([src/dashboard-collector.ts:123](../teamai-cli/src/dashboard-collector.ts#L123) to [src/dashboard-collector.ts:126](../teamai-cli/src/dashboard-collector.ts#L126)).
- `TranscriptScanResult` (src/dashboard-collector.ts:131) is the snapshot a full-transcript scan returns at session Stop. It is cumulative and idempotent.
- `TranscriptEntrySchema` (src/dashboard-collector.ts:327) is the zod schema of the transcript-line fields the Stop scan and the session-owner scan read. A field of the wrong type reads as absent, and so does a message that is not an object.
- `TranscriptEntry` (src/dashboard-collector.ts:337) is the type inferred from `TranscriptEntrySchema`.
- `isHumanPromptEntry(entry)` (src/dashboard-collector.ts:345) says whether a transcript entry is a human prompt for the Stop scan: plain-string user content, or user text that is neither an interrupt marker nor a system injection. Meta and sidechain entries never count, and each user entry is one human turn.
- `resolveCopilotUsageTranscript(sessionId)` (src/dashboard-collector.ts:741) returns Copilot's own session log path, derived from the session ID alone because teamai stores no path for it (#666). The ID cannot traverse paths.
- `ParseHookEventOptions` (src/dashboard-collector.ts:1019) holds options for parsing a hook event. `correctionKeywords` adds the team's keywords to the built-in list.
- `dedupeEvents(events)` (src/dashboard-collector.ts:1823) merges two events only when they share the session ID, type and content signature, fall within the window, and name different tools. The survivor keeps the richest payload and the specific host tool. Output is in timestamp order.
- `memberEvents(events)` (src/dashboard-collector.ts:2075) keeps only the member's own events. An event that a teamai-launched session recorded (`launchedBy`) never counts as the member's. A step that continued a member's session leaves its earlier turns theirs and ends what counts of that session, because a Stop's snapshot covers the whole transcript.
- `sessionRuns(events)` (src/dashboard-collector.ts:2096) gives each session's run: the mode and launcher that its latest event recording a mode says. A session with no such event counts as not recorded.
- `aggregateSessionMetrics(events)` (src/dashboard-collector.ts:2123) builds the per-session metrics that `rebuildSessions` (the live dashboard) and the team-stats reporter both use.
- `aggregateSessionInterventions(events)` (src/dashboard-collector.ts:2348) is the intervention-only view kept for compatibility. It delegates to `aggregateSessionMetrics`.
- `recordedHookCwd(hookData, tool)` (src/dashboard-collector.ts:2516) recovers the latest directory recorded for the hook's session when the launcher's process cwd is gone.
- `hookScopeDir(hookData, tool)` (src/dashboard-collector.ts:2556) picks the directory whose teamai scope a hook uses. It uses the recorded scope that still matches the event, and the cwd when nothing recorded matches. A config that cannot be read gives no scope, never the user scope (#748).
- `resolveHookScopeFor(hookData, tool)` (src/dashboard-collector.ts:2591) returns the config and directory for a hook's scope. For a host that sends the extension host's directory, it uses the workspace the session recorded (#1516).
- `eventRepoAnchor(cwd, sessionId)` (src/dashboard-collector.ts:2644) gives the directory an event's repo is anchored to. It is `undefined` for an event with no cwd (Copilot) or outside git. For a cwd that no longer exists, it is the last anchor the session recorded there, else a fallback (#810).
- `gitStateIn(payload)` (src/dashboard-collector.ts:2666) reads the git state the session-start dispatcher put on the payload: a state, `null` for none, or `undefined` when the payload carries none.
- `readGitStateAtStart(cwd)` (src/dashboard-collector.ts:2677) returns the commit `cwd` had at a session start and whether tracked files had changed. It returns `null` when there is no commit, the directory is not in git, or `git status` exceeds its time cap. Failures are logged at debug.
- `addGitStateAtStart(event, known?)` (src/dashboard-collector.ts:2698) writes the start's git state onto a `session_start` event, from `known` or one read here. Other events, and events with no cwd, are left as they are. An event with no state is still written.
- `GitStateAtStop` (src/dashboard-collector.ts:2714) is the git state a Stop's background pass reads once for its readers: `head`, `dirty`, and a nullable `branch`.
- `gitStateAtStopIn(payload)` (src/dashboard-collector.ts:2717) is the Stop counterpart of `gitStateIn`, reading the state under `teamai_git_at_stop`.
- `readGitStateAtStop(cwd)` (src/dashboard-collector.ts:2728) runs one `git status` for the commit, whether tracked files changed, and the branch. It returns `null` when there is no commit, git fails (a bare repository), or the call exceeds `GIT_STATE_TIMEOUT_MS`.
- `addGitHeadAtStop(event, known?)` (src/dashboard-collector.ts:2745) records the git head on a `stop` event, from `known` or one read here, so the session can be folded later without reading the checkout (#1387). A detached HEAD records no branch.

## dashboard-html.ts

Role (from index): returns the dashboard's embedded single-page HTML (bundled, no CDN).

- **Output:** `getDashboardHtml(_port)` returns the page with styles, shell, messages and client script inlined. [src/dashboard-html.ts:7](../teamai-cli/src/dashboard-html.ts#L7) to [src/dashboard-html.ts:14](../teamai-cli/src/dashboard-html.ts#L14). The `_port` argument is unused. [src/dashboard-html.ts:7](../teamai-cli/src/dashboard-html.ts#L7)
- **Callers:**
  - `getDashboardHtml`: [src/dashboard.ts:515](../teamai-cli/src/dashboard.ts#L515)

## dashboard-scope.ts

Role (from index): splits the event log into runs and gives each run whole to the scope it started in, for dashboard filtering.

- **Filter:** `filterEventsByScope(events, config, ...)`. With no scope config it returns the whole log. [src/dashboard-scope.ts:50](../teamai-cli/src/dashboard-scope.ts#L50) to [src/dashboard-scope.ts:53](../teamai-cli/src/dashboard-scope.ts#L53). Each run is decided once: by the scope that recorded its session as its own, or the origin of its transcript; else by the data-home key on its event; else by its cwd ([src/dashboard-scope.ts:110-119](../teamai-cli/src/dashboard-scope.ts#L110)).
- **Run map:** each event's run key is `<sessionId>@<timestamp>` for fallback IDs. [src/dashboard-scope.ts:325](../teamai-cli/src/dashboard-scope.ts#L325). A PID-fallback ID names one run until it ends and each run is decided on its own. [src/dashboard-scope.ts:245](../teamai-cli/src/dashboard-scope.ts#L245) to [src/dashboard-scope.ts:248](../teamai-cli/src/dashboard-scope.ts#L248)
- **Whole log:** `runsOfLog(events)` returns every event under its run ID, whatever scope it belongs to. [src/dashboard-scope.ts:335](../teamai-cli/src/dashboard-scope.ts#L335) to [src/dashboard-scope.ts:336](../teamai-cli/src/dashboard-scope.ts#L336)
- **Callers:**
  - `filterEventsByScope`: [src/stats.ts:270](../teamai-cli/src/stats.ts#L270) to [src/stats.ts:273](../teamai-cli/src/stats.ts#L273), and [src/team-push.ts:226](../teamai-cli/src/team-push.ts#L226) and [src/team-push.ts:1116](../teamai-cli/src/team-push.ts#L1116)
  - `runsOfLog`: [src/team-push.ts:224](../teamai-cli/src/team-push.ts#L224) to [src/team-push.ts:225](../teamai-cli/src/team-push.ts#L225)

## dashboard.ts

Role (from index): loopback-only local web UI and JSON API, started by `teamai dashboard`. The server listens on `127.0.0.1` [src/dashboard.ts:1036](../teamai-cli/src/dashboard.ts#L1036).

- **Events file:** `startDashboard` creates the events directory and, if the events file is missing, writes an empty file. [src/dashboard.ts:54](../teamai-cli/src/dashboard.ts#L54) to [src/dashboard.ts:64](../teamai-cli/src/dashboard.ts#L64)
- **Caches (in process):**
  - `kbSummaryCache` and `KB_SUMMARY_TTL_MS = 30_000`. [src/dashboard.ts:45](../teamai-cli/src/dashboard.ts#L45) to [src/dashboard.ts:46](../teamai-cli/src/dashboard.ts#L46)
  - Workspace membership is re-derived on a short TTL. [src/dashboard.ts:66](../teamai-cli/src/dashboard.ts#L66) to [src/dashboard.ts:69](../teamai-cli/src/dashboard.ts#L69). The workspace cache is cleared after a saved config change, so the next request re-reads it from disk. [src/dashboard.ts:895](../teamai-cli/src/dashboard.ts#L895) to [src/dashboard.ts:898](../teamai-cli/src/dashboard.ts#L898).
  - Reported history: `reportedCaches`, reused while fresh or refreshing. [src/dashboard.ts:290](../teamai-cli/src/dashboard.ts#L290), [src/dashboard.ts:294](../teamai-cli/src/dashboard.ts#L294) to [src/dashboard.ts:297](../teamai-cli/src/dashboard.ts#L297)
- **Input checks:** `/api/tokens` accepts 7, 30 or 90 days, else 400. [src/dashboard.ts:605](../teamai-cli/src/dashboard.ts#L605) to [src/dashboard.ts:607](../teamai-cli/src/dashboard.ts#L607). Preview without a workspace config returns 400 `Select a workspace with a teamai config.`. [src/dashboard.ts:239](../teamai-cli/src/dashboard.ts#L239) to [src/dashboard.ts:241](../teamai-cli/src/dashboard.ts#L241). HITL answers need an `Origin` header, else 403. [src/dashboard.ts:362](../teamai-cli/src/dashboard.ts#L362)
- **Serving:** `/` and `/index.html` return `getDashboardHtml`. [src/dashboard.ts:512](../teamai-cli/src/dashboard.ts#L512) to [src/dashboard.ts:515](../teamai-cli/src/dashboard.ts#L515)
- **Callers:**
  - `startDashboard`: [src/index.ts:1455](../teamai-cli/src/index.ts#L1455) to [src/index.ts:1456](../teamai-cli/src/index.ts#L1456)

## deep-enrich.ts

Role (from index): the steps of teamai's default codebase deep-enrich workflow over component and architecture docs, with progress kept in `_review/progress.json`.

- **Phases:** `PROGRESS_PHASES` lists `pending`, `components`, `architecture`, `graph`, `ai-graph`, `index-enhance`, `done`. [src/deep-enrich.ts:13](../teamai-cli/src/deep-enrich.ts#L13)
- **Progress file:** `_review` subfolder and `progress.json` name. [src/deep-enrich.ts:177](../teamai-cli/src/deep-enrich.ts#L177) to [src/deep-enrich.ts:178](../teamai-cli/src/deep-enrich.ts#L178). The review folder is created with `mkdir` under the evidence directory. [src/deep-enrich.ts:865](../teamai-cli/src/deep-enrich.ts#L865) to [src/deep-enrich.ts:866](../teamai-cli/src/deep-enrich.ts#L866)
- **Atomic generated write:** `writeGeneratedFile` creates the folder, runs `assertSafeOutputDir`, writes `.<name>.<uuid>.tmp` with flag `wx`, then renames it over the target. The temp file is removed on failure. [src/deep-enrich.ts:122](../teamai-cli/src/deep-enrich.ts#L122) to [src/deep-enrich.ts:133](../teamai-cli/src/deep-enrich.ts#L133)
- **Symlink refusal:** a directory or entry that is a symbolic link throws `Cannot deep-enrich through a symbolic link`. [src/deep-enrich.ts:89](../teamai-cli/src/deep-enrich.ts#L89) to [src/deep-enrich.ts:90](../teamai-cli/src/deep-enrich.ts#L90). The walk that raises it is in the same region (`readdir` at [src/deep-enrich.ts:99](../teamai-cli/src/deep-enrich.ts#L99)).
- **Reads:** `readFileSafe` returns `''` on any read error. [src/deep-enrich.ts:81](../teamai-cli/src/deep-enrich.ts#L81) to [src/deep-enrich.ts:86](../teamai-cli/src/deep-enrich.ts#L86)
- **Writes into the wiki:** the router and index pages get a project line or nav block appended with `writeFile`. [src/deep-enrich.ts:1007](../teamai-cli/src/deep-enrich.ts#L1007), [src/deep-enrich.ts:1030](../teamai-cli/src/deep-enrich.ts#L1030), [src/deep-enrich.ts:1032](../teamai-cli/src/deep-enrich.ts#L1032)
- **Removal:** `removeIfExists` unlinks a file and rethrows any error except `ENOENT`. [src/deep-enrich.ts:1071](../teamai-cli/src/deep-enrich.ts#L1071) to [src/deep-enrich.ts:1075](../teamai-cli/src/deep-enrich.ts#L1075)
- **Entry:** `DeepEnrich` exports `targetOf, plan, write, graph, finish, publish`. [src/deep-enrich.ts:1336](../teamai-cli/src/deep-enrich.ts#L1336) to [src/deep-enrich.ts:1337](../teamai-cli/src/deep-enrich.ts#L1337)
- **Callers:**
  - `DeepEnrich.targetOf`: [src/index.ts:1968](../teamai-cli/src/index.ts#L1968) to [src/index.ts:1969](../teamai-cli/src/index.ts#L1969)
  - `startDeepEnrich` (the run starter, not a `DeepEnrich` member) is in [src/codebase-cmd.ts:49](../teamai-cli/src/codebase-cmd.ts#L49)

## default-driver.ts

Role (from index): resolves the driver `teamai score` and finished-session runs start on, from `workflows.driver` across config levels, warning on bad values.

- **Order of levels:** the resolver reads this scope's config, `~/.teamai/config.yaml`, the team's `teamai.yaml`, then `local` (`src/workflow/kept-setting.ts:25-29`). The module header also names `--driver` first, but the resolver does not read that flag. [src/default-driver.ts:2](../teamai-cli/src/default-driver.ts#L2) to [src/default-driver.ts:5](../teamai-cli/src/default-driver.ts#L5)
- **Bad values:** a value that does not parse, is the skill driver, or is the host driver for a non-host run, returns `ok: false` with a warning, so the next level decides. [src/default-driver.ts:24](../teamai-cli/src/default-driver.ts#L24) to [src/default-driver.ts:34](../teamai-cli/src/default-driver.ts#L34)
- **Fallback:** when no level sets a driver, the result is `local` with no file. [src/default-driver.ts:39](../teamai-cli/src/default-driver.ts#L39)
- **Drive check:** `drivesHere(config, name)` is true only when `driverHere` returns `drives`. Its only caller outside the file is `workflow-commands.ts`. [src/default-driver.ts:75](../teamai-cli/src/default-driver.ts#L75) to [src/default-driver.ts:76](../teamai-cli/src/default-driver.ts#L76). Runtimes not installed or not accepted make it `absent` or `unaccepted`. [src/default-driver.ts:48](../teamai-cli/src/default-driver.ts#L48) to [src/default-driver.ts:67](../teamai-cli/src/default-driver.ts#L67)
- **Default decision:** `driveByDefault(config)` loads the team config and returns `unassigned` for `none`. Otherwise it returns `drive` when `drivesHere` is true for that driver, and `awaits` when it is false. [src/default-driver.ts:80](../teamai-cli/src/default-driver.ts#L80) to [src/default-driver.ts:86](../teamai-cli/src/default-driver.ts#L86)
- **Messages:** `awaitsLine` and `leftOpenLine` build the text commands print for a waiting or left-open run. [src/default-driver.ts:98](../teamai-cli/src/default-driver.ts#L98), [src/default-driver.ts:117](../teamai-cli/src/default-driver.ts#L117)
- **Callers:**
  - `resolveDefaultDriver`: [src/member-settings-report.ts:318](../teamai-cli/src/member-settings-report.ts#L318)
  - `driveByDefault`: [src/workflow-commands.ts:925](../teamai-cli/src/workflow-commands.ts#L925), [src/workflow-commands.ts:2207](../teamai-cli/src/workflow-commands.ts#L2207)

## default-drivers.ts

- `teamaiBin(name)` returns `undefined` when the package manifest cannot be read or parsed, the name has no `bin` entry, the entry resolves outside the package, or it is not a regular file (src/default-drivers.ts:37-52).
Role (from index): locates teamai's shipped driver definitions under `drivers/` in the package directory.

- **Package dir:** `teamaiPackageDir()` takes the directory of the module's real path and returns that directory's parent, which is the package root: for `src/default-drivers.ts` it is the folder above `src/`. [src/default-drivers.ts:11](../teamai-cli/src/default-drivers.ts#L11) to [src/default-drivers.ts:22](../teamai-cli/src/default-drivers.ts#L22)
- **Driver file:** `shippedDriverFile(name)` returns `<package>/drivers/<name>.yaml`. [src/default-drivers.ts:25](../teamai-cli/src/default-drivers.ts#L25) to [src/default-drivers.ts:26](../teamai-cli/src/default-drivers.ts#L26)
- **Bin lookup:** `teamaiBin(name, packageDir)` reads `package.json` `bin` through `readRegularFileSync` and returns `undefined` on a parse error, a missing entry, an entry outside the package, or a non-file. For an allowed entry it returns the absolute `path.resolve(packageDir, entry)`; `packageDir` defaults to `teamaiPackageDir()`. [src/default-drivers.ts:37](../teamai-cli/src/default-drivers.ts#L37) to [src/default-drivers.ts:53](../teamai-cli/src/default-drivers.ts#L53)
- **Callers:**
  - `teamaiBin('teamai-runtime-sandbox')`: [src/uninstall.ts:3901](../teamai-cli/src/uninstall.ts#L3901) (within `printSandboxWarm`, which starts at [src/uninstall.ts:3900](../teamai-cli/src/uninstall.ts#L3900))
  - `teamaiBin('teamai-runtime-sandbox')` in `removeSandboxWarm` ([src/uninstall.ts:3932](../teamai-cli/src/uninstall.ts#L3932); the function starts at [src/uninstall.ts:3931](../teamai-cli/src/uninstall.ts#L3931))
  - `teamaiBin(entry.bin)` in `src/workflow/runtimes/locate.ts:232` (imported at `src/workflow/runtimes/locate.ts:12`)

## default-folders.ts

Role (from index): loads teamai default folders (`params.yaml` plus text variables) for defaults whose files code reads.

- **Params table:** `PARAMS` by kind and name. [src/default-folders.ts:66](../teamai-cli/src/default-folders.ts#L66) to [src/default-folders.ts:67](../teamai-cli/src/default-folders.ts#L67)
- **Variables:** `VARIABLE = /\{\{([^{}]*)\}\}/g`, the `{{ name }}` form a text reads. [src/default-folders.ts:198](../teamai-cli/src/default-folders.ts#L198) to [src/default-folders.ts:199](../teamai-cli/src/default-folders.ts#L199)
- **Failures:** only teamai's own shipped folder throws: `cannot be read` when its files are invalid, `is broken` when its contract fails. [src/default-folders.ts:399](../teamai-cli/src/default-folders.ts#L399), [src/default-folders.ts:402](../teamai-cli/src/default-folders.ts#L402). A team's copy that breaks the contract does not throw; `load` uses teamai's folder instead.
- **Load:** `load` returns the team's copy when it is valid, else teamai's, and teamai's when there is no team copy. [src/default-folders.ts:456](../teamai-cli/src/default-folders.ts#L456) to [src/default-folders.ts:464](../teamai-cli/src/default-folders.ts#L464). `problems` gives why pull refuses a team copy ([src/default-folders.ts:470](../teamai-cli/src/default-folders.ts#L470)); `compare` gives how a valid copy differs from teamai's ([src/default-folders.ts:485](../teamai-cli/src/default-folders.ts#L485)).
- **Workflow kind:** a `workflows` folder resolves its start through `workflow/cache.js`. [src/default-folders.ts:433](../teamai-cli/src/default-folders.ts#L433) to [src/default-folders.ts:434](../teamai-cli/src/default-folders.ts#L434)
- **Export:** `DefaultFolders = { names, isName, read, load, problems, compare }`. [src/default-folders.ts:519](../teamai-cli/src/default-folders.ts#L519)
- **Callers:**
  - `DefaultFolders.load`: [src/hook-handlers.ts:970](../teamai-cli/src/hook-handlers.ts#L970) to [src/hook-handlers.ts:971](../teamai-cli/src/hook-handlers.ts#L971)
  - `DefaultFolders.load` for workflow params: [src/viz.ts:590](../teamai-cli/src/viz.ts#L590) to [src/viz.ts:591](../teamai-cli/src/viz.ts#L591)

## default-scorers.ts

Role (from index): shipped default scorer rubrics (`scorers/*.md`): names, variables, problems and fill-in.

- `isName(name)` is true only for a name listed in `NAMES` (src/default-scorers.ts:42-44).

- **Names:** `NAMES` lists `teamai-routing`, `teamai-adoption`, `teamai-correctness`. [src/default-scorers.ts:40](../teamai-cli/src/default-scorers.ts#L40)
- **Variables:** `VARIABLES` is the table of variables each default offers. [src/default-scorers.ts:22](../teamai-cli/src/default-scorers.ts#L22) to [src/default-scorers.ts:23](../teamai-cli/src/default-scorers.ts#L23)
- **Refusal codes:** `DefaultScorerCode` (src/default-scorers.ts:35) is the reason pull refuses a team file named like a default: `default_scorer_template`, `default_scorer_variable`, or `default_scorer_invalid`.
- **Filled rubric:** `FilledScorer` (src/default-scorers.ts:38) is `{ content, definition }`: the filled-in text a run pins, and the scorer it parses to.
- **Shipped text memo:** `shippedTexts` (src/default-scorers.ts:54) is a `Map<DefaultScorerName, string>`. `shipped(name)` fills it on the first read (src/default-scorers.ts:57-65).
- **Failure:** a rubric that does not fill in for its file throws with the diagnostics. [src/default-scorers.ts:151](../teamai-cli/src/default-scorers.ts#L151)
- **Export:** `DefaultScorers = { NAMES, VARIABLES, isName, shipped, problems, fillIn }`. [src/default-scorers.ts:156](../teamai-cli/src/default-scorers.ts#L156)
- **Callers:**
  - `DefaultScorers.fillIn`: [src/benchmark/plan.ts:577](../teamai-cli/src/benchmark/plan.ts#L577) to [src/benchmark/plan.ts:578](../teamai-cli/src/benchmark/plan.ts#L578)

## default-workflows.ts

- `RunOriginSchema` (src/default-workflows.ts:106-110) is a union on `source`. `team` carries an optional `teamRevision` and `teamaiVersion`. `default` carries a required `teamaiVersion`.

Role (from index): shipped default workflows (`workflows/<name>.yaml` or folders): their layer, run origin and override rules.

- **Constants:** `PREFIX = 'teamai-'` at [src/default-workflows.ts:30](../teamai-cli/src/default-workflows.ts#L30); `SHARE_LEARNINGS = 'teamai-share-learnings'` at [src/default-workflows.ts:33](../teamai-cli/src/default-workflows.ts#L33).
- **Parsed cache:** `parsedDefaults` is an in-process map keyed by relative path. [src/default-workflows.ts:35](../teamai-cli/src/default-workflows.ts#L35). `readDefault` returns the cached value when present. [src/default-workflows.ts:42](../teamai-cli/src/default-workflows.ts#L42) to [src/default-workflows.ts:44](../teamai-cli/src/default-workflows.ts#L44)
- **Failures (each throws):** invalid folder [src/default-workflows.ts:47](../teamai-cli/src/default-workflows.ts#L47); does not parse [src/default-workflows.ts:62](../teamai-cli/src/default-workflows.ts#L62); name without the prefix [src/default-workflows.ts:64](../teamai-cli/src/default-workflows.ts#L64); does not read its files [src/default-workflows.ts:70](../teamai-cli/src/default-workflows.ts#L70). The executable-bit check is at [src/default-workflows.ts:51](../teamai-cli/src/default-workflows.ts#L51) and [src/default-workflows.ts:56](../teamai-cli/src/default-workflows.ts#L56).
- **Layer:** `layer = { root: packageRoot(), read: readDefault }`, the bottom layer of the workflow resolution. [src/default-workflows.ts:88](../teamai-cli/src/default-workflows.ts#L88)
- **Shipped test:** `isShipped` checks for `<name>.yaml` or a folder with the marker under the package. [src/default-workflows.ts:96](../teamai-cli/src/default-workflows.ts#L96) to [src/default-workflows.ts:98](../teamai-cli/src/default-workflows.ts#L98)
- **Export:** `DefaultWorkflows` at [src/default-workflows.ts:171](../teamai-cli/src/default-workflows.ts#L171).
- **Contract codes:** `ContractCode` ([src/default-workflows.ts:135](../teamai-cli/src/default-workflows.ts#L135)) is the reason pull refuses a team file over a default's contract: `default_override_alias` for a file that takes a guarded name as its alias, `judging_scored` for a step that runs a judging default and lists scorers, or the contract's own `ScoreOverrideCode`. The contracts are in `CONTRACTS` ([src/default-workflows.ts:129](../teamai-cli/src/default-workflows.ts#L129)).
- **Callers:**
  - `DefaultWorkflows.SHARE_LEARNINGS`: [src/session-share.ts:146](../teamai-cli/src/session-share.ts#L146) to [src/session-share.ts:147](../teamai-cli/src/session-share.ts#L147)
  - `RunOriginSchema` and `DefaultWorkflows` imports: [src/benchmark/result.ts:15](../teamai-cli/src/benchmark/result.ts#L15), [src/workflow-published-runs.ts:9](../teamai-cli/src/workflow-published-runs.ts#L9) (imports)

## digest-failures.ts

Role (from index): failure view for `teamai digest --json`.

- **Window:** `WINDOW_DAYS = 30`. [src/digest-failures.ts:22](../teamai-cli/src/digest-failures.ts#L22) to [src/digest-failures.ts:23](../teamai-cli/src/digest-failures.ts#L23)
- **Export:** `DigestFailures = { WINDOW_DAYS, read, print }`. [src/digest-failures.ts:75](../teamai-cli/src/digest-failures.ts#L75)
- **Type:** `DigestFailure` ([src/digest-failures.ts:17](../teamai-cli/src/digest-failures.ts#L17)) is a scorer `Failure` with an optional `task`, the benchmark task this checkout pulled whose source is the failure's subject, and, for a session failure, its `learnings` ([src/digest-failures.ts:36-41](../teamai-cli/src/digest-failures.ts#L36)).
- **Read:** `read` takes the scorer labels with `readScorerLabels`, refreshing the reports checkout from origin by default, then adds rubric labels and failure links and keeps the failures in the 30-day window [src/digest-failures.ts:29-43](../teamai-cli/src/digest-failures.ts#L29). A session failure carries its learnings; other failures do not [src/digest-failures.ts:36-41](../teamai-cli/src/digest-failures.ts#L36).
- **Print:** the config is the dry-run project config, else `requireInit` in dry-run [src/digest-failures.ts:51](../teamai-cli/src/digest-failures.ts#L51). Without `improvement`, stdout gets `{ data }` [src/digest-failures.ts:54-58](../teamai-cli/src/digest-failures.ts#L54). With `improvement`, `SelfImprovement.plan` runs; an error prints `{ error }` on stdout, its message on stderr, and exits 1 [src/digest-failures.ts:60-70](../teamai-cli/src/digest-failures.ts#L60).
- **Callers:**
  - `DigestFailures.print`: [src/index.ts:1430](../teamai-cli/src/index.ts#L1430) to [src/index.ts:1432](../teamai-cli/src/index.ts#L1432)

## digest.ts
- `summarizeInterventions` has no caller outside `digest.ts`.

Role (from index): builds the weekly team digest and prints it.

- **Stats reads:** each `.yaml` or `.yml` file in the stats folder is read with `readFileSafe`. [src/digest.ts:54](../teamai-cli/src/digest.ts#L54) to [src/digest.ts:56](../teamai-cli/src/digest.ts#L56)
- **Sessions reads:** in `getRecentSessions`, `fs.promises.readdir(sessionsDir, { withFileTypes: true })` in a try lists each user folder, and every `.md` file in it is read with `readFileSafe` and cut to 500 characters. There is no age filter, although the doc comment says "the past week", and no cap on the file count. [src/digest.ts:210](../teamai-cli/src/digest.ts#L210) to [src/digest.ts:237](../teamai-cli/src/digest.ts#L237)
- **Intervention summary:** `summarizeInterventions(teamStats)` returns `InterventionSummary | null`. [src/digest.ts:306](../teamai-cli/src/digest.ts#L306) to [src/digest.ts:307](../teamai-cli/src/digest.ts#L307)
- **Entry:** `generateDigest()` takes no argument. [src/digest.ts:495](../teamai-cli/src/digest.ts#L495)
- **Skill changes:** `getRecentSkillChanges(repoPath, subdir)` ([src/digest.ts:132](../teamai-cli/src/digest.ts#L132), not exported) runs `git log --since=7 days ago` for the skills' `SKILL.md` paths. When it finds changes, a second `git log` with `--diff-filter=A` tells new skills from updated ones ([src/digest.ts:142-146](../teamai-cli/src/digest.ts#L142), [src/digest.ts:172-176](../teamai-cli/src/digest.ts#L172)). `buildSkillChangePathspec(subdir)` ([src/digest.ts:112-119](../teamai-cli/src/digest.ts#L112)) returns that pathspec and the regex that matches the paths git prints, both with the `subdir` prefix.
- **Team counts:** `splitByRunMode(teamStats, count)` ([src/digest.ts:350-362](../teamai-cli/src/digest.ts#L350)) splits a count into attended, unattended and not-recorded totals. A count that neither mode holds is shown as not recorded, never as a mode. `formatOutcomeLines(teamStats)` ([src/digest.ts:377-399](../teamai-cli/src/digest.ts#L377)) returns the table of finished sessions by run mode and outcome, or an empty list when none is reported.
- **Conversation:** `ConversationSummary` ([src/digest.ts:402-411](../teamai-cli/src/digest.ts#L402)) holds the team's prompt total, token totals and per-user ranking. `summarizeConversation(teamStats)` ([src/digest.ts:426-449](../teamai-cli/src/digest.ts#L426)) builds it, or returns null when no user has reported a prompt or tokens. `formatTokenCount(n)` ([src/digest.ts:414-420](../teamai-cli/src/digest.ts#L414)) prints `12.3M`, `4.5K` or the plain number.
- **Trends:** `formatTrendLines(periods)` ([src/digest.ts:479-490](../teamai-cli/src/digest.ts#L479)) returns six lines, each `previous → current`: session success, average prompts, active duration, estimated request cost, cache read share and correction rate.
- **Callers:**
  - `generateDigest`: [src/index.ts:1444](../teamai-cli/src/index.ts#L1444) to [src/index.ts:1445](../teamai-cli/src/index.ts#L1445)

## doctor-agent-models.ts

- `aliasNamespaceNotes(ctx)` is called from `src/doctor.ts:1271` and from `doctor-agent-models.ts` itself.
- `loadFailure(aliases)` returns undefined when the aliases load and nothing is dropped; otherwise it returns the message that pull keeps the deployed copies of affected agents and skips them on push (src/doctor-agent-models.ts:172-182).
- `heldAgentNames(ctx)` returns the agents whose model cannot be resolved for at least one tool (src/doctor-agent-models.ts:95-104). Its caller is `doctor-delivery.ts:1488`.

Role (from index): doctor checks and notes on the model aliases agents use, and on alias namespace problems.

- **Source read:** for each `.yaml` item, `readFileSafe(item.sourcePath)`. [src/doctor-agent-models.ts:71](../teamai-cli/src/doctor-agent-models.ts#L71) to [src/doctor-agent-models.ts:72](../teamai-cli/src/doctor-agent-models.ts#L72)
- **Check name:** `CHECK_NAME = 'Agent model aliases can be resolved'`. [src/doctor-agent-models.ts:30](../teamai-cli/src/doctor-agent-models.ts#L30)
- **Per-run cache:** `views` is a `WeakMap` keyed by the doctor context, so the check, the delivery check and the notes share one load per run. [src/doctor-agent-models.ts:32](../teamai-cli/src/doctor-agent-models.ts#L32) to [src/doctor-agent-models.ts:33](../teamai-cli/src/doctor-agent-models.ts#L33)
- **Entries:** `buildAgentModelChecks(ctx, stage)` [src/doctor-agent-models.ts:114](../teamai-cli/src/doctor-agent-models.ts#L114); `agentModelNotes(ctx)` [src/doctor-agent-models.ts:193](../teamai-cli/src/doctor-agent-models.ts#L193).
- **Notes:** nothing is said while the aliases file cannot be read ([src/doctor-agent-models.ts:196](../teamai-cli/src/doctor-agent-models.ts#L196)). Otherwise an agent whose `model` is an alias is grouped with the agents that get the same rows. Each group becomes one note, `models: how model: <alias> resolves for agent(s) <names>:`, followed by one `<tools>: <row>` line per distinct row. A row reads `held, its copy is kept` when a tool cannot resolve the model, and names the copy the last pull deployed when that differs ([src/doctor-agent-models.ts:201-239](../teamai-cli/src/doctor-agent-models.ts#L201)). The aliases' own warnings follow ([src/doctor-agent-models.ts:223](../teamai-cli/src/doctor-agent-models.ts#L223)).
- **Callers:**
  - `buildAgentModelChecks`: [src/doctor.ts:1000](../teamai-cli/src/doctor.ts#L1000)
  - `agentModelNotes`: [src/doctor.ts:1272](../teamai-cli/src/doctor.ts#L1272); the import is at [src/doctor.ts:79](../teamai-cli/src/doctor.ts#L79)

## doctor-delivery.ts

- `readGateChecks(gates, held)` (src/doctor-delivery.ts:256-268) returns one doctor check per gate, named by `readGateCheckName`. The check passes when the verdict is `met`, warns when it is `unanswered`, and fails when it is `blocked`. Its fix text is the verdict's fix, empty when met.

- `buildSkillDirChecks` (src/doctor-delivery.ts:460) checks the writable skill locations, and compares them with the skill places recorded in the delivering checkout (`deliveringCheckoutRecord`). It returns no checks when no writable location exists.

Role (from index): doctor checks that compare what each tool was owed (skills, rules, agents, MCP) with what is on disk.

- **Skill discoverability:** `skillIsDiscoverable` reads `<skillDir>/SKILL.md` through `readFileSafe`. [src/doctor-delivery.ts:60](../teamai-cli/src/doctor-delivery.ts#L60) to [src/doctor-delivery.ts:61](../teamai-cli/src/doctor-delivery.ts#L61)
- **Delivered-file read:** each delivered target's `dest` is read with `readFileSafe`; a directory or a dangling link reads as `null`. [src/doctor-delivery.ts:793](../teamai-cli/src/doctor-delivery.ts#L793) to [src/doctor-delivery.ts:795](../teamai-cli/src/doctor-delivery.ts#L795)
- **Env shell:** the shell is `process.env.SHELL`. [src/doctor-delivery.ts:2446](../teamai-cli/src/doctor-delivery.ts#L2446). A user `env.sh` is read when inherited values exist. [src/doctor-delivery.ts:2526](../teamai-cli/src/doctor-delivery.ts#L2526) to [src/doctor-delivery.ts:2527](../teamai-cli/src/doctor-delivery.ts#L2527)
- **Fix text:** at most `MAX_NAMED_IN_FIX = 5` names are listed in a fix string, the rest are counted. [src/doctor-delivery.ts:85](../teamai-cli/src/doctor-delivery.ts#L85) to [src/doctor-delivery.ts:86](../teamai-cli/src/doctor-delivery.ts#L86)
- **Zcode probe:** `ZCODE_PROBE_TIMEOUT_MS = 10_000`. [src/doctor-delivery.ts:1175](../teamai-cli/src/doctor-delivery.ts#L1175)
- **Entries:** `buildDeliveryChecks` [src/doctor-delivery.ts:352](../teamai-cli/src/doctor-delivery.ts#L352), `buildSkillDirChecks` [src/doctor-delivery.ts:460](../teamai-cli/src/doctor-delivery.ts#L460), `buildRulesDeliveryChecks` [src/doctor-delivery.ts:752](../teamai-cli/src/doctor-delivery.ts#L752). Rules checks run only for the `doctor` stage. [src/doctor.ts:996](../teamai-cli/src/doctor.ts#L996)
- **Callers:**
  - `buildDeliveryChecks`: [src/doctor.ts:989](../teamai-cli/src/doctor.ts#L989)
  - `buildSkillDirChecks`: [src/doctor.ts:990](../teamai-cli/src/doctor.ts#L990)
  - `buildRulesDeliveryChecks`: [src/doctor.ts:996](../teamai-cli/src/doctor.ts#L996)

- `nameList(names)` (src/doctor-delivery.ts:248) joins names for a fix message: the first few, then `and N more`.
- `toolPathsDroppedKeyNotes(ctx)` (src/doctor-delivery.ts:306) gives one note per tool whose team `toolPaths` entry drops keys the default table provides. Such a drop silently disables that tool's surface (#1115), so the note is surfaced and never a failing check.
- `skillReadNotes(ctx)` (src/doctor-delivery.ts:601) gives notes for skills a tool reads only from a session started in one place (#1221).
- `buildRecordedPlaceChecks(ctx, resource)` (src/doctor-delivery.ts:672) checks, per tool, whether it reads the rules or instruction blocks teamai writes, and whether the last pull wrote them where it now takes them (#1221). `resource` is `rules` or `blocks`.
- `recordedPlaceNotes(ctx, resource)` (src/doctor-delivery.ts:714) gives the session-limited notes for the same rules or blocks (#1221).
- `buildAgentsDeliveryChecks(ctx)` (src/doctor-delivery.ts:1421) builds one delivery check per tool that receives agents, since an agent's `spec.targets` names the tools it is for (#624).
- `buildAgentPlaceChecks(ctx)` (src/doctor-delivery.ts:1603) checks, per tool, whether it reads the configured agents directory, and whether the last pull wrote there.
- `mcpTransportNotes(ctx)` (src/doctor-delivery.ts:1752) notes a team MCP server that a tool cannot use over its transport, such as an sse server for Muse Code or Pi. It is a note, not a failed delivery.
- `buildMcpDeliveryChecks(ctx)` (src/doctor-delivery.ts:1805) is the delivery check for team MCP servers. A team MCP file that does not parse, or that defines a server name twice, is not treated as a team with no MCP servers: the pull logs the reason once and changes nothing.
- `buildMcpReadFileChecks(ctx)` (src/doctor-delivery.ts:1944) covers CodeBuddy and WorkBuddy, which read only the first of their user MCP files that exists. teamai servers in a later file stay unloaded until a pull moves them (#993).
- `buildLocalAgentMcpLocationChecks(ctx)` (src/doctor-delivery.ts:2002) covers HTTP mode: project MCP servers the local agent recorded in `.mcp.json`, which the next sync moves to the tool's local scope (#915).
- `buildHookReadGateChecks(ctx)` (src/doctor-delivery.ts:2041) covers a tool that runs a project's hook file only in a trusted project (Muse Code in self mode). teamai's hooks there stay inert until the member trusts the project.
- `buildMcpReadGateChecks(ctx)` (src/doctor-delivery.ts:2072) covers a tool that reads a project's MCP file only after the member trusts the project or approves its servers (Codex #954).
- `buildMcpGitExcludeCheck(ctx)` (src/doctor-delivery.ts:2116) flags a project MCP config that holds a resolved `${VAR}` git would commit (#882). It is read-only.
- `buildEntryScopeKeyCheck(ctx)` (src/doctor-delivery.ts:2231) lists env, hook and MCP entries with a key to fix: `roles:` and `projects:` per-entry keys, and unknown keys (#707, #822). It is informational.
- `retiredBuiltinOverrideNotes(ctx)` (src/doctor-delivery.ts:2255) notes that a team timeout for the retired TodoWrite hook applies to nothing (#1788).
- `buildEntryResolutionChecks(ctx)` (src/doctor-delivery.ts:2275) is the failing check for hooks, model profiles and team secrets that do not resolve.
- `buildSecretValuesCheck(ctx)` (src/doctor-delivery.ts:2293) checks that the member's values for this team and machine can be read (#875).
- `entryNamespaceNotes(ctx)` (src/doctor-delivery.ts:2317) gives `doctor` info lines: which namespace entry replaces which root entry, and in legacy mode the names the root file repeats.
- `envLoaderNotes(ctx)` (src/doctor-delivery.ts:2441) gives info for a member whose shell runs no env loader (#1018): the team env does not reach that shell, though `env exec` does.
- `buildDocsCheck(ctx)` (src/doctor-delivery.ts:2677) compares the delivered set with `sharing.docs.localDir`, file by file, rather than asking each tool.
- `keptDocNotes(ctx)` (src/doctor-delivery.ts:2791) gives pull's info lines for files it keeps where the team removed a doc (#993, #915).
- `buildNamespaceNotes(ctx)` (src/doctor-delivery.ts:2857) gives info lines, not checks: each namespace skill, agent, rule or claudemd file that replaces a root item (#707), and in legacy mode the names the root file repeats.
- `buildInstructionDeliveryChecks(ctx)` (src/doctor-delivery.ts:2976) checks whether each installed tool can load this member's culture, claudemd and recall blocks (#945), not only whether a file was written.

## doctor-git-exclude.ts

Role (from index): doctor checks that delivered files are kept out of git as `sharing.gitExclude` says, read-only.

- **Per-run cache:** `inspections` is a `WeakMap` keyed by the doctor context, shared by checks and notes. [src/doctor-git-exclude.ts:37](../teamai-cli/src/doctor-git-exclude.ts#L37) to [src/doctor-git-exclude.ts:38](../teamai-cli/src/doctor-git-exclude.ts#L38)
- **Read-only contract:** the module header says no lock file and no `info/` are written. [src/doctor-git-exclude.ts:13](../teamai-cli/src/doctor-git-exclude.ts#L13) to [src/doctor-git-exclude.ts:16](../teamai-cli/src/doctor-git-exclude.ts#L16)
- **Failure check:** a check that cannot inspect the blocks reports `teamai could not check its git exclude blocks` with a fix. [src/doctor-git-exclude.ts:162](../teamai-cli/src/doctor-git-exclude.ts#L162)
- **Delivered checks:** with no project scope the result is `[]`. A failed inspection gives one failing check that carries the error, and an unreadable `sharing.gitExclude` gives one failing check that explains it. With the setting on, one check covers the blocks (a git failure, a file the block does not list, a rule that re-includes a delivered path, a damaged line, a checkout git cannot read) and one covers foreign files. With the setting off only the background-pull check remains. A failed last background pull adds its own check. [src/doctor-git-exclude.ts:152-238](../teamai-cli/src/doctor-git-exclude.ts#L152)
- **Doctor notes:** `localAgentGitExcludeNotes()` returns one `From a local agent sync (<at>): <message>` line per notice ([src/doctor-git-exclude.ts:257-261](../teamai-cli/src/doctor-git-exclude.ts#L257)). `deliveredGitExcludeNotes(ctx)` returns information lines for `doctor` only: the setting's source, an un-migrated layout, what git would see while the setting is off, what no pull changes (tracked delivered paths, stale lines, copies kept because the repository tracks them), and what background pulls reported. It returns `[]` with no project scope, and also when the inspection throws ([src/doctor-git-exclude.ts:269-272](../teamai-cli/src/doctor-git-exclude.ts#L269)).
- **Entries:** `buildDeliveredGitExcludeChecks(ctx)` [src/doctor-git-exclude.ts:152](../teamai-cli/src/doctor-git-exclude.ts#L152); `buildLocalAgentGitExcludeChecks()` takes one file read, no git. [src/doctor-git-exclude.ts:242](../teamai-cli/src/doctor-git-exclude.ts#L242) to [src/doctor-git-exclude.ts:244](../teamai-cli/src/doctor-git-exclude.ts#L244)
- **Kept tracked copies:** `keptTrackedCopies(projectRoot, delivered, listed)` ([src/doctor-git-exclude.ts:97](../teamai-cli/src/doctor-git-exclude.ts#L97), not exported) lists the files on this checkout's record that it no longer lists as delivered, unchanged since teamai wrote them and tracked by git. `inspectOnce` supplies it as `keptTracked` ([src/doctor-git-exclude.ts:87](../teamai-cli/src/doctor-git-exclude.ts#L87)). It runs one `git ls-files` with a 10 s timeout ([src/doctor-git-exclude.ts:110-114](../teamai-cli/src/doctor-git-exclude.ts#L110)) and returns `[]` when no candidate lies inside the project or git fails ([src/doctor-git-exclude.ts:108](../teamai-cli/src/doctor-git-exclude.ts#L108), [src/doctor-git-exclude.ts:114](../teamai-cli/src/doctor-git-exclude.ts#L114)).
- **Callers:**
  - `buildDeliveredGitExcludeChecks`: [src/doctor.ts:1007](../teamai-cli/src/doctor.ts#L1007)
  - `buildLocalAgentGitExcludeChecks`: [src/doctor.ts:1008](../teamai-cli/src/doctor.ts#L1008)

## doctor-sandboxes.ts

Role (from index): doctor checks for each sandbox entry of the drivers in use: its profile, provider, and whether this machine can start it.

- **Drivers in use:** the default driver from `resolveDefaultDriver`, plus each driver named under `workflows.drivers` in the local config. [src/doctor-sandboxes.ts:8](../teamai-cli/src/doctor-sandboxes.ts#L8) to [src/doctor-sandboxes.ts:12](../teamai-cli/src/doctor-sandboxes.ts#L12)
- **Doctor only:** the checks are built only for `doctor`, because each opens the sandbox runtime. [src/doctor-sandboxes.ts:15](../teamai-cli/src/doctor-sandboxes.ts#L15) to [src/doctor-sandboxes.ts:19](../teamai-cli/src/doctor-sandboxes.ts#L19)
- **Result:** a profile that is not located fails with the locator's message. A located profile gets a check that runs `canStart()`. [src/doctor-sandboxes.ts:23](../teamai-cli/src/doctor-sandboxes.ts#L23) to [src/doctor-sandboxes.ts:37](../teamai-cli/src/doctor-sandboxes.ts#L37)
- **Callers:**
  - `buildSandboxProfileChecks`: [src/doctor.ts:999](../teamai-cli/src/doctor.ts#L999)

## doctor-scorers.ts

Role (from index): doctor notes on scoring in this scope: isolation, session judging policy, and whether judge tools can run each scorer.

- **Cache reads:** the cached scorer names and definitions come from `scorers/cache.js`. [src/doctor-scorers.ts:2](../teamai-cli/src/doctor-scorers.ts#L2). The loop checks each cached scorer with a model. [src/doctor-scorers.ts:66](../teamai-cli/src/doctor-scorers.ts#L66) to [src/doctor-scorers.ts:69](../teamai-cli/src/doctor-scorers.ts#L69)
- **Dry run:** the notes are dry-run, so no cache changes. [src/doctor-scorers.ts:96](../teamai-cli/src/doctor-scorers.ts#L96)
- **Entry:** `scorerNotes(localConfig, { resolveTool })`. [src/doctor-scorers.ts:98](../teamai-cli/src/doctor-scorers.ts#L98)
- **Callers:**
  - `scorerNotes`: [src/doctor.ts:1263](../teamai-cli/src/doctor.ts#L1263) to [src/doctor.ts:1274](../teamai-cli/src/doctor.ts#L1274)

## doctor.ts

- **`formatCheckResult(check)`** (src/doctor.ts:1167-1172) prints `  ✔ <name>` for a check that passes with no warning. A warning is marked `⚠` and a failure `✖`. When the check has a fix, a `    → <fix>` line follows.

Role (from index): `teamai doctor` orchestration: resolves the doctor context, builds the check list, runs it and formats each result.

- **Entries:** `resolveDoctorContext(options)` [src/doctor.ts:787](../teamai-cli/src/doctor.ts#L787) returns `null` when TeamAI is not initialised. `buildChecks(ctx, stage)` [src/doctor.ts:857](../teamai-cli/src/doctor.ts#L857); `runChecks(...)` [src/doctor.ts:1120](../teamai-cli/src/doctor.ts#L1120).
- **Stage gating:** rules, agents, instruction and sandbox checks run only at stage `doctor`. [src/doctor.ts:996](../teamai-cli/src/doctor.ts#L996) to [src/doctor.ts:999](../teamai-cli/src/doctor.ts#L999)
- **Lock files:** the check named `No lock files are left behind by dead processes` reports leftovers. [src/doctor.ts:966](../teamai-cli/src/doctor.ts#L966) to [src/doctor.ts:969](../teamai-cli/src/doctor.ts#L969). The run removes them and logs the count. [src/doctor.ts:1229](../teamai-cli/src/doctor.ts#L1229) to [src/doctor.ts:1231](../teamai-cli/src/doctor.ts#L1231)
- **Legacy files:** the project scope lists the hook index and the package lock `<root>/.teamai/teamai.lock` as legacy files. [src/doctor.ts:1092](../teamai-cli/src/doctor.ts#L1092) to [src/doctor.ts:1094](../teamai-cli/src/doctor.ts#L1094)
- **Settings read:** a settings file is read only after `pathExists`. [src/doctor.ts:576](../teamai-cli/src/doctor.ts#L576) to [src/doctor.ts:578](../teamai-cli/src/doctor.ts#L578)
- **Callers:**
  - `resolveDoctorContext`, `buildChecks`, `runChecks`: [src/pull.ts:4709](../teamai-cli/src/pull.ts#L4709) to [src/pull.ts:4710](../teamai-cli/src/pull.ts#L4710)
  - `buildChecks`: [src/doctor.ts:1250](../teamai-cli/src/doctor.ts#L1250)

- **Exports not described above:** `CheckSource`, `'local' | 'provider'` (src/doctor.ts:91), `DoctorContext`, an interface (:129), `CheckOutcome`, `boolean | 'warn'` (:163), and `CheckResult`, a union type (:166).

## driver-identity.ts

Role (from index): identity of a workflow driver (kind, machine, workspace) stored with each lease, and the test for whether two identities are the same driver.

- **Shape:** `DriverSchema` is `{ kind, machine, workspace }`. [src/driver-identity.ts:6](../teamai-cli/src/driver-identity.ts#L6)
- **Identity:** `driverIdentity(kind, workspace)` takes the host name (`'unknown'` on error) and the resolved workspace path. [src/driver-identity.ts:9](../teamai-cli/src/driver-identity.ts#L9) to [src/driver-identity.ts:18](../teamai-cli/src/driver-identity.ts#L18)
- **Equality:** `sameDriver` compares kind, machine and workspace. [src/driver-identity.ts:22](../teamai-cli/src/driver-identity.ts#L22) to [src/driver-identity.ts:23](../teamai-cli/src/driver-identity.ts#L23)
- **Callers:**
  - `driverIdentity`: [src/session-flow/finished-sessions.ts:461](../teamai-cli/src/session-flow/finished-sessions.ts#L461) to [src/session-flow/finished-sessions.ts:462](../teamai-cli/src/session-flow/finished-sessions.ts#L462)
  - `sameDriver`: [src/workflow/workspace.ts:966](../teamai-cli/src/workflow/workspace.ts#L966) to [src/workflow/workspace.ts:967](../teamai-cli/src/workflow/workspace.ts#L967)

## bundled-runtime.ts

- **`queryGitInstallPath()`** (`src/bundled-runtime.ts:156`): reads Git for Windows' install path from the machine-wide registry (HKLM) by running `reg.exe`. Returns `null` when the query throws or its output has no `InstallPath` value, so an unreadable registry means no extra candidate.
- **`findGitBashWindows(...)`** (`src/bundled-runtime.ts:183`): finds the Git Bash exe on Windows. It first checks `Git\bin\bash.exe` under `ProgramFiles` and `ProgramFiles(x86)`, and `Programs\Git\bin\bash.exe` under `LOCALAPPDATA` and the home folder's `AppData\Local`; then the HKLM `GitForWindows` `InstallPath` covers a custom install path. Returns the exe path, or `null` when Git is not found.
- **WMI and PATH** (`src/bundled-runtime.ts:257-260`): the code's comment says a process created through WMI inherits the provider's environment, so the PATH that ran `teamai` never reaches a session-start pull that WMI spawns. The source does not show the WMI runtime, so this is the comment's claim, not a checked behaviour.

- `resolveWorkbuddyNode()` returns `null` when no WorkBuddy `node` binary is found under its version directories (src/bundled-runtime.ts:84-88).
Role (from index): finds the Node and shell that GUI tools bundle and puts them on PATH for hook commands.

- **Caches (in process):** `_wbShellCache` and `_cbShellCache`, with `resetBundledRuntimeCache` clearing them. It has no production caller: the only reference outside tests is `_resetShellCache` in `src/builtin-hooks.ts:79-82`, which is itself marked test-only. [src/bundled-runtime.ts:26](../teamai-cli/src/bundled-runtime.ts#L26) to [src/bundled-runtime.ts:32](../teamai-cli/src/bundled-runtime.ts#L32)
- **Version dirs:** `workbuddyVersionDirs(runtime)` looks under `WORKBUDDY_CONFIG_DIR`, `~/.workbuddy` and `~/.workbuddy-ai`, at `binaries/<runtime>/versions`, newest first. [src/bundled-runtime.ts:59](../teamai-cli/src/bundled-runtime.ts#L59) to [src/bundled-runtime.ts:73](../teamai-cli/src/bundled-runtime.ts#L73). Only names matching `VERSION_DIR` count. [src/bundled-runtime.ts:57](../teamai-cli/src/bundled-runtime.ts#L57)
- **WorkBuddy Node:** the node binary is the first version dir that has one. [src/bundled-runtime.ts:87](../teamai-cli/src/bundled-runtime.ts#L87)
- **CodeBuddy Node:** scans the home folder for `.codebuddy-server*` and checks `bin/stable-*/node`. [src/bundled-runtime.ts:94](../teamai-cli/src/bundled-runtime.ts#L94) to [src/bundled-runtime.ts:116](../teamai-cli/src/bundled-runtime.ts#L116)
- **WorkBuddy shell (Windows):** looks for `sh.exe` in the first PortableGit version. [src/bundled-runtime.ts:127](../teamai-cli/src/bundled-runtime.ts#L127) to [src/bundled-runtime.ts:147](../teamai-cli/src/bundled-runtime.ts#L147)
- **CodeBuddy shell:** Git Bash on Windows, else `null`. [src/bundled-runtime.ts:220](../teamai-cli/src/bundled-runtime.ts#L220) to [src/bundled-runtime.ts:225](../teamai-cli/src/bundled-runtime.ts#L225)
- **PATH change:** `ensureBundledRuntimeOnPath` does nothing off Windows, or when `git` already resolves. It prepends or appends the bundled `cmd` folders that exist, then rewrites `process.env.PATH`. [src/bundled-runtime.ts:272](../teamai-cli/src/bundled-runtime.ts#L272) to [src/bundled-runtime.ts:298](../teamai-cli/src/bundled-runtime.ts#L298)
- **WorkBuddy's hook shell:** `BUNDLED_SHELLS` (`src/bundled-runtime.ts:306-309`) lists WorkBuddy and CodeBuddy, the tools whose `hooks.shell` is `bundled`. WorkBuddy's built-in hook commands take the wrapper form with the `PATH="$HOME/.teamai/bin:$PATH"` prefix (`src/builtin-hooks.ts:610-616`, `:405-414`), and so do `dsh` and CodeBuddy off Windows. Whether a WorkBuddy hook subprocess lacks the user's PATH is host runtime behaviour that this repo does not show.
- **Shell lookup:** `bundledShellFor(tool)` returns the shell for a tool's base, or `null`. [src/bundled-runtime.ts:319](../teamai-cli/src/bundled-runtime.ts#L319) to [src/bundled-runtime.ts:320](../teamai-cli/src/bundled-runtime.ts#L320)
- **Caller:** [src/builtin-hooks.ts:216](../teamai-cli/src/builtin-hooks.ts#L216), in `if (bundledShellFor(tool)) return true;`.
- **Callers of the other helpers:** `ensureBundledRuntimeOnPath` at [src/index.ts:2714](../teamai-cli/src/index.ts#L2714), with its import at [src/index.ts:7](../teamai-cli/src/index.ts#L7); `resolveWorkbuddyNode` and `resolveCodebuddyNode` from [src/builtin-hooks.ts:162](../teamai-cli/src/builtin-hooks.ts#L162).

## dry-run-guard.ts
- `dryRunRefusal` refuses every command not in `DRY_RUN_PREVIEW`, plus `ci extract-mr --output` and the `import` sources in the decision below; a listed command passes (src/dry-run-guard.ts:197-220).

Role (from index): refuses `--dry-run` on commands that are not on the preview allowlist.

- **Allowlist:** `DRY_RUN_PREVIEW` is a `Set` of command paths. [src/dry-run-guard.ts:14](../teamai-cli/src/dry-run-guard.ts#L14)
- **Membership:** `status` is in the set ([src/dry-run-guard.ts:18](../teamai-cli/src/dry-run-guard.ts#L18)), so `dryRunRefusal('status')` returns `undefined`.
- **Temp-folder caches:** a dry run does not change caches in the temporary directory. [src/dry-run-guard.ts:7](../teamai-cli/src/dry-run-guard.ts#L7) to [src/dry-run-guard.ts:8](../teamai-cli/src/dry-run-guard.ts#L8)
- **Refusal text:** `noDryRunPreview(command)` returns `teamai <command> has no --dry-run preview, nothing was run`. [src/dry-run-guard.ts:192](../teamai-cli/src/dry-run-guard.ts#L192) to [src/dry-run-guard.ts:193](../teamai-cli/src/dry-run-guard.ts#L193)
- **Decision:** `dryRunRefusal(command)` builds the command path from its parents. It refuses `ci extract-mr --output`. It refuses `import --from-iwiki` unless `--from-org`, `--from-repo` or `--from-repo-list` is given, and `import --from-tools` or `--from-claude` only when none of those is given and neither `--from-mr` nor `--dir` is given. [src/dry-run-guard.ts:197](../teamai-cli/src/dry-run-guard.ts#L197) to [src/dry-run-guard.ts:216](../teamai-cli/src/dry-run-guard.ts#L216). Any other path not in the allowlist is refused. [src/dry-run-guard.ts:219](../teamai-cli/src/dry-run-guard.ts#L219)
- **Callers:**
  - `dryRunRefusal`: [src/index.ts:155](../teamai-cli/src/index.ts#L155) to [src/index.ts:157](../teamai-cli/src/index.ts#L157)
  - `noDryRunPreview`: [src/init.ts:1577](../teamai-cli/src/init.ts#L1577) to [src/init.ts:1578](../teamai-cli/src/init.ts#L1578)

## dsh-hooks.ts

- `isDshInstalled()` is true when the DSH tool home exists (src/dsh-hooks.ts:29-31).
- `resolveDshHookConfigPath()` (src/dsh-hooks.ts:33-35) is `hooks.json` in `<host home>/.teamai/dsh/`, the folder `hookAdapterDir('dsh-hooks')` returns (src/locate.ts:1538-1539). The patch file `cordis.patch.yml` sits in the same folder (`resolveDshPatchPath`, src/dsh-hooks.ts:42-44).

Role (from index): bridge for DeepSeek Harness: writes Claude-compatible hook config and mounts the DSH hook plugin.

- **Constants:** `DSH_HOOK_CONFIG_FILE = 'hooks.json'`, `DSH_PATCH_FILE = 'cordis.patch.yml'`, `DSH_HOOK_PLUGIN_ID = 'teamai-hooks-claude-code'`, `DSH_HOOK_PLUGIN_PACKAGE`. [src/dsh-hooks.ts:20](../teamai-cli/src/dsh-hooks.ts#L20) to [src/dsh-hooks.ts:23](../teamai-cli/src/dsh-hooks.ts#L23)
- **Patch read:** `mountDshHooks` reads the patch file under the DSH home. [src/dsh-hooks.ts:61](../teamai-cli/src/dsh-hooks.ts#L61) to [src/dsh-hooks.ts:63](../teamai-cli/src/dsh-hooks.ts#L63)
- **Mounted check:** `isDshHooksMounted(configPath)` parses the patch file (empty when unreadable). [src/dsh-hooks.ts:110](../teamai-cli/src/dsh-hooks.ts#L110) to [src/dsh-hooks.ts:113](../teamai-cli/src/dsh-hooks.ts#L113)
- **Skip rules:** `reconcileDshHooks` returns nothing and does not read `DSH_PERMISSION_MODE`. Its caller reconciles DSH only when DSH is installed or on `removeAll` ([src/hooks.ts:4425](../teamai-cli/src/hooks.ts#L4425)), and skips it when the built-in hooks are already installed ([src/hooks.ts:4426](../teamai-cli/src/hooks.ts#L4426); `skipInstalled` at [src/hooks.ts:4204](../teamai-cli/src/hooks.ts#L4204)).
- **Sandbox note:** `dshSandboxNote` returns the warning that `teamai doctor` shows ([src/doctor.ts:1282](../teamai-cli/src/doctor.ts#L1282)) when DSH is installed and not excluded, unless `DSH_PERMISSION_MODE` is `danger-full-access` ([src/dsh-hooks.ts:127](../teamai-cli/src/dsh-hooks.ts#L127) to [src/dsh-hooks.ts:135](../teamai-cli/src/dsh-hooks.ts#L135)). The warning says that DSH's sandbox, rooted where dsh starts, stops the session-start sync and usage tracking from writing teamai's state unless that directory is the home directory. The code states this in a comment and in the warning; how DSH enforces its sandbox is not in the code.
- **Entry:** `reconcileDshHooks(...)` applies to the user's DSH installation even under a project-scoped team config. [src/dsh-hooks.ts:150](../teamai-cli/src/dsh-hooks.ts#L150) to [src/dsh-hooks.ts:153](../teamai-cli/src/dsh-hooks.ts#L153)
- **Home patch:** `resolveDshHomePatchPath()` ([src/dsh-hooks.ts:49-51](../teamai-cli/src/dsh-hooks.ts#L49)) is `cordis.patch.yml` in DSH's own home (`toolHome('dsh')`), the list dsh applies on every boot. `mountDshHooks` ([src/dsh-hooks.ts:61-62](../teamai-cli/src/dsh-hooks.ts#L61)) writes teamai's row there, and `reconcileDshHooks` uses the same path in its log lines ([src/dsh-hooks.ts:167](../teamai-cli/src/dsh-hooks.ts#L167), [src/dsh-hooks.ts:173-176](../teamai-cli/src/dsh-hooks.ts#L173)).
- **Options:** `DshHookReconcileOptions` ([src/dsh-hooks.ts:137-144](../teamai-cli/src/dsh-hooks.ts#L137)) is the options of `reconcileDshHooks`: `manifestPath` (omitted, it reconciles the built-in hooks alone), `removeAll`, `builtinOverride`, and `heldTeamHookIds` (the team hook ids a workspace holds back, kept as installed, #913). `reconcileDshHooks` passes all four to `reconcileHooks` ([src/dsh-hooks.ts:160-165](../teamai-cli/src/dsh-hooks.ts#L160)).
- **Callers:**
  - `reconcileDshHooks`: [src/uninstall.ts:3093](../teamai-cli/src/uninstall.ts#L3093) to [src/uninstall.ts:3094](../teamai-cli/src/uninstall.ts#L3094); [src/hooks.ts:4427](../teamai-cli/src/hooks.ts#L4427)
  - `isDshHooksMounted`: [src/doctor-delivery.ts:1295](../teamai-cli/src/doctor-delivery.ts#L1295), [src/instruction-targets.ts:301](../teamai-cli/src/instruction-targets.ts#L301), [src/uninstall.ts:583](../teamai-cli/src/uninstall.ts#L583)

## enrich-with-ai.ts

- `describeEvidenceManifest` is called from `src/codebase-extract.ts` and `src/enrich-with-ai.ts` (its own file).
Role (from index): groups code facts by top-level module, builds each module's brief, builds the fallback component manifest, and writes the enrichment result.

- **Grouping:** `groupFactsByModule(facts)` (exported, src/enrich-with-ai.ts:123) groups non-relation facts by top-level directory. [src/enrich-with-ai.ts:122](../teamai-cli/src/enrich-with-ai.ts#L122) to [src/enrich-with-ai.ts:123](../teamai-cli/src/enrich-with-ai.ts#L123)
- **Import to module:** `resolveImportToModule(importerFile, importPath)` (`src/enrich-with-ai.ts:92`) maps a relative import to the first segment of its path under the repo root. It returns `undefined` when the path climbs above the root (`..`, `:100`), so `../../secret` from `src/a.ts` gives `undefined`. A dot-separated Python import maps to its first segment (`:106-108`).
- **Brief:** `moduleBrief` (`src/enrich-with-ai.ts:61-72`) lists at most 10 components (`:62`) and 15 files (`:64`); the module name is cut to 200 characters by `sanitizeForPrompt` (`:49-51`, `:67`). The interface summary is not capped (`:63`, `:70`). No cap covers the total of all briefs: `plan` returns every module with at least 5 facts (`:374-381`, `qualifyingModules` at `:214-215`).
- **Fallback manifest:** `buildFallbackManifest(ctx)` builds the component list when the AI manifest is not used. It returns null when no module or component name passes `isSafeSlug` (`src/enrich-with-ai.ts:159-167`); otherwise the components are the module names, or the component names when there are no modules (`:165`). [src/enrich-with-ai.ts:152](../teamai-cli/src/enrich-with-ai.ts#L152) to [src/enrich-with-ai.ts:154](../teamai-cli/src/enrich-with-ai.ts#L154)
- **Result write:** `writeEnrichResult(result, evidenceDir)` is exported (`src/enrich-with-ai.ts:305`) and writes the manifest, then `_domains.json` in the evidence folder. [src/enrich-with-ai.ts:303](../teamai-cli/src/enrich-with-ai.ts#L303) to [src/enrich-with-ai.ts:306](../teamai-cli/src/enrich-with-ai.ts#L306), [src/enrich-with-ai.ts:315](../teamai-cli/src/enrich-with-ai.ts#L315)
- **Manifest write:** `writeManifest` creates the folder and writes `_manifest.json`. [src/enrich-with-ai.ts:531](../teamai-cli/src/enrich-with-ai.ts#L531) to [src/enrich-with-ai.ts:534](../teamai-cli/src/enrich-with-ai.ts#L534)
- **Caches:** `indicesDirOf` returns the codebase's `.indices` folder under `evidence/code/<project>/` when `facts-cache.json` is there, else the teamwiki's `.indices`, else `undefined`. [src/enrich-with-ai.ts:338](../teamai-cli/src/enrich-with-ai.ts#L338) to [src/enrich-with-ai.ts:347](../teamai-cli/src/enrich-with-ai.ts#L347)
- **Export:** `CodebaseEnrich = { targetOf, plan, repliesOf, summary, write }`. [src/enrich-with-ai.ts:466](../teamai-cli/src/enrich-with-ai.ts#L466)
- **Target:** `CodebaseEnrich.targetOf` refuses, with `{ ok: false, message }`, a codebase whose path under `<wikiRoot>/evidence/code` escapes that folder (`assertWithinRoot`, [src/enrich-with-ai.ts:331](../teamai-cli/src/enrich-with-ai.ts#L331) to [src/enrich-with-ai.ts:333](../teamai-cli/src/enrich-with-ai.ts#L333)). Otherwise it returns `{ ok: true, target: { project, wikiRoot } }` with `wikiRoot` resolved ([src/enrich-with-ai.ts:336](../teamai-cli/src/enrich-with-ai.ts#L336)). `DeepEnrich.targetOf` is a separate function, with a `maxModules` flag too ([src/deep-enrich.ts:1111](../teamai-cli/src/deep-enrich.ts#L1111)).
- **Replies:** `CodebaseEnrich.repliesOf` returns `{ ok: false }` with `--results is not JSON. Pass the results of the modules step.` for non-JSON input ([src/enrich-with-ai.ts:402](../teamai-cli/src/enrich-with-ai.ts#L402)), and `{ ok: false }` with the schema message when the JSON is not the modules-step results ([src/enrich-with-ai.ts:407](../teamai-cli/src/enrich-with-ai.ts#L407)). Otherwise it returns `{ ok: true, replies }`, each reply carrying the module's `text` and `failure` ([src/enrich-with-ai.ts:409](../teamai-cli/src/enrich-with-ai.ts#L409) to [src/enrich-with-ai.ts:412](../teamai-cli/src/enrich-with-ai.ts#L412)).
- **Reply shape:** on success `CodebaseEnrich.repliesOf` returns `{ ok: true, replies }`; each reply is `{ name, text, failure }`, with `text` and `failure` set to `''` when the module's outputs lack them (src/enrich-with-ai.ts:409-412).
- **Callers:**
  - `writeManifest`, `buildFallbackManifest`, `groupFactsByModule`: [src/codebase-extract.ts:1142](../teamai-cli/src/codebase-extract.ts#L1142) to [src/codebase-extract.ts:1151](../teamai-cli/src/codebase-extract.ts#L1151)
  - `writeEnrichResult`: [src/enrich-with-ai.ts:459](../teamai-cli/src/enrich-with-ai.ts#L459) (in-file)

## env-advisories.ts

Role (from index): advisories about the scope's env and team secrets, printed by pull, doctor, `mcp list` and `env list`.

- **Type:** `EnvAdvisory` has four kinds: `missing-secret`, `kept-entry`, `secret-also-variable` and `ignored-export` ([src/env-advisories.ts:17-32](../teamai-cli/src/env-advisories.ts#L17)).
- **Empty results:** `envAdvisories` returns `[]` when the team env does not resolve or the declarations failed to read ([src/env-advisories.ts:46](../teamai-cli/src/env-advisories.ts#L46), [:50](../teamai-cli/src/env-advisories.ts#L50)). With no declarations it returns only the `ignored-export` advisories (:54).
- **Branches:** otherwise it adds a `missing-secret` advisory for each declared secret in the `missing` state, with its url, the team MCP servers that use it and any unset reference (:68-78); a `kept-entry` advisory for each MCP entry an earlier pull kept, when a team config is given (:93-98); a `secret-also-variable` advisory for each variable whose name is a declared secret (:101-103); then the `ignored-export` advisories (:105).
- **Entry:** `envAdvisories(localConfig, teamConfig, teamEnv)`. [src/env-advisories.ts:41](../teamai-cli/src/env-advisories.ts#L41)
- **Output:** `reportMissingSecrets` logs a warning for each missing-secret advisory. [src/env-advisories.ts:108](../teamai-cli/src/env-advisories.ts#L108) to [src/env-advisories.ts:111](../teamai-cli/src/env-advisories.ts#L111)
- **Text:** `describeEnvAdvisory(advisory)` (`src/env-advisories.ts:141`) returns the line a command prints for an advisory, and never a value. A server list, when present, prefixes it (`:144`). A `missing-secret` with a reference says `X reads V, which is not set`, then suggests setting V or running `teamai env set X` to replace the reference (`:147-150`). One without a reference says `X is not set` and names `teamai env set X`, with its URL in parentheses when there is one (`:152-154`). The other kinds have their own lines from `:157`.
- **Callers:**
  - `envAdvisories`: [src/doctor.ts:1277](../teamai-cli/src/doctor.ts#L1277), `src/pull.ts:5042` (pull logs each advisory it returns, with `describeEnvAdvisory`)
  - `reportMissingSecrets`: [src/env-commands.ts:13](../teamai-cli/src/env-commands.ts#L13) (import)

## env-commands.ts

- `envSet` accepts a reserved team env name and logs a warning for it, then continues (src/env-commands.ts:89-91).

Role (from index): `teamai env` list, set, unset, add and remove; values are masked unless revealed.

- **Listing:** `envList` resolves the team env read-only and warns about reserved names. [src/env-commands.ts:34](../teamai-cli/src/env-commands.ts#L34) to [src/env-commands.ts:44](../teamai-cli/src/env-commands.ts#L44)
- **Set and unset:** `envSet` [src/env-commands.ts:80](../teamai-cli/src/env-commands.ts#L80); `envUnset` [src/env-commands.ts:198](../teamai-cli/src/env-commands.ts#L198). The value file is chosen by `valuesFile(localConfig, global)`. [src/env-commands.ts:153](../teamai-cli/src/env-commands.ts#L153). The store is read before the value is asked for, so an unusable store fails first. [src/env-commands.ts:154](../teamai-cli/src/env-commands.ts#L154)
- **Refresh before an edit:** `refreshTeamRepo` in `src/env-commands.ts:748` is a different function from the pull's `refreshTeamRepo` (`src/pull.ts:174`). It runs before an add (`src/env-commands.ts:461`) and a remove (`src/env-commands.ts:628`), and returns at once in self mode (`:749`). Otherwise it calls `pullRepo(localPath)` with no timeout option (`:753`), so any time limit sits inside `pullRepo`. A failed pull only warns and the edit goes on, unless `--project` is set: then the edit is refused (`:765-777`). A detached-pull error refuses the edit at any scope (`:758-762`).
- **Where a value goes:** `envSet` takes no namespace. Without `--global` the value goes to the team's secrets file, `getTeamSecretsPath` (`src/secret-store.ts:63`); with `--global` it goes to the machine secrets file, `getMachineSecretsPath` (`src/secret-store.ts:145`). A namespace's env file (`env/<ns>/env.yaml`) is resolved by `entryFileIn` (`src/env-commands.ts:836`), which `envSet` does not call.
- **Warning:** a variable that reads from the shell warns when that shell variable is unset. [src/env-commands.ts:178](../teamai-cli/src/env-commands.ts#L178) to [src/env-commands.ts:180](../teamai-cli/src/env-commands.ts#L180)
- **Removing a secret:** `removeSecret` (`src/env-commands.ts:681`) removes every declaration of the key from one secrets file (the comment at `:693` says so). It returns `absent` when the file does not declare the key (`:691`), `reported` when the file does not parse (`readSecretsFileForEdit`, `:806-813`, prints the reason through `fail` at `:414` and returns null), and `removed` otherwise. On a dry run it writes nothing. Callers: `src/env-commands.ts:635`, `:647`, `:658`.
- **Failure:** a `NotInitializedError` is swallowed only in the scope lookup; other errors rethrow. [src/env-commands.ts:279](../teamai-cli/src/env-commands.ts#L279) to [src/env-commands.ts:281](../teamai-cli/src/env-commands.ts#L281)
- **Reserved names:** [src/env-commands.ts:41](../teamai-cli/src/env-commands.ts#L41)
- **Callers:**
  - `envList`: [src/index.ts:804](../teamai-cli/src/index.ts#L804) to [src/index.ts:806](../teamai-cli/src/index.ts#L806)
  - `envSet`: [src/index.ts:851](../teamai-cli/src/index.ts#L851) to [src/index.ts:853](../teamai-cli/src/index.ts#L853)

## env-exec.ts

Role (from index): `teamai env exec`: runs a command with the scope's env overlay and a signal policy.

- **Signals:** `FORWARDED_SIGNALS` (SIGTERM, SIGHUP) go to teamai alone and are passed on. [src/env-exec.ts:41](../teamai-cli/src/env-exec.ts#L41) to [src/env-exec.ts:42](../teamai-cli/src/env-exec.ts#L42). `TERMINAL_SIGNALS` (SIGINT, SIGQUIT) are ignored when teamai shares the terminal's foreground group. [src/env-exec.ts:44](../teamai-cli/src/env-exec.ts#L44) to [src/env-exec.ts:51](../teamai-cli/src/env-exec.ts#L51)
- **Inherited env:** `inheritedEnvironment` builds the table from `process.env`. [src/env-exec.ts:195](../teamai-cli/src/env-exec.ts#L195) to [src/env-exec.ts:196](../teamai-cli/src/env-exec.ts#L196)
- **Entry:** `envExec(words, options, cwd)`. [src/env-exec.ts:87](../teamai-cli/src/env-exec.ts#L87). `stepEnvironment` is the step variant. [src/env-exec.ts:414](../teamai-cli/src/env-exec.ts#L414)
- **Signal policy:** `CommandSignalPolicy` is `{ forwarded, ignored }`, returned by `commandSignalPolicy(reachesCommand)`. When the terminal reaches the command, teamai ignores the terminal signals; otherwise it forwards them too ([src/env-exec.ts:54](../teamai-cli/src/env-exec.ts#L54) to [src/env-exec.ts:65](../teamai-cli/src/env-exec.ts#L65)).
- **Terminal check:** `terminalReachesCommand()` is true on Windows, and elsewhere when teamai's process group is the terminal's foreground group ([src/env-exec.ts:74](../teamai-cli/src/env-exec.ts#L74) to [src/env-exec.ts:80](../teamai-cli/src/env-exec.ts#L80)).
- **Outcome:** `ExecOutcome` is either an exit code or the signal that ended the command ([src/env-exec.ts:37](../teamai-cli/src/env-exec.ts#L37) to [src/env-exec.ts:39](../teamai-cli/src/env-exec.ts#L39)). `exitLike` sets teamai's exit code to that code, or to 128 plus the signal number ([src/env-exec.ts:127](../teamai-cli/src/env-exec.ts#L127) to [src/env-exec.ts:135](../teamai-cli/src/env-exec.ts#L135)).
- **PATH:** `withRunningCli(env)` puts `runningCliBin()` first on PATH, so a command that runs `teamai` reaches the running CLI; without a bin it returns `env` unchanged ([src/env-exec.ts:438](../teamai-cli/src/env-exec.ts#L438) to [src/env-exec.ts:446](../teamai-cli/src/env-exec.ts#L446)).
- **Callers of `commandSignalPolicy`:** the local driver (src/workflow/drivers/local/local-driver.ts:1502, :1577). Other modules do not call it.
- **Wrapper folder (written on use):** when an entry path exists, `stepEnvironment`'s helper writes a `teamai` shell wrapper (and `teamai.cmd` on Windows) into `os.tmpdir()/teamai-cli-<12 hex>`. It writes a temporary file and renames it, and skips a file that already exists. [src/env-exec.ts:456](../teamai-cli/src/env-exec.ts#L456) to [src/env-exec.ts:471](../teamai-cli/src/env-exec.ts#L471)
- **Callers:**
  - `envExec`: [src/index.ts:870](../teamai-cli/src/index.ts#L870) to [src/index.ts:874](../teamai-cli/src/index.ts#L874)
  - `stepEnvironment`: [src/scorers/check-run.ts:24](../teamai-cli/src/scorers/check-run.ts#L24) to [src/scorers/check-run.ts:25](../teamai-cli/src/scorers/check-run.ts#L25); import in [src/workflow/drivers/local/local-driver.ts:7](../teamai-cli/src/workflow/drivers/local/local-driver.ts#L7)

## env-listing.ts

Role (from index): builds one scope's env listing for `env list`, never the secret value.

- **Entry:** `envListing(teamEnv, options)`, with `reveal` and `verbose` options. [src/env-listing.ts:36](../teamai-cli/src/env-listing.ts#L36) to [src/env-listing.ts:37](../teamai-cli/src/env-listing.ts#L37)
- **Callers:**
  - `envListing`: [src/env-commands.ts:50](../teamai-cli/src/env-commands.ts#L50), in `envList` ([src/env-commands.ts:34](../teamai-cli/src/env-commands.ts#L34)), which the CLI registers at [src/index.ts:805](../teamai-cli/src/index.ts#L805) and [src/index.ts:814](../teamai-cli/src/index.ts#L814); and [src/status.ts:480](../teamai-cli/src/status.ts#L480) to [src/status.ts:481](../teamai-cli/src/status.ts#L481)

## env-reserved.ts
- `reservedTeamEnvKeys(keys)` has no caller outside `env-reserved.ts`; `reservedTeamEnvWarning` is its only user.

Role (from index): env names a team value may not set, because teamai uses them for paths and shell routing.

- **Folder names:** `FOLDER_DIR_NAMES` combines `WORKFLOW_DIR_ENV` and the path variables. [src/env-reserved.ts:9](../teamai-cli/src/env-reserved.ts#L9)
- **Reserved list:** `TEAM_ENV_RESERVED_NAMES` holds `BASH_ENV`, `ENV`, `ZDOTDIR`, `HOME`, `PWD`, `PROMPT_COMMAND`, `BASH_VERSION`, `BASH_VERSINFO`, `ZSH_VERSION`, `PIPESTATUS`, `IFS`, `SHELLOPTS`, `BASHOPTS`, `UID`, `EUID`, `PPID`, the zsh hook arrays `chpwd_functions`, `precmd_functions`, `preexec_functions`, `periodic_functions`, `zshaddhistory_functions`, `zshexit_functions` and `zsh_directory_name_functions`, plus the names in `FOLDER_DIR_NAMES`. [src/env-reserved.ts:17](../teamai-cli/src/env-reserved.ts#L17) to [src/env-reserved.ts:23](../teamai-cli/src/env-reserved.ts#L23)
- **Check:** `isReservedTeamEnvKey` compares case-insensitively, and also rejects any `__TEAMAI_` prefix and `env.sh` markers. A name on neither list nor form, such as `API_URL`, returns `false`. Callers outside the file: `doctor-delivery.ts`, `env-advisories.ts`, `env-commands.ts`, `env-listing.ts`, `env-resolution.ts`, `mcp-reconcile.ts` and `resources/env.ts`. [src/env-reserved.ts:25](../teamai-cli/src/env-reserved.ts#L25) to [src/env-reserved.ts:31](../teamai-cli/src/env-reserved.ts#L31)
- **Warning text:** `reservedTeamEnvWarning(keys)` returns one sentence per reason, or `null`. [src/env-reserved.ts:38](../teamai-cli/src/env-reserved.ts#L38) to [src/env-reserved.ts:51](../teamai-cli/src/env-reserved.ts#L51)
- **Callers:**
  - `reservedTeamEnvWarning`: [src/env-commands.ts:41](../teamai-cli/src/env-commands.ts#L41), [src/env-commands.ts:90](../teamai-cli/src/env-commands.ts#L90), [src/env-exec.ts:263](../teamai-cli/src/env-exec.ts#L263), [src/mcp-reconcile.ts:226](../teamai-cli/src/mcp-reconcile.ts#L226), [src/pull.ts:949](../teamai-cli/src/pull.ts#L949), [src/resources/env.ts:528](../teamai-cli/src/resources/env.ts#L528)

## env-resolution.ts

Role (from index): resolves the member's scope env: `env.yaml` variables and declared secrets, each with the value and source it resolves to.

- **Empty values:** `NO_VALUES = { ok: true, values: {} }`. [src/env-resolution.ts:110](../teamai-cli/src/env-resolution.ts#L110)
- **Last pull:** `teamai status` prints `last pull` from `state.json` (`lastPull`), read by `loadStateForScope` (`src/status.ts:111-113`, `src/config.ts:1035`). `lastPullOf` in `env-resolution` reads `<data home>/env.sh` to find what the last pull wrote. [src/env-resolution.ts:256](../teamai-cli/src/env-resolution.ts#L256) to [src/env-resolution.ts:258](../teamai-cli/src/env-resolution.ts#L258)
- **Declared variables:** `effectiveTeamEnvVariables` lets project declarations win over inherited user ones. [src/env-resolution.ts:263](../teamai-cli/src/env-resolution.ts#L263) to [src/env-resolution.ts:264](../teamai-cli/src/env-resolution.ts#L264)
- **Secrets:** `collectTeamSecrets` returns `{}` unless the scope resolves team env. [src/env-resolution.ts:377](../teamai-cli/src/env-resolution.ts#L377) to [src/env-resolution.ts:378](../teamai-cli/src/env-resolution.ts#L378)
- **Workflow env:** `resolveWorkflowEnv(localConfig, live)` defaults `live` to `process.env`. [src/env-resolution.ts:475](../teamai-cli/src/env-resolution.ts#L475)
- **Exported types and helpers:** `SecretValue` ([src/env-resolution.ts:29](../teamai-cli/src/env-resolution.ts#L29)) is a secret's value and source (`team`, `global` or `environment`); `SecretState` (`:35`) is that source, or `missing` or `unreadable`. `VariableValue` (`:47`) is an env.yaml variable's value and source, and `StoreResolution<V>` (`:54`) is either the resolved values or `store-unreadable` with a reason. `TeamEnv` (`:58`) is the resolved env of one scope. `UnsetReference` (`:105`) is a variable name with a `global` flag. `AppliedTeamEnv` (`:194`) is what `teamai env exec` applies, built by `appliedTeamEnv` (`:208`), which uses a last pull's kept values for a part that cannot resolve. `secretKey` (`:416`) is the env key a secret label stands for, its first word. `keptFromUserScope` (`:443`) lists the keys an inheriting project's env.sh keeps from the user scope. `variablesKeptWarning` (`:456`) is the warning text that says the last pull's values are kept. `WorkflowEnv` (`:461`) is the team env a workflow step can be given on this machine.
- **Callers:**
  - `resolveTeamEnv`: [src/status.ts:477](../teamai-cli/src/status.ts#L477) to [src/status.ts:478](../teamai-cli/src/status.ts#L478)
  - `effectiveTeamEnvVariables`: [src/hook-handlers.ts:1082](../teamai-cli/src/hook-handlers.ts#L1082) to [src/hook-handlers.ts:1083](../teamai-cli/src/hook-handlers.ts#L1083)

## env-sh-exports.ts
- `isEnvShMarker(key)` is true when the key matches `TEAMAI_ENV_SH_` followed by 64 hex digits, case-insensitively (src/env-sh-exports.ts:43-48).
- `envShExportsPath(envShPath)` is `env.sh.exports.json` in the same directory as `env.sh` (src/env-sh-exports.ts:87-89).
- `EnvShExports` (src/env-sh-exports.ts:27) is the record as a map from each key to the digests of the values an env.sh exported.
- `exportDigest(key, value)` (src/env-sh-exports.ts:30-32) is the SHA-256 of `envName(key)=value`, so on Windows `token` and `TOKEN` hash alike. The record never holds a value.
- `envShMarker(dataHome, exports, recorded?)` (src/env-sh-exports.ts:60-73) builds the marker variable `TEAMAI_ENV_SH_<hash of the data home>` with 12-character digest prefixes for the exports and the recorded values. It returns null when there are none.

Role (from index): records which `env.sh` exports teamai wrote (in `env.sh.exports.json`), so stale exports are recognised.

- **Record file:** `RECORD_FILE = 'env.sh.exports.json'`, and `KEPT_PER_KEY = 20` digests kept per key. [src/env-sh-exports.ts:21](../teamai-cli/src/env-sh-exports.ts#L21) to [src/env-sh-exports.ts:22](../teamai-cli/src/env-sh-exports.ts#L22). The record path is `envShExportsPath(envShPath)`. [src/env-sh-exports.ts:92](../teamai-cli/src/env-sh-exports.ts#L92)
- **Read:** `readRecord` returns an empty map when the record is missing, and also when the file is not a record (invalid JSON, or a value that fails the schema). It then logs a debug line saying the file is ignored until the next pull rewrites it (src/env-sh-exports.ts:98-110). [src/env-sh-exports.ts:91](../teamai-cli/src/env-sh-exports.ts#L91) to [src/env-sh-exports.ts:95](../teamai-cli/src/env-sh-exports.ts#L95)
- **Public read and write:** `readEnvShExports(envShPath)` [src/env-sh-exports.ts:114](../teamai-cli/src/env-sh-exports.ts#L114) and `recordEnvShExports(envShPath, exports)`, which writes the record readable by this user only. [src/env-sh-exports.ts:118](../teamai-cli/src/env-sh-exports.ts#L118) to [src/env-sh-exports.ts:120](../teamai-cli/src/env-sh-exports.ts#L120)
- **Marker check:** `markedAsExported(env)` reports whether a teamai `env.sh` exported a key-value pair, by its markers. [src/env-sh-exports.ts:75](../teamai-cli/src/env-sh-exports.ts#L75) to [src/env-sh-exports.ts:76](../teamai-cli/src/env-sh-exports.ts#L76)
- **Callers:**
  - `recordEnvShExports`: [src/resources/env.ts:562](../teamai-cli/src/resources/env.ts#L562) to [src/resources/env.ts:563](../teamai-cli/src/resources/env.ts#L563)
  - `readEnvShExports`, `markedAsExported`: [src/member-env.ts:83](../teamai-cli/src/member-env.ts#L83), [src/member-env.ts:86](../teamai-cli/src/member-env.ts#L86)

## exclude.ts

Role (from index): `teamai exclude` list, add and remove for skills kept out of delivery.

- **Pull fast path reset:** saving a changed exclude list sets `state.lastPullRev = null` so the next pull is a full sync. [src/exclude.ts:25](../teamai-cli/src/exclude.ts#L25) to [src/exclude.ts:30](../teamai-cli/src/exclude.ts#L30). A failure to load or save state is swallowed. [src/exclude.ts:31](../teamai-cli/src/exclude.ts#L31) to [src/exclude.ts:33](../teamai-cli/src/exclude.ts#L33)
- **Scope save:** a project scope is saved with `saveLocalConfigForScope`, otherwise `saveLocalConfig`. [src/exclude.ts:18](../teamai-cli/src/exclude.ts#L18) to [src/exclude.ts:23](../teamai-cli/src/exclude.ts#L23) The save then clears `lastPullRev` in the scope's state, so the next pull is a full sync instead of taking the unchanged-revision fast path ([src/exclude.ts:29](../teamai-cli/src/exclude.ts#L29)).
- **List:** `excludeList` reads the config read-only (`dryRun: true`). [src/exclude.ts:36](../teamai-cli/src/exclude.ts#L36) to [src/exclude.ts:39](../teamai-cli/src/exclude.ts#L39)
- **Add:** `excludeAdd` [src/exclude.ts:52](../teamai-cli/src/exclude.ts#L52) skips names already listed. "Already excluded." is logged only when no name is new ([src/exclude.ts:63](../teamai-cli/src/exclude.ts#L63) to [src/exclude.ts:66](../teamai-cli/src/exclude.ts#L66)). A dry run prints the would-be change and stops. [src/exclude.ts:69](../teamai-cli/src/exclude.ts#L69) to [src/exclude.ts:73](../teamai-cli/src/exclude.ts#L73)
- **Remove:** `excludeRemove` [src/exclude.ts:80](../teamai-cli/src/exclude.ts#L80); a dry run prints the would-be change and stops. [src/exclude.ts:91](../teamai-cli/src/exclude.ts#L91) to [src/exclude.ts:95](../teamai-cli/src/exclude.ts#L95)
- **Callers:**
  - `excludeList`: [src/index.ts:366](../teamai-cli/src/index.ts#L366) to [src/index.ts:367](../teamai-cli/src/index.ts#L367)
  - `excludeAdd`: [src/index.ts:384](../teamai-cli/src/index.ts#L384) to [src/index.ts:385](../teamai-cli/src/index.ts#L385)
  - `excludeRemove`: [src/index.ts:393](../teamai-cli/src/index.ts#L393) to [src/index.ts:394](../teamai-cli/src/index.ts#L394)
