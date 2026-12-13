# Deep Branches, Round 10
<!-- search-anchor: Deep Branches, Round 10, src/uninstall.ts, src/doctor-scorers.ts, src/pull.ts, src/builtin-hooks.ts, src/scorers/judge-model.ts, src/workflow/parse.ts, src/dashboard.ts, src/doctor.ts, src/index.ts, src/hooks.ts, scorerNotes, PostToolUse, buildRemovalPlan, SessionStart, UserPromptSubmit, chooseJudgeModel, refusedForLiveRuns, includeShared, hook-dispatch, session-start, post-tool-use, prompt-submit -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: doctor scorer notes, uninstall removal plan, pull dry-run flag, Claude Code event names, workflow parser refusals, context route 500 body |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: `/Users/blackened-blue/Desktop/codespaces/teamai-cli` at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read-only. All paths are relative to that repository root. Every `file:line` below was opened with Read or printed by a read-only grep of that line. Lines that were not traced to the end say so.

## 1. Scorer model notes in doctor

**Where it runs.** `doctor` (`src/doctor.ts:1187`) imports `scorerNotes` at `src/doctor.ts:1263` and spreads it into its `notes` list at `src/doctor.ts:1274`. That is the only caller. `scorerNotes` (`src/doctor-scorers.ts:98-120`) runs a dry-run team-definition sync with output silenced (`src/doctor-scorers.ts:99-103`), and its returned notes are the only path to these lines.

**Condition for the model notes.** `scorerModelNotes` (`src/doctor-scorers.ts:61-79`) is called unconditionally in the `scorerNotes` return array (`src/doctor-scorers.ts:112`). Inside it:
- If no judge tool is installed, it returns an empty list (`src/doctor-scorers.ts:62-64`). Installed tools come from `installedConfinedTools` (`src/workflow/confined-launch.ts:38-42`).
- For each cached scorer whose definition has `model` set, it calls `chooseJudgeModel` (`src/doctor-scorers.ts:68-72`). Scorers with no `model` are skipped (`src/doctor-scorers.ts:71`).
- The note pushed is `chosen.note` when the choice is ok, otherwise `chosen.message` (`src/doctor-scorers.ts:73`). An empty value is not pushed (`src/doctor-scorers.ts:75`).

**Note text produced by `chooseJudgeModel`** (`src/scorers/judge-model.ts:39`):
- A resolved model returns the scorer's own model with no note (`src/scorers/judge-model.ts:59-62`).
- A reason in `ON_NO_MODEL` (`local` or `switched`, defined at `src/scorers/judge-model.ts:14-18`) returns ok with a note. The note reads `Scorer "<name>" asks for <model alias "x" | model "x">, which <cause>, so <tool> judges with its default model.` (`src/scorers/judge-model.ts:65-69`).
- A reason `unresolved` returns not-ok with a message (`src/scorers/judge-model.ts:72-73`). The message is built by `scorerModelUnavailableText` (`src/scorers/judge-model.ts:23-25`) and ends with the fix text `Fix that, or remove model from the scorer.` (`src/scorers/judge-model.ts:20`).
- A tool with no agent format is skipped (`src/scorers/judge-model.ts:52-55`, `:76`). If no tool resolves, the function returns not-ok with the `unmapped` message, which ends `Add one, or remove model from the scorer.` (`src/scorers/judge-model.ts:80-83`, text at `:20`).

**Other notes in the same list.** Scoring isolation and session-judging notes (`src/doctor-scorers.ts:19-36`, `:38-47`) appear only when the scope has scorers (`src/doctor-scorers.ts:109`). Judge-tool lines come from `judgeToolsNote` (`src/doctor-scorers.ts:49-55`). Invalid and unknown scorer lines come from `src/doctor-scorers.ts:110-111`. The carried-over marks note is `src/doctor-scorers.ts:84-90`. A thrown error becomes one line, `Scorers could not be checked: <message>` (`src/doctor-scorers.ts:115-116`).

**When printed.**
- Human output: after the member-settings block, a blank line, then each note through `log.info` (`src/doctor.ts:1330-1333`).
- JSON output: as `report.notes` only when the list is non-empty (`src/doctor.ts:1311`).
- The doc comment states that a silent hook pull never shows these notes (`src/doctor-scorers.ts:92-97`, `src/doctor.ts:1272-1273`). Pull does not call `scorerNotes` (grep of `scorerNotes` in `src`).

