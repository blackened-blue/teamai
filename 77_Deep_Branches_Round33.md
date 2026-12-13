# 77 Deep Branches, Round 33
<!-- search-anchor: Deep Branches, Round 33, src/push.ts, src/hooks.ts, src/local-agent.ts, src/manifest-schema.ts, src/roles.ts, src/bridged-team-hooks.ts, src/pull.ts, src/types.ts, manifest/roles.yaml, src/push-namespaces.ts, placeNewResources, removeAll, NamespaceSegmentSchema, reconcileClaudeFormat, NAMESPACE_RULE, namespaceCandidates, resolveNamespaceForNew, pushCore, channelsOf, applyAgentHook, reconcileTeamHooksForConfig, reconcileBridgedTeamHooks -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: namespace declaration push refusal, second writer of the team-hook file |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code root: `/Users/blackened-blue/Desktop/codespaces/teamai-cli`, commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. All paths below are relative to that root. Read and grep only; nothing was run against ~/.teamai or a team repo.

Citation form: `path:line` or `path:start-end`. Every cited range was opened with the Read tool. Items not traced to the end say what was searched.

---

## 1. Namespace declaration push refusal (manifest/roles.yaml)

**Rule.** Every namespace a role declares must be one safe path segment. The check is `isSafeNamespaceSegment`: non-empty, no `/`, `\`, `:` or control characters, no trailing dot or space, not `.`/`..`, not a Windows device name (`src/manifest-schema.ts:55-60`). The refusal text is `NAMESPACE_RULE` (`src/manifest-schema.ts:62`). The zod type `NamespaceSegmentSchema` applies the rule and quotes the rejected value as `; got "<value>"` (`src/manifest-schema.ts:69-71`).

**Where the roles manifest enforces it.** Three layers, in parse order:

1. Schema, at load time. `knowledge`, `skills` and `agents` in each role use `NamespaceSegmentSchema` (`src/roles.ts:18-23`). The hand-declared axes (`env`, `hooks`, `mcp`, `models`, `docs`, `wiki`, `workflows`, `prompts`, `scorers`, `benchmarks`) use `OptionalNamespaceList`, which wraps `NamespaceSegmentSchema` (`src/manifest-schema.ts:97`, `src/manifest-schema.ts:113-114`). `learnings` is only `z.array(z.string())` and is not segment-checked by the schema (`src/roles.ts:25`).
2. `parseManifest` turns a schema failure into a thrown error: `Invalid roles manifest: <issue path>: <message>` (`src/manifest-schema.ts:185-195`). The roles schema is parsed at `src/roles.ts:106`, and `loadRolesManifest` reaches it through `parseManifestOnce` (`src/roles.ts:145-160`).
3. A second check in push, `namespaceCandidates`, for the candidates it reads (`src/push.ts:139-153`). Its message is `The roles manifest declares an unusable <axis> namespace "<ns>": <NAMESPACE_RULE>. Fix manifest/roles.yaml, or pass --role <ns> ...` (`src/push.ts:150-151`).

**Trigger, normal case.** A role declares an unsafe value on `knowledge`, `skills`, `agents` or a hand-declared axis, for example `foo/bar`. Step 1 rejects it, so the load throws before the push-side check at `src/push.ts:145` runs. The member gets this refusal, for a new rule, with no `--role`, `--project` or `--shared`:

- `namespaceCandidates` catches the throw (`src/push.ts:156-164`). It is not `RolesManifestNotFoundError`, so it returns `ok: false` with `Cannot resolve where new <type> should go: Invalid roles manifest: roles.0.resources.knowledge.0: resource namespace must be a single path segment ...; got "foo/bar". Fix manifest/roles.yaml, run \`teamai roles set <role>\`, or pass --role <ns> to name the namespace for this push.` (`src/push.ts:158-163`). The `roles.0.resources.knowledge.0` path is built from the zod issue path (`src/manifest-schema.ts:190-191`), so the exact prefix depends on the role's position and the key.
- `resolveNamespaceForNew` maps `ok: false` to `{ kind: 'unresolvable' }` (`src/push.ts:315-317`).
- `placeNewResources` logs it and sets `process.exitCode = 2`, then returns `false` (`src/push.ts:907-912`).
- `pushCore` returns when `placeNewResources` returns false (`src/push.ts:2897-2899`). Nothing is pushed from that call.

`placeNewResources` only runs for root-level new items of a placeable type (`src/push.ts:881-886`), so the refusal is reached only when a new root-level resource exists.

**Trigger, `--role <ns>` given.** `pushCore` loads the roles manifest before placement (`src/push.ts:1976-1981`). A parse failure goes to the catch, which logs `Cannot check where --role <ns> may place resources: <error>`, sets `process.exitCode = 2`, and returns (`src/push.ts:1987-1991`). This happens before any scan.

**Trigger, `--shared`.** `resolveNamespaceForNew` returns `shared-root` before any manifest is read (`src/push.ts:301`). The roles manifest is not checked on this path (only the `--role` pre-check above reads it).

**Trigger, dry run.** Same placement call and same refusal (`src/push.ts:2843-2847`).

**Trigger, the push-side segment check (`src/push.ts:145-153`).** This is reachable only for an axis the schema does not check, which in practice is `learnings` (`src/roles.ts:25`; `learnings` is placeable at `src/push-namespaces.ts:51` and maps to axis `learnings` at `src/push-namespaces.ts:79`). Not verified: whether a `learnings` item ever reaches `placeNewResources` as a new root-level item. The `placeNewResources` filter is at `src/push.ts:881-886`; the item types that set `status: 'new'` are outside this note.

**Projects manifest, for comparison.** `manifest/projects.yaml` uses the same segment schema (`src/projects.ts:52-55`), so its unsafe values fail at parse. The projects-side checks that produce a refusal are:
- Missing or unreadable projects manifest with active projects: `Cannot tell which namespaces are yours: ... Nothing was pushed.` (`src/push.ts:220-236`). Checked before any scan when no `--role`, `--project` or `--shared` flag is given (`src/push.ts:2000-2008`, exit 2 at `src/push.ts:2004-2005`).
- `--project` with an unsafe namespace: `Project "<id>" declares an unusable <axis> namespace "<ns>": <NAMESPACE_RULE>.` (`src/push-namespaces.ts:266-271`).

**Exit behaviour.**
- Unresolvable namespace, the main refusal: `process.exitCode = 2`, message printed with `log.error` (`src/push.ts:909-911`). `log.error` writes `✖ <msg>` to stderr with `console.error` (`packages/shared/src/log.ts:86-88`). The process is not terminated with `process.exit` in this path; the exit code is set and the function returns.
- Stale team repo (`teamRepoStale`) with no `--role`: a different message and `process.exitCode = 1` (`src/push.ts:894-902`).
- Invalid interactive selection: `log.error` and `return false`, but no `process.exitCode` is set on that branch (`src/push.ts:913-916`). Verified by the lines read; the consequence for the exit status depends on the caller, which was not traced.

**Result.** Invalid roles-manifest namespaces block a push of new root-level resources with exit code 2 and no branch, PR or file write from that step. The member sees the manifest's text in the message.

**Not verified.**
- Whether any existing command other than `push` runs the same roles check.
- The exact zod message text for each hand-declared axis; the same `NAMESPACE_RULE` is used everywhere (`src/manifest-schema.ts:69-71`), so I expect the same text.

---

## 2. Team-hook file second writer (`<teamai home>/team-hooks/<tool>.json`)

**The file.** For a bridged tool, the team-hook file is `bridgedTeamHookDir()/<tool>.json`, where the directory is `getTeamaiHomeDir()/team-hooks` (`src/bridged-team-hooks.ts:95-103`). A tool is bridged when `bridgeOf(tool)` finds an `adapter` channel for its user hooks (`src/bridged-team-hooks.ts:84-93`). The header comment lists the tools as OpenCode, OMP, Pi, Kiro, Hermes, OpenClaw and Antigravity CLI (`src/bridged-team-hooks.ts:2-3`). That list is a comment; the authority is `channelsOf` in the tool registry. `channelsOf` was not opened, so the exact set of bridged tools is not confirmed here.

The file is Claude-shaped (`src/bridged-team-hooks.ts:100`), so it goes through the Claude-format branch of the reconcile and of `applyAgentHook`.

**Writer 1, the pull (reconcile) writer.** Chain:
1. `pull` calls `reconcileTeamHooksForConfig` (`src/pull.ts:4809-4816`). The function starts at `src/hooks.ts:5275-5277`.
2. It calls `reconcileHooksToAllTools` (`src/hooks.ts:5412-5416`). That function starts at `src/hooks.ts:4177-4178`.
3. Its `reconcileBridged` closure calls `reconcileBridgedTeamHooks` (`src/hooks.ts:4255`). That is the only path to a bridged file in this function, and the closure is gated (not Read; line found by grep) by `isBridgedToolInstalled` unless `removeAll`.
4. `reconcileBridgedTeamHooks` calls `reconcileHooks(bridgedTeamHookFile(tool), ...)` (`src/hooks.ts:3947-3953`).
5. `reconcileHooks` dispatches to `reconcileClaudeFormat` for the Claude-shaped default (`src/hooks.ts:3583-3584`; `reconcileHooks` starts at `src/hooks.ts:3501-3503`).
6. `reconcileClaudeFormat` (`src/hooks.ts:2325`) reads the file, computes the new array per event, and writes only if something changed (`src/hooks.ts:2420-2427`).