**Not verified.**
- `loadModelAliases` (`src/models/aliases.ts:268-276`) reads the team's aliases first, then the local aliases file, which it treats as empty when it cannot be read.
- `cachedScorerNames` (`src/scorers/cache.ts:143-149`) lists the cached `.json` scorers that load, sorted by name. `loadCachedScorer` (`:122-129`) rejects a name outside `[A-Za-z0-9][A-Za-z0-9._-]*`, and a cache entry that does not parse to that same name.

## 2. Uninstall removal plan

**Enabling option.** `--keep-shared-hooks` is registered at `src/index.ts:778`. It is parsed alongside `--force` (`src/index.ts:777`) and `--agent <name>` (`src/index.ts:779`). The action merges global and command options and calls `uninstall` (`src/index.ts:780-783`).

**Entry and guards** (`src/uninstall.ts:3766` `uninstall(opts)`):
- `--keep-shared-hooks` without a workspace install throws `--keep-shared-hooks requires a workspace install` (`src/uninstall.ts:3779-3780`).
- `--agent` is matched case-insensitively against `teamConfig.toolPaths` keys (`src/uninstall.ts:3787-3799`). An unknown name exits with code 2 (`src/uninstall.ts:3791-3795`).

**Order of calls in `uninstall`.**
1. `migrateLegacyManagedHooks` runs when not a dry run (`src/uninstall.ts:3802`).
2. `buildRemovalPlan(localConfig, teamConfig, agentKey, !agentKey, opts.keepSharedHooks)` (`src/uninstall.ts:3803`). The fourth argument is `siblingCheckouts`, true when no `--agent` was given.
3. When `--agent` is set and the plan includes shared data, the plan is rebuilt with `siblingCheckouts = true` (`src/uninstall.ts:3807-3811`). The rebuilt plan is used only if it also includes shared data (`src/uninstall.ts:3810`).
4. `keepTrackedCopies(plan)` (`src/uninstall.ts:3814`), then warnings for kept legacy rule files, kept flat copies, kept skill dirs, kept files and run worktrees (`src/uninstall.ts:3816-3825`).
5. Empty-plan check: `Nothing to uninstall` returns early unless it is an exclusion-only case (`src/uninstall.ts:3827-3834`).
6. `refusedForLiveRuns` gates a shared-data removal (`src/uninstall.ts:3836`). Then `printSummary(plan, agentKey)` (`src/uninstall.ts:3838`) and a sandbox warning when shared data goes (`src/uninstall.ts:3840`).
7. A dry run logs `Dry run — no changes made` and stops (`src/uninstall.ts:3848-3849`).

**The decision at line 1352.** Inside `buildRemovalPlan`, `othersRun(tool)` is true when `keepSharedHooks`, an HTTP agent, or another install on this machine runs the tool (`src/uninstall.ts:1352`). `takesMachineWide(tool)` is true for a user-scope install, or for a full (non-`--agent`) uninstall when no other install runs the tool (`src/uninstall.ts:1355`). A tool's machine-wide hooks go only with its last install (`src/uninstall.ts:1353-1354`). `takesMachineWide` gates the hook-file entries at `src/uninstall.ts:1397` and `:1408`, both inside the per-tool loop. Its other consumers are for Hermes: `src/uninstall.ts:1663` gives Hermes home hooks to a user-scope merge when the machine-wide rule holds, and `:1840` runs the Hermes instructions-plugin cleanup when it does not.

**`buildRemovalPlan` (`src/uninstall.ts:1147`).** Signature at `src/uninstall.ts:1147-1153`: `(localConfig, teamConfig, agentFilter?, siblingCheckouts = !agentFilter, keepSharedHooks = false)`.