Condition for the pull writer: a tool that is bridged and installed, and a team (or built-in) hook set to write. With `removeAll` (uninstall path) the defs are empty.

**Writer 2, the local-agent writer.** It runs in two places.

- (a) `install_hook_rule` sync command. `executeCommand` routes `install_hook_rule` and `uninstall_hook_rule` to `runHookRuleCommand` (`src/local-agent.ts:6383-6384`, function at `src/local-agent.ts:6366-6368`). For an install, the tool is bridged (`src/local-agent.ts:5698`), so the code calls `applyBridgedAgentHook(tool, {...})` (`src/local-agent.ts:5699`). Then it records the slug in the agent-hook manifest (`src/local-agent.ts:5708-5709`).
- (b) Session-start migration. `syncLocalAgent` calls `moveAgentHooksToBridge` (`src/local-agent.ts:6640`, function starts at `src/local-agent.ts:6495-6496`). The function moves hooks an earlier release wrote in a tool's own format into the bridged file. Each record is taken only if the tool is bridged and the bridged file does not already hold the slug (`src/local-agent.ts:842-848`).

`applyBridgedAgentHook` calls `applyAgentHook(bridgedTeamHookFile(tool), ...)` then `rewireBridgedTeamHooks` (`src/hooks.ts:3371-3374`). `applyAgentHook` reads the settings, drops the entries with the same slug, appends the new entry, and writes (`src/hooks.ts:3292-3295`; the write goes through `writeHookFile` at `src/hooks.ts:3493-3494`). The slug is marked by the description `[teamai:agent-hook:<slug>]` (`src/hooks.ts:3217-3218`, `src/types.ts:2052-2062`).

**How the two writers relate.**

- Same file, same parser, same write helper. Both read the whole file and write it back. Neither takes a file lock in `src/hooks.ts` (no lock call found in the lines read). Two runs that interleave can lose an update. Concurrent interleaving was not reproduced; the claim is inferred from the read-then-write code at `src/hooks.ts:3292-3295` and `src/hooks.ts:2404-2427`.
- Different lock files on the local-agent and pull sides. The local-agent lock is `<teamai home>/.local-agent-sync-lock` (`src/local-agent.ts:513-516`, taken at `src/local-agent.ts:528-530`). The pull sync lock is `<data home>/.sync-lock` (`src/pull.ts:3866-3868`, where the constant comes from `SYNC_LOCK_FILENAME` in `src/types.ts`). The pull reconcile runs from `src/pull.ts:4118` (in `reconcileHooksAllScopes`, `:4781`), before the `finally` at `:4379`, while the sync lock taken by `lockScope` (`:3860-3890`) is held and released at `:4421`.
- The pull writer does not delete agent entries. Agent entries are not team entries: the team marker is `[teamai:hook:`, the agent marker is `[teamai:agent-hook:` (`src/types.ts:2052`, `src/types.ts:2062`). `isTeamClaudeEntry` tests only the team marker (`src/hooks.ts:2309-2310`). In `reconcileClaudeFormat`, an agent entry is removed only with `removeAll` (`src/hooks.ts:2367`). Otherwise it falls through to `return false` (`src/hooks.ts:2369`), which means "not managed, keep".
- Agent entries are not recorded in the team manifest. The records only track team hooks, and the agent hook manifest is separate: `<local-agent home>/agent-hooks.json` (`src/local-agent.ts:729-731`).
- Removal. `removeBridgedAgentHook` removes one slug and rewires (`src/hooks.ts:3384-3387`). Uninstall deletes every bridged file in its plan (`src/uninstall.ts:3099-3102`).

**Result.** Two writers, one file. The pull reconcile preserves agent entries on normal pulls and removes them only in `removeAll`. The local-agent writer adds or replaces one slug per call. The two are not serialized by a shared lock in the code read here.

**Not verified.**
- `pull`'s call to `reconcileTeamHooksForConfig` (`src/pull.ts:4813`) passes `auto: true`, not `removeAll`. The `removeAll: true` callers are `src/hooks-cmd.ts:402`, `:419`, `:446`, `:476` and `src/init.ts:391`, `:401`.
- The exact set of bridged tools (see the note under "The file").