Call order inside the function, as read:
- Collect team skill, rule and agent names for targeted removal (`src/uninstall.ts:1167-1178`). Built-in skill names are added at `:1170`.
- `deliveredHashes` (`src/uninstall.ts:1215`).
- Resolve the main-checkout hooks (`src/uninstall.ts:1288`).
- Compute the hook, tool and install scopes (`src/uninstall.ts:1341-1352`).
- Per tool: locate rules, agents, hooks and skills, then call `discoverToolResources` (`src/uninstall.ts:1357-1376`).
- Scan team rules and owned flat copies (`src/uninstall.ts:1508-1509`). Resolve instruction targets (`src/uninstall.ts:1560`).
- Git hook check for a project with a root, which sets `plan.gitHook` (`src/uninstall.ts:1997-2017`).
- `return plan` (`src/uninstall.ts:2022`).

**What the plan lists.** The `RemovalPlan` interface starts at `src/uninstall.ts:133`. Its fields, as read, cover:
- Hook files and per-tool hook sources: `hookFiles` with each tool settings file, its manifest and flags (`src/uninstall.ts:137`); `openclawHookDirs`, `opencodePluginDirs`, `ompHookFiles`, `kiroHookFile`, `agyHookFile`, `piHookFiles`, `dshHookFile`, `bridgedTeamHookFiles` (`src/uninstall.ts:139-151`); `deliveredFolderDirs`, `hookManifestPath`, `teamHookHistory` (`src/uninstall.ts:152-157`).
- Instruction files: `claudeMdFiles` and `opencodeInstructions` (`src/uninstall.ts:160-161`).
- Skill, rule and agent paths and kept-item notes: `skillDirs`, `ruleFiles`, `keptRuleFiles`, `keptFlatCopies`, `keptSkillDirs`, `keptFiles`, `ruleDirs`, `agentDirs` (`src/uninstall.ts:166-180`).
- Checkout and git data: `checkouts` (`src/uninstall.ts:220`), `gitHook` (`src/uninstall.ts:222`), `gitExcludes`, `gitExcludeFiles`, `gitExcludeBlocks` (`src/uninstall.ts:206-210`).
- Run state: `runWorktrees` (`src/uninstall.ts:227`) and `worktreeSetups` (`src/uninstall.ts:229`).
- Scope flag: `includeShared` (`src/uninstall.ts:246`), which the sibling-rebuild check at `src/uninstall.ts:3807-3810` reads.

Lines 232-246 hold the plan fields `teamaiHomeExists`, `keptOwn`, `unpublishedQueues`, `unpushedSideBranches`, `keptForProjects` and `includeShared` (`src/uninstall.ts:232-246`). The fields after line 246 are not read here.

**Not verified.** The three helpers run in this order: `keepTrackedCopies` (`src/uninstall.ts:3814`), then `refusedForLiveRuns` gates shared removal (`:3836`), then `printSummary` (`:3838`). Their bodies are not read here. `siblingCheckouts` (`src/uninstall.ts:1151`) is a parameter of `buildRemovalPlan` with default `!agentFilter`; its use inside the function is outside this note.

## 3. Dry-run flag into pull's reconcile step

**Origin.** The root program's `--dry-run` is defined in `src/global-options.ts:7`. `GlobalOptions.dryRun?: boolean` is at `src/types.ts:1873`. The `pull` action spreads the global options and its own options into `pull(...)` (`src/index.ts:283`). `pull(options: GlobalOptions, ...)` is at `src/pull.ts:3777`.

**The MCP reconcile call.** `pull` calls `reconcileMcpAllScopes(reconcileUser, reconcileProject, options, teamEnvs)` at `src/pull.ts:4125`, after the hooks stage at `src/pull.ts:4118`. The function is defined at `src/pull.ts:4957-4962`. Its comment (`src/pull.ts:4952-4956`) says it runs at session start. Its comment at `src/pull.ts:4964-4967` says a dry run resolves and warns but skips writes, and that `reconcileMcpForConfig` already gates every write on `dryRun`.

**The parameter.** Inside the loop, `reconcileMcpForConfig(teamConfig, localConfig, { dryRun: options.dryRun, teamEnv: ... })` is called at `src/pull.ts:4982-4983`. The parameter is `dryRun` in `McpReconcileOptions` (`src/mcp-reconcile.ts:128`, documented as "Report intended changes without touching disk").

**What reconcile does with it** (`src/mcp-reconcile.ts`):
- `reconcileMcpForConfig` (`:2955-2962`) runs `reconcileMcpForConfigLocked` without the machine lock when `dryRun` is set. Otherwise it wraps the call in `withMcpLock`.
- In the locked routine, `protect = !removeAll && !dryRun` (`:2989`). The manifest read is then gated by `protect`.
- Recording of a resolved MCP file is skipped on a dry run (`:3657`).
- The manifest write is skipped on a dry run (`:3809`).
- A removal in the target loop returns `false` on a dry run after recording the change (`:4084-4088`).
- Changes are still computed and returned with their action, and the pull caller reads them (`src/pull.ts:4982`, the `changes` and `unresolved` values). The dry-run text is `Would take` in place of `Took` (`src/mcp-reconcile.ts:4227`, `:4350`, `:4491`), chosen by `options.dryRun`.

**Hooks stage.** `reconcileHooksAllScopes(...)` (`src/pull.ts:4781`) receives the same `options` (`src/pull.ts:4118`). The hooks-stage dry-run handling is outside this note.

**Test pin.** `src/__tests__/pull-dry-run-hooks-mcp.test.ts:1-20` says the dry run used to return before the hooks and MCP stages, and that the tests drive `pull()`.

## 4. Built-in event names for Claude Code

**Module.** `src/builtin-hooks.ts`. The spec table is `BUILTIN_HOOK_SPECS` at `src/builtin-hooks.ts:466-471`, which holds Claude PascalCase event names. The `BuiltinHookSpec` interface (`src/builtin-hooks.ts:441-452`) names each field: `event` is the Claude PascalCase event, and `dispatchEvent` is the `hook-dispatch` sub-event (`src/builtin-hooks.ts:446-447`).

**Mapping table** (`src/builtin-hooks.ts:466-470`):

| Spec key | Claude event | `hook-dispatch` event | Matcher | Timeout (s) |
|---|---|---|---|---|
| `Hook dispatch session-start` | `SessionStart` (`:467`) | `session-start` | `*` | 15 |
| `Hook dispatch stop` | `Stop` (`:468`) | `stop` | `*` | 15 |
| `POST_TOOL_USE_WILDCARD_KEY` | `PostToolUse` (`:469`) | `post-tool-use` | `*` | 10 |
| `Hook dispatch prompt-submit` | `UserPromptSubmit` (`:470`) | `prompt-submit` | `*` | 10 |

**Rendering for Claude.**
- `builtinHookDefs(tool, form)` (`src/builtin-hooks.ts:527`) renders the table through `renderBuiltinDefs` (`src/builtin-hooks.ts:603`).
- The per-hook timeout is set only for `cursor`, `copilot`, `workbuddy`, `codebuddy`, `joycode` and Codex tools (`src/builtin-hooks.ts:608`). Claude entries carry no timeout, as the `builtinHookDefs` doc comment states (above `:527`).
- For `PostToolUse` in an unwaited form, a Claude tool gets a split entry. The unwaited entry carries the negative-lookahead matcher, and TodoWrite stays waited (`src/builtin-hooks.ts:458`, `:641-650`). Other hosts get `async: true` instead (`src/builtin-hooks.ts:646`).

**Other host name maps** (`src/hooks.ts`). `CLAUDE_TO_CURSOR_EVENTS` maps `SessionStart` to `sessionStart`, `Stop` to `stop`, `PostToolUse` to `postToolUse` and `UserPromptSubmit` to `beforeSubmitPrompt` (`src/hooks.ts:94-99`). `CLAUDE_TO_COPILOT_EVENTS` keeps PascalCase names for Copilot (`src/hooks.ts:106-113`). Claude's own event names are not remapped by these tables.

**Reverse mapping** (`src/hook-dispatch-cli.ts:402-410`). When the payload has no `hook_event_name`, `EVENT_MAP` turns the CLI argument into a Claude name: `session-start` to `SessionStart`, `stop` to `Stop`, `post-tool-use` to `PostToolUse`, `prompt-submit` to `UserPromptSubmit`, plus `session-end`, `subagent-stop` and `subagent-start`.

**Not verified.** The Claude format's entry test is `case 'claude'` at `src/hooks.ts:3830`: an entry counts when it is a built-in Claude entry, a team Claude entry, or one with a prior teamai command. The hook-file writer and the `claude` entry in `src/tool-registry.ts` are outside this note.

## 5. Workflow parser role refusals

**Context.** `stepLabel` is `step "<id>"` when the step has an id, otherwise the field path (`src/workflow/parse.ts:510`). `role` is read as a trimmed string (`src/workflow/parse.ts:986-987`). `runsPrompt` is true when a step has `prompt` or `prompt_file` (`src/workflow/parse.ts:991`). `roleSpec` comes from `stepRoleSpec(role)` (`src/workflow/parse.ts:993`).

**The chain** (`src/workflow/parse.ts:995-1002`). The refusal is chosen in this order:

1. **Unknown or inadmissible role** (`:996-998`). Condition: the role is not a valid spec, or `isAdmittedRole(roleSpec, bindsItem)` is false (`src/workflow/parse.ts:1598-1606`, where `item_template` needs `bindsItem`).
   - If the step binds an item: `<stepLabel> role must be the id of a role in manifest/roles.yaml, such as review, or a template that reads only its item, such as {{ item.role }}`.
   - Otherwise: `<stepLabel> role must be the id of a role in manifest/roles.yaml, such as review`.
2. **Role in a team workspace** (`:999`). Condition: `workspace` is an object with a `team` key. Message: `<stepLabel> has role <role> but runs in the team workspace, which takes no role's knowledge; remove role`.
3. **Role in a clone with no team revision** (`:1000`). Condition: `workspace` is an object with a `clone` key, and `workspace.clone.team` has no `revision` key. Message: `<stepLabel> has role <role> but its clone installs no team (team: { treatment: none }); give the clone a team revision and selection, or remove role`. The condition checks only `revision`, while the message also asks for a `selection`.
4. **Role on a command step with no prompt** (`:1001`). Condition: `workspace` is not an object (undefined, `read-only`, `new` or `continue`), `commandPair` is set, and `runsPrompt` is false. Message: `<stepLabel> has role <role>, but a command step launches no agent to take the role's knowledge; set role on the prompt step that opens or continues the copy`.

Branches 2 to 4 are reached only when branch 1 does not apply. Branch 4 is reached only when `workspace` is not an object.

**Emission** (`src/workflow/parse.ts:1006-1007`). When `rolePair` is present and `roleProblem` is defined, a diagnostic with code `bad_role` is pushed at the role's location.

**Not verified.** `roleDiagnostics` (`src/workflow/parse-roles.ts:181`) checks it: an undeclared role is reported as `bad_role` (`src/workflow/parse-roles.ts:286-298`, message from `undeclaredRole` at `src/workflow/parse-roles.ts:69-75`). `isRoleId` is at `src/roles.ts:57`, and `isAdmittedRole` calls it (`src/workflow/parse.ts:1600`). `bindsItem` is a local flag set from `forEach` or `item` at each use (`src/workflow/parse.ts:2313`, `src/workflow/engine.ts:816`).

## 6. `/api/context` 500 response

**Route.** `src/dashboard.ts:953`. The handler caches the context result per scope for `KB_SUMMARY_TTL_MS` (`src/dashboard.ts:45`, value 30 seconds, and `src/dashboard.ts:958-970`). The in-flight promise is shared and removed in a `finally` (`src/dashboard.ts:966-967`).

**Success response.** `200`, `Content-Type: application/json`, `Cache-Control: no-store`, body is the JSON of the cached context (`src/dashboard.ts:972-973`).

**Failure response.** The `catch` at `src/dashboard.ts:974` logs `dashboard: /api/context failed: <message>` at debug level (`src/dashboard.ts:975`), then:
- Status: `500`.
- `Content-Type: application/json`. This response sets no `Cache-Control` header (`src/dashboard.ts:976`).
- Body: `{"error":"Failed to load knowledge base health."}` (`src/dashboard.ts:977`).

The response is `JSON.stringify` of that object. The underlying error message is not in the body. It appears only in the debug log.

**Not verified.** On a failed fetch the client sets `kbError` and clears the loading flag (`src/dashboard/client.ts:483`, `loadKb`). `getDashboardContext` (`src/viz.ts:678-684`) builds the viz data and the report, and its improvement section falls back to `null` when it fails.
