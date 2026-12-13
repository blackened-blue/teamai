# 42 Module Detail: tool-* Packages
<!-- search-anchor: Module Detail: tool-* Packages, tool-definitions/src/registry.ts, definitions.ts, index.ts, facts.ts, src/facts.ts, src/definitions.ts, tool-definitions/src/facts.ts, src/index.ts, launch.ts, src/launch.ts, readSession, tool-home, ToolUnavailableError, isReady, writeSession, deleteSession, fakeAgent, listConversations, readClaudeResult, codex-internal, CODEX_HOME, stepLaunchOf -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for tool packages. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



## Scope and commit

- **Scope.** Non-test `.ts` files under `src/` of every `packages/tool-*` package in the teamai-cli repo: 21 packages, 142 files. The `src/testing/` helper folders are included because they are not test files. Excluded: `*.test.ts`, `*.type-test.ts`, `__tests__/`.
- **Commit.** `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Line numbers cite the working tree at that commit.
- **Companion.** The file lists and roles come from `29_Module_Index_Packages_A.md` and `30_Module_Index_Packages_B.md`. This page adds the detail those index rows lack: data paths, config and flags, failure conditions, state paths, and callers.
- **Method.** Each cited line was checked against the source at the commit. Most small files were read whole with Read; for the larger files the cited lines were printed with `grep -n` or `sed -n` and compared. Large files are covered by their exports and the states they handle, not line by line. Anything not traced is named as such. A later revision replaced the caller placeholders of the tool-core modules `launch`, `instance`, `registry`, `reply`, `step-usage`, `fake-cli`, `replay-transcript` and `conformance` with grep-located importers, each checked with Read. A coverage pass 2 traced the three items that were open: the runtime that calls a family's launch profile (`packages/runtime-sandbox/src/step.ts`, through `stepLaunchOf`), the `fakeAgent` importers (`src/fake-agent.ts` section), and the call sites in `conformance.ts` (`replayed`, `describeLaunch`, `describePlatform`). Open items are named where they occur. A coverage pass 3 opened the grep-located caller lines `answer.ts:20`, `headless.ts:39`, `sign-in.ts:57`, `:71` and `:82`, and `registry.ts:30`, each with Read. The tool bodies themselves were not re-read in pass 3: the large tool packages (for example `tool-claude`, `tool-codex`, `tool-opencode`, `tool-core/src/launch.ts`, `tool-core/src/reply.ts`) are still covered by the exports and the states cited from `grep -n` and `sed -n` output, as the Method says.

## Table of contents

- [tool-agy](#tool-agy)
- [tool-claude](#tool-claude)
- [tool-codebuddy](#tool-codebuddy)
- [tool-codex](#tool-codex)
- [tool-copilot](#tool-copilot)
- [tool-core](#tool-core)
- [tool-cursor](#tool-cursor)
- [tool-definitions](#tool-definitions)
- [tool-dsh](#tool-dsh)
- [tool-hermes](#tool-hermes)
- [tool-joycode](#tool-joycode)
- [tool-kiro](#tool-kiro)
- [tool-launch](#tool-launch)
- [tool-muse](#tool-muse)
- [tool-openclaw](#tool-openclaw)
- [tool-opencode](#tool-opencode)
- [tool-pi](#tool-pi)
- [tool-qoder](#tool-qoder)
- [tool-testing](#tool-testing)
- [tool-trae](#tool-trae)
- [tool-zcode](#tool-zcode)

Conventions: `path:line` is relative to `packages/`. "Callers" lists 1 to 3 importers found by grep of the export name, excluding tests.

---

## tool-agy

Antigravity CLI (`agy`). Config root `~/.gemini/config`; conversations in a store beside it, `~/.gemini/antigravity-cli`, plus the Antigravity app store `~/.gemini/antigravity`. teamai reads agy sessions and writes none.

### `src/definitions.ts`
- Home `dir: '.gemini/config'` (`definitions.ts:7`). Installed by home (`:8`).
- User skills at `~/.gemini/config/skills` and `~/.agents/skills` (`:12`). Project skills at `<project>/.agents/skills`, only when the workspace is under the project (`:13`).
- Rules dir `~/.gemini/config/rules` (`:16`) and `<project>/.agents/rules` (`:17`). The owned context block is `teamai-context.md` in the rules dir (`:20`).
- MCP config `~/.gemini/config/mcp_config.json` (`:28`). Project MCP at `<project>/.agents/plugins/teamai/mcp_config.json`, marked `judgedTeamaiOnly` (`:29`).
- Hooks use channel `adapter` with adapter `agy-hooks` (`:31`). `subagentStop: false` and `stopReply: false` (`:31`).
- Token format `agy-transcript` (`:39`). `autoCompact: 'none'` (`:34`).
- Callers: `tool-agy/src/index.ts:4` (imports `tools`); `tool-definitions/src/facts.ts:17` (imports the facts) and `:24` (`BUILT_IN_FACTS`).

### `src/detect.ts`
- Version probe `['agy', '--version']` (`detect.ts:6`). The read extracts the first `\d+.\d+.\d+` match, or `''` when none (`:6`).
- Callers: `tool-agy/src/facts.ts:3` (imports `detect`), `tool-agy/src/index.ts:5`.

### `src/facts.ts`
- Store `{ in: 'tool-home', home: 'agy', dir: '../antigravity-cli' }` (`facts.ts:10`). Resume command `agy --conversation <id>` (`:11`).
- `idFormat: 'uuid'` (`:16`). `readOnly: true` (`:17`). `instanceSessions: false` (`:18`).
- Native tool names set (`:13`).
- Callers: `tool-agy/src/sessions.ts:4` (imports `facts`).

### `src/launch.ts`
- Headless arguments: `--output-format=stream-json`, `--print=<prompt>` (`launch.ts:30`). The comment at `:29` says a bare `-p` would take the next flag as the prompt.
- Interactive arguments: `--prompt-interactive <prompt>` (`launch.ts:27`).
- Unattended flag `--dangerously-skip-permissions` (`launch.ts:17`), added only when `input.unattended` is set (`:21`).
- Optional `--agent`, `--model`, `--effort`, `--conversation` appended when set (`:22` to `:25`).
- Confined run: environment `GEMINI_API_KEY` and `GOOGLE_GEMINI_BASE_URL`, access `read` (`:41`).
- Call mode: prompt over stdin as one stream-json user event (`:45`). Arguments `--input-format=stream-json --output-format=stream-json --print=` (`:46`).
- Reading the reply (`readAgyStream`, `:6` to `:15`): no `result` event gives `{ ok: false }` (`:9`). A status other than `SUCCESS`, or an empty response, gives `failed` with the error text (`:12`). Otherwise `answered(text, tokens)` (`:14`).
- Callers: `tool-agy/src/index.ts:6` (imports `launch`). The launch types are imported by `packages/tool-definitions/src/registry.ts:2` (`StepLaunch`) and by `packages/runtime-tools/src/confined.ts:9` (`CallLaunch`, `ConfinedLaunch`), both from `@teamai/tool-core/launch` (Read verified). The runtime that calls a family's launch profile is the sandbox step runtime: `packages/runtime-sandbox/src/step.ts:38-43` (`stepToolOf`) takes the step profile through `stepLaunchOf` (`packages/tool-definitions/src/registry.ts:36-41`, which returns `family.launch[id]?.step`, Read verified) and passes it to `runStepLaunch` (`step.ts:5`). Other call paths into a family's launch profile were not traced.

### `src/sessions.ts`
- Platform `agy` takes the facts and a factory `new AgyAdapter(agyStoreRoots(storeDir), processes)` (`sessions.ts:10`).
- Callers: `tool-agy/src/index.ts:7` (imports `platforms`); `tool-definitions/src/registry.ts:18` (imports the family as `agy`).

### `src/index.ts`
- Family object `{ tools, launch, platforms, tokens, detect }` (`index.ts:12`). Token map wires `agy-transcript` to `readAgyTranscript` (`index.ts:9`).
- Callers: `tool-definitions/src/registry.ts:18` (imports `family as agy`).

### `src/agy-transcript.ts`
- Reads `<store>/brain/<sessionId>/.system_generated/logs/transcript.jsonl`, `PLANNER_RESPONSE` lines only (`agy-transcript.ts:39`).
- A session id that is not a UUID returns empty tokens with no requests (`:33`).
- Missing `storeDir` throws `agy-transcript reads agy's store: pass it as storeDir.` (`:35`).
- Counts go through `Count`, which coerces numeric strings and falls back to 0 (`:14`). agy 1.4.8 writes strings and counts cache reads inside `input_tokens`, so the input is `max(0, input - cache_read)` (`:48`).
- Loops over stores from `agyStoreRoots` and returns at the first store that has steps (`:37`, `:53`).
- Callers: `tool-agy/src/index.ts:9` (token map, reached through `family.tokens`).

### `src/session-adapter.ts`
- Store files: `conversation_summaries.db` (SQLite, `:103`) and `brain/<id>/.system_generated/logs/transcript.jsonl` (`:97` to `:99`).
- `agyStoreRoots(cliStore)` returns the CLI store and its sibling `antigravity` store (`:77` to `:78`).
- `isReady()` is true when any store has a `brain` directory (`:94`).
- Missing sqlite3 CLI throws `ToolUnavailableError` (`:106` to `:110`).
- A missing summaries database returns `[]` (`:113`). An unsafe session id returns `[]` (`:116`).
- The database is copied to a `mkdtemp` folder under the OS temp dir with prefix `teamai-agy-summaries-` (`:120`). The copy is removed in `finally` (`:128`), so the agy database is not written.
- The sqlite query has a 30 000 ms timeout (`:126`). A non-zero exit throws `sqlite3 could not read <db>` (`:131`).
- Rows of another shape are skipped (`:139`).
- Listing (`listConversations`, `:143`): the CLI store is required. Errors from the app store are swallowed, except `ToolUnavailableError` which is rethrown (`:149` to `:150`).
- `readSession` throws `No agy conversation <id>` when nothing matches (`:211`). `summaryOf` (`:192`) returns the first store that has both the transcript and the row (`:194`).
- `writeSession` throws `READ_ONLY` (`:232` to `:233`). `deleteSession` returns `false` (`:237` to `:238`).
- Callers: `tool-agy/src/sessions.ts:10` (constructs `AgyAdapter`); `tool-agy/src/session-adapter.ts` imports `findSqlite3` and `snapshotSqlite` from `tool-core/src/sessions/sqlite.ts` (`:29`).

---

## tool-claude

Claude Code (`claude`) and two internal builds, `claude-internal` and `tclaude`. Each build has its own home. Session transcripts are JSONL under `<home>/projects`.

### `src/definitions.ts`
- Claude Code home `.claude`, root variable `CLAUDE_CONFIG_DIR`, state file `.claude.json` (`definitions.ts:8`).
- Skills at `~/.claude/skills` (`:10`). Rules at `~/.claude/rules` (`:12`) and `<project>/.claude/rules`, only when the workspace is under the project (`:13`).
- Folder reach is a grant in `permissions.additionalDirectories` of `~/.claude/settings.json` (`:15` to `:17`).
- User context block is `~/.claude/CLAUDE.md` (`:19`). The project block is `teamai-context.md` in the rules dir (`:22`). The retired project file `.claude/CLAUDE.md` is listed for removal (`:25`).
- MCP: user file `~/.claude.json` (`:32`), project file `.mcp.json` (`:36`), with local scope keyed by `git-common-root` (`:35`). Project MCP is gated by `claude-mcp-approval` (`:38`).
- Hooks: user `~/.claude/settings.json` gated by `claude-hooks-enabled` (`:42`). Self hooks read `.claude/settings.json` and `.claude/settings.local.json` (`:45`). `CLAUDE_PROJECT_DIR` is the project directory variable (`:50`). `unwaitedSince: '2.1.119'` (`:54`).
- Internal build `claude-internal` uses home `.claude-internal` (`:79`). Its hook file is assumed, not verified (`:87`). `tclaude` uses home `.tclaude` (`:118`), its hook file `.tclaude/settings.json` (`:129`), and its project `.mcp.json` is `assumed` (`:126`).
- Callers: `tool-claude/src/facts.ts:4` (imports `tools`); `tool-claude/src/launch.ts:2` (imports `tools`).

### `src/detect.ts`
- Version probe `['claude', '--version']` (`detect.ts:6`). The read takes the leading `[\d.]+`, falling back to the raw text (`:6`).
- Callers: `tool-claude/src/facts.ts:3`; `tool-claude/src/index.ts` (`family.detect`).

### `src/facts.ts`
- Each build's platform stores in `tool-home` with dir `projects` (`facts.ts:9`). Resume `<command> --resume <id>` (`:10`).
- `legacyIdWithoutWorkspace: true` (`:16`), `idFormat: 'uuid'` (`:18`), `instanceSessions: true` (`:19`). Images and thinking are on (`:11`).
- Native tool name set (`:12` to `:15`).
- Callers: `tool-definitions/src/facts.ts:2` (imports `facts as claude`).

### `src/launch.ts`
- Unattended flag `--permission-mode bypassPermissions` (`launch.ts:6`), added only when `input.unattended` (`:10`).
- Headless step: `-p <prompt> --output-format stream-json --verbose` (`:21`). `--include-partial-messages` is added when `input.streamsUsage` is set (`:21`). `--max-turns <n>` when `maxTurns` is set (`:18`).
- Interactive step: the prompt is the last argument, with no `-p` (`:17`).
- Optional `--agent`, `--model`, `--effort`, `--resume` (`:11` to `:14`).
- Call mode: `-p --output-format json`, prompt on stdin (`:31`). Read by `readClaudeResult` (`:32`). Resume `--resume <session>` (`:34`). Streams `-p --output-format stream-json --verbose` (`:37`).
- Sign-in variables `CLAUDE_CODE_OAUTH_TOKEN`, `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, with gateway `ANTHROPIC_BASE_URL` (`:27`).
- Confined run: the environment allow list includes the home variable and the `ANTHROPIC_*` model variables (`:43`). Verified only for Claude Code `2.1.308` (`:45`).
- Callers: `tool-claude/src/index.ts:5` (imports `launch`). `readClaudeResult` is also imported by `tool-codebuddy/src/launch.ts:1` and `tool-cursor/src/launch.ts:1`.

### `src/sessions.ts`
- `claudeBuild(platform)` returns the facts plus `adapter(storeDir)` = `new ClaudeCodeAdapter(platform, storeDir)` (`sessions.ts:9`) and `adapterAs(as, storeDir)` (`:10`).
- Callers: `tool-claude/src/index.ts:6` (imports `platforms`); `tool-definitions/src/registry.ts:3` (imports the family as `claude`).

### `src/index.ts`
- `family = { tools, launch, platforms, tokens: { 'claude-jsonl': readClaudeJsonl }, detect }` (`index.ts:9`). The token reader is `tool-core/src/formats/claude-jsonl.ts`.
- Callers: `tool-definitions/src/registry.ts:3`.

### `src/testing/index.ts`
- Fake `claude` executable, version `2.1.199 (Claude Code)` (`testing/index.ts:15`). Recorded fixtures are read from `../fixtures/` (`:4`, `:17` to `:19`).
- Session file: `<CLAUDE_CONFIG_DIR or HOME/.claude>/projects/<claudeProjectDirName(cwd)>/<id>.jsonl` (`:38`). Skipped with `--no-session-persistence` (`:35`).
- `--resume <id>` reuses the id (`:22`). `fail` mode writes the failure record and exits 1 (`:27` to `:30`). Normal exit is 0 (`:50`).
- Subagent mode writes `subagents/agent-a1.jsonl` (`:42` to `:46`).
- Callers: test only. `tool-claude/src/launch.test.ts` imports the fake (grep of `claudeFake`).

---

## tool-codebuddy

CodeBuddy CLI (`codebuddy`), the CodeBuddy IDE (a GUI extension with its own history store), and WorkBuddy (a desktop agent with its own `.workbuddy` home and a SQLite registry). The IDE and WorkBuddy stores are separate from the CLI store.

### `src/definitions.ts`
- CodeBuddy CLI home `.codebuddy`, state file `.codebuddy.json` (`definitions.ts:12`). Home moves to `CODEBUDDY_CONFIG_DIR` when that env var is set (`:6`, `:12`).
- Skills at `~/.codebuddy/skills` (`:19`). Project rules at `<project>/.codebuddy/rules`, `cwdOnly` (`:20` onward).
- User MCP read order `.codebuddy/.mcp.json`, then `.codebuddy/mcp.json`, then `~/.codebuddy.json` in the config dir (`:42`). Project MCP reads `.mcp.json` or `mcp.json` with approval gate `codebuddy-mcp-approval` (`:49`).
- WorkBuddy home `.workbuddy`, `installedBy: 'own-root'` (`definitions.ts:82` to `:83`). Its user rules are `~/.workbuddy/rules` (`:89`). Its MCP read order mirrors CodeBuddy's, with `.workbuddy/.mcp.json` first (`:112`). Its project MCP reads are `cwdOnly` (`:118`).
- Callers: `tool-codebuddy/src/facts.ts:4` (imports `tools`); `tool-definitions/src/registry.ts:8` imports the family as `codebuddy`.

### `src/detect.ts`
- CLI probe `['codebuddy', '--version']`, raw text kept (`detect.ts:5`).
- IDE version read from app bundles `/Applications/CodeBuddy.app` and `/Applications/CodeBuddy CN.app` (`:6`). WorkBuddy reads `/Applications/WorkBuddy.app` (`:7`).
- Callers: `tool-codebuddy/src/index.ts:5` (imports `detect`).

### `src/facts.ts`
- `codebuddy` store `tool-home` / `codebuddy` / `projects` (`facts.ts:10`). Comment at `:9` records the bundle rule: `<CODEBUDDY_CONFIG_DIR or ~/.codebuddy>/projects`.
- `codebuddy-ide` store `ide-history` (`facts.ts:23`). Resume `codebuddy-ide --resume <id>` (`:24`).
- `workbuddy` store `tool-home` / `workbuddy` / `projects` (`:38`). `sqliteRegistrationOnWindows: true` (`:45`).
- Callers: `tool-codebuddy/src/sessions.ts:6` (imports `facts`); `tool-definitions/src/facts.ts` (imports the family facts).

### `src/launch.ts`
- Unattended flag `--permission-mode bypassPermissions` (`launch.ts:3`), added only when `input.unattended` (`:7`).
- Interactive step: prompt last, no `-p` (`:13`). Headless step: `-p <prompt> --output-format stream-json --verbose` (`:16`). `--max-turns` is set from `maxTurns` (`:14`).
- No `--effort` flag (comment at the file head). Call mode: `-p --output-format json`, read by `readClaudeResult` (`:23`).
- Sign-in variables `CODEBUDDY_API_KEY`, `CODEBUDDY_AUTH_TOKEN` (`:22`). Confined env includes `CODEBUDDY_CONFIG_DIR` as the home variable, access `full` (`:27`).
- WorkBuddy has no launch profile of its own: its `launch` value is `codebuddy`, so it runs the CodeBuddy profile.
- Callers: `tool-codebuddy/src/index.ts:6` (imports `launch`).

### `src/sessions.ts`
- `codebuddy` adapter `new CodeBuddyAdapter(storeDir)` (`sessions.ts:12`). `codebuddy-ide` adapter `new CodeBuddyIdeAdapter()` (`:16`). `workbuddy` adapter `new WorkBuddyAdapter(storeDir, processes)` (`:20`).
- Callers: `tool-codebuddy/src/index.ts:7` (imports `platforms`).

### `src/index.ts`
- Family entry with `tokens: { codebuddy: readCodebuddy }` (`index.ts:9`). The family covers the CLI, the IDE and WorkBuddy.
- Callers: `tool-definitions/src/registry.ts:8`.

### `src/codebuddy-adapter.ts` (CLI session adapter)
- Store is `storageRoot`, set by the constructor (`codebuddy-adapter.ts:253` to `:255`). Each project directory is `encodeCwdCodeBuddy(cwd)` (`:266`, encoder at `tool-core/src/sessions/fs.ts:84`). Session files are `<projectDir>/<id>.jsonl`.
- `isReady()` is true when the store dir exists (`:258` to `:259`).
- Listing walks every project directory's `.jsonl` files, sorted (`:327` to `:333`).
- `readSession` throws `CodeBuddy session file not found: session_id=<id>` (`:454`). A subagent folder `<id>/subagents/*.jsonl` is read by `readSubagents` (`:441` to `:445`).
- `writeSession` derives the target id with `deriveTargetSessionId` (`:650` to `:655`) and writes `<storeRoot>/<encodeCwdCodeBuddy(cwd)>/<id>.jsonl` (`:657` to `:658`).
- `deleteSession` asserts a safe id (`:828`), unlinks every matching `.jsonl` (`:835`), and removes the same-named subdirectory (`:842` to `:845`). Unlink errors are ignored (`:837` to `:838`).
- Callers: `tool-codebuddy/src/sessions.ts:12` (constructs it).

### `src/codebuddy-ide-adapter.ts` (IDE adapter)
- Reads the IDE history through `ide-history.ts`. `isReady()` is true when any IDE history root exists (`listIdeHistoryRoots().length > 0`, `codebuddy-ide-adapter.ts` `isReady` method).
- Listing filters by `hashWorkspace(projectPath)` (`codebuddy-ide-adapter.ts:197`).
- `readSession` throws `CodeBuddy IDE session not found: session_id=<id>` (`codebuddy-ide-adapter.ts:288`).
- Write requires an absolute working directory. A relative or placeholder cwd throws (`codebuddy-ide-adapter.ts:459`). A failed sync throws `CodeBuddy IDE write failed: <reason>` (`:473`).
- Callers: `tool-codebuddy/src/sessions.ts:16` (constructs it).

### `src/ide-history.ts` (IDE sidebar history store)
- Data root from `getUserDataBase()` (`ide-history.ts:155`): env override `TEAMAI_CODEBUDDY_IDE_DATA` (`:159`); macOS `~/Library/Application Support/CodeBuddyExtension/Data` (`:166`); Windows `%APPDATA%` (`:169`); other platforms `XDG_CONFIG_HOME` or `~/.config` (`:175`).
- Instance layout: `<base>/<extId>/CodeBuddyIDE/<instId>/history` and the default instance `<base>/<extId>/CodeBuddyIDE/history` (`listIdeHistoryRoots`, `:192`; layout comment at `:186` to `:187`).
- Workspace folder is `md5(realpath(cwd))` (`hashWorkspace`, `:114`, hash at `:128`). A non-absolute cwd returns `null` (`:116`).
- `index.json` holds `conversations` and `current`. Reads fall back to `.index_bak.json` when corrupt (`readIndex`, `:519` to `:535`). An unreadable index gives an empty list (`:533`).
- `writeIndex` copies the old file to `.index_bak.json` before writing (`:538`, backup at `:544`). A failed write removes the temp file and rethrows (`:561` to `:562`).
- `writeIdeSession` (`:706`) returns `skipped` with `CodeBuddy IDE storage not found` when no history directory exists (`:709` to `:714`). A message folder without the `.teamai-migrated` marker is renamed to `messages.backup-<timestamp>` (`:746` to `:750`). A marked folder has its `.json` messages removed (`:751` to `:754`).
- `removeConversation` writes back only when the list changed (`:582` to `:590`). Conversation directories are removed recursively (`:594`).
- Callers: `tool-codebuddy/src/codebuddy-ide-adapter.ts:470` (`writeIdeSession`) and `:480` (`deleteIdeSession`). Grep of `writeIdeSession` and `deleteIdeSession` in `src` and `packages` (non-test) found no caller outside the package (`ide-history.ts:706` defines it).

### `src/codebuddy-tokens.ts`
- `readCodebuddy` (`:168`) returns empty tokens when no `transcriptPath` (`:170`). Other files go to `readCliJsonl` (`:172`), and `index.json` goes to `readIdeIndex` (`:176`).
- IDE reads retry while the index has no tokens and the source is not settled: 8 attempts (`FLUSH_ATTEMPTS`, `:160`) with 250 ms between them (`FLUSH_RETRY_MS`, `:161`, delay at `:182`).
- Subagent transcripts are read from `<id>/subagents/*.jsonl` (`:87` to `:90`).
- Callers: `tool-codebuddy/src/index.ts:3` and `:9`.

### `src/workbuddy-adapter.ts`
- Class at `:196`. Session store is the storage root from the registry. Missing root gives `null` (`:232`, `:240`).
- `readSession` throws `WorkBuddy session file not found: session_id=<id>` (`:364`).
- Writing a session calls `registerWorkBuddySession` (`workbuddy-adapter.ts:738`), and deleting calls `unregisterWorkBuddySession` (`:776`). Both are imported at `:44`.
- Callers: `tool-codebuddy/src/sessions.ts:20` (constructs it).

### `src/workbuddy-store.ts`
- DB path is `workbuddy.db` beside the projects store, i.e. `<home>/workbuddy.db` (`workbuddy-store.ts:29` to `:30`).
- SQL runs through the sqlite3 CLI with the script on stdin (`:37` to `:59`). Missing sqlite3 returns `{ ok: false, reason: 'sqlite3 CLI not found' }` (`:41`).
- Account id `user_id` sources, in order: existing `sessions` rows, the `connectors/<uuid>` folder names, then a UUID in `app/sessions.json`. Returns `null` when none (`:120`). The device id is deliberately not used (comment above `readUserId`).
- `registerWorkBuddySession` returns `workbuddy.db not found` (`:151`) or `no existing session row to derive user_id from` (`:158`). Otherwise it upserts `workspaces` and `sessions` with `ON CONFLICT DO UPDATE` (`:170` to `:180`).
- `unregisterWorkBuddySession` deletes the session row (`:198`).
- Callers: `tool-codebuddy/src/workbuddy-adapter.ts:738` and `:776`.

### `src/testing/ide-history.ts`
- Test fixture layout: `CodeBuddyExtension/Data` under a given home (`testing/ide-history.ts:11`), instance history `ext-a/CodeBuddyIDE/ext-a/history` (`:16`), default instance `ext-b/CodeBuddyIDE/history` (`:21`). `md5` helper at `:25`.
- Callers: `tool-codebuddy/src/codebuddy-ide-adapter.test.ts:22` and `ide-history.test.ts:7` (test-only).

---

## tool-codex

Codex CLI (`codex`) and two internal builds, `codex-internal` and `tcodex`. Each has its own home and rollout store. Sessions are rollout JSONL files under `<home>/sessions`. There is no version detector, because `codex --version` writes helpers into the default home when `CODEX_HOME` is unset (`facts.ts:39` to `:42`).

### `src/definitions.ts`
- Codex home `.codex`, root variable `CODEX_HOME` (`definitions.ts:7`). Skills at `$CODEX_HOME/skills` and `~/.agents/skills` (`:11`).
- User rules are inline in `AGENTS.md` (`:15`). The user block file is `~/.codex/AGENTS.md` (`:19`). Project rules and blocks come through the session hook probe `codex-hooks` (`:16`, `:20`). The retired project file `AGENTS.md` is listed (`:21`).
- Agents at `~/.codex/agents` and `<project>/.codex/agents`, gated by `codex-project-trust` (`:24` to `:25`).
- MCP at `~/.codex/config.toml` (`:28`). The project copy is read from `<project>/.codex/config.toml` with the same trust gate (`:29`).
- Hooks at `~/.codex/hooks.json` (`:32`) and `<project>/.codex/hooks.json` (`:33`). `unwaitedSince: '0.148.0'` (`:42`). The shell is `-c` with no login flag (comment `:44` to `:46`).
- `projectFromHome: true` (`:54`). Token format `codex-rollout` (`:56`).
- `codex-internal` home `.codex-internal` (`:70`), hook file assumed (`:82`). `tcodex` home `.tcodex` (`:113`), hook file assumed (`:125`).
- Callers: `tool-codex/src/facts.ts:3` (imports `tools`); `tool-codex/src/launch.ts:5` (imports `tools`); `tool-codex/src/index.ts:3`.

### `src/facts.ts`
- Platform stores: `$CODEX_HOME/sessions` for `codex` (`facts.ts:8`), `codex-internal` home `codex-internal` (`:18`), and `tcodex` home `tcodex` (`:28`). All use dir `sessions` and `instanceSessions: true` (`:15`, `:25`, `:35`).
- Resume commands: `codex resume <id>` (`:9`), `codex-internal --resume <id>` (`:19`), `tcodex --resume <id>` (`:29`).
- Native tool names: `bash`, `edit_file`, `read_file`, `write_file` (`:11`).
- `detect: {}` (`:43`). No version reader is provided.
- Callers: `tool-codex/src/sessions.ts:3` (imports `facts`); `tool-definitions/src/facts.ts:3` (imports `facts as codex`).

### `src/launch.ts`
- `HOME_VARIABLE` is `CODEX_HOME` (`launch.ts:7`).
- Install discovery: `installs: () => desktopCodexBinaries()` (`:53`).
- Sign-in variables `OPENAI_API_KEY` and `CODEX_API_KEY` (`:54`).
- Call mode: `exec --json --skip-git-repo-check -o <lastMessageFile> -` with the prompt on stdin (`:55`).
- Reply reading (`readCodexExec`, `:15` to `:29`): the `-o` last-message file gives the answer (`:16`). Without it, the last `error` or `turn.failed` JSON line gives the failure message (`:18` to `:26`). A non-empty message answers with the token usage from `readToolMetadata` (`:28`).
- Step arguments (`stepArgs`, `:38` to `:48`): `--add-dir <resultDir>` is placed before `resume` because codex-cli 0.167.0 refused the result write without it (`:35` to `:36`, `:42`). Interactive mode has no `exec` (`:44`). Headless mode is `exec ... --json` (`:47`). Effort passes `-c model_reasoning_effort=<effort>` (`:41`).
- Unattended flag `--dangerously-bypass-approvals-and-sandbox` (`:31`), added only when `input.unattended` (`:39`).
- Model: headless steps pass `--model` from `input.model`, else the agent's model (`:45`, `:47`). Interactive steps pass only `input.model` (`:44`).
- Calls have no resume: the call profile has no `resume` field (`:55`), so `callLaunch` appends no resume arguments (`packages/tool-launch/src/call-launch.ts:130-133`).
- `resultDirRule` (`packages/tool-core/src/launch.ts:122`) builds a Claude-style `--allowedTools` rule. Claude and CodeBuddy use it; Codex does not.
- Confined run: environment `CODEX_HOME`, `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `CODEX_API_KEY` (`:59`). Verified only for `codex-cli 0.163.0` (`:59`).
- Callers: `tool-codex/src/index.ts:4` (imports `launch`); `desktopCodexBinaries` is imported from `codex-desktop.ts:4`.

### `src/codex-desktop.ts`
- Candidate macOS binaries: `/Applications/ChatGPT.app` and `~/Applications/ChatGPT.app` under `Contents/Resources` (`codex-desktop.ts:11` to `:15`), plus `/Applications/Codex.app` (`:16`).
- Windows: reads `%LOCALAPPDATA%\OpenAI\Codex\bin` (`:19` to `:22`). An unreadable or missing `LOCALAPPDATA` returns the macOS list only (`:21`, `:25`). The newest `codex.exe` by mtime is appended (`:27` to `:34`).
- Callers: `tool-codex/src/launch.ts:53`.

### `src/sessions.ts`
- `codex`, `codex-internal` and `tcodex` adapters are `new CodexAdapter(platform, storeDir, host)` (`sessions.ts:9`, `:14`, `:19`). `adapterAs` takes an explicit platform (`:10`, `:15`, `:20`). The adapter class is in `tool-core/src/formats/codex.ts`.
- Callers: `tool-codex/src/index.ts:5` (imports `platforms`).

### `src/index.ts`
- Family `{ tools, launch, platforms, tokens: { 'codex-rollout': readCodexRollout }, detect: {} }` (`index.ts:8`). The token reader is `tool-core/src/formats/codex-rollout.ts`.
- Callers: `tool-definitions/src/facts.ts:3` (imports `facts as codex`); `tool-definitions/src/registry.ts:4` (imports `family as codex`).

### `src/testing/index.ts`
- Fake `codex` version `codex-cli 0.167.0` (`testing/index.ts:20`). Recorded rollouts come from fixtures (`:24`, `:26`).
- Sessions root is `$CODEX_HOME/sessions` (`:38`). A resume id with no matching rollout writes `thread/resume failed ... no rollout found` and exits 1 (`:41` to `:42`).
- A new rollout goes to `sessions/YYYY/MM/DD/rollout-<time>-<thread>.jsonl` (`:84` to `:86`). The process exits 1 when the fake run is set to fail, else 0 (`:89`).
- Callers: `tool-codex/src/testing/index.ts` names `fakeAgent` only in a comment (`:6`) and is re-exported by `testing/index.ts:93`. The `fakeAgent` importer of the codex fixtures is the test `packages/tool-codex/src/testing/fake-agent.test.ts:8`; no non-test importer was found (see `src/fake-agent.ts` above).

### `src/testing/fake-codex.ts`
- Writes a fake `codex` launcher and a server script under the install dir (`installFakeCodex`, `fake-codex.ts:117`). Default version `0.163.0` (`:121`). On Windows it writes `codex.cmd` (`:126`).
- `--version` prints `codex-cli <version>` (`:24` to `:28`) and appends a line to `codex.version-runs` for counting (`:25`, read by `fakeCodexVersionRuns` at `:132`). It creates `$CODEX_HOME/tmp/arg0` first (`:27`).
- Options come from `$CODEX_HOME/fake.json` (`:36`). State is `$CODEX_HOME/fake-state.json` (`:38`, saved at `:40`). `readFakeCodexState` (`:147`) and `writeFakeCodexOptions` (`:156`) are the test accessors.
- Hooks are read from `$CODEX_HOME/hooks.json` and each trusted project's `.codex/hooks.json` (`:63`, `:69`).
- Callers: `tool-codex/src/testing/index.ts` re-exports this module (`:93`).

---

## tool-copilot

GitHub Copilot CLI (`copilot`). Home `~/.copilot`, moved by `COPILOT_HOME` (`definitions.ts:6`). teamai reads Copilot sessions and writes none. Copilot tokens come from the session-end hook totals, not from a transcript reader (`index.ts:6`).

### `src/definitions.ts`
- Home `.copilot` with move variable `COPILOT_HOME` (`definitions.ts:6`). Skill load call `skill` (`:7`).
- User skills `~/.copilot/skills` (`:9`). Project skills `<project>/.github/skills` (`:10`).
- User rules `~/.copilot/instructions` (`:13`). Project rules `<project>/.github/instructions` (`:14`).
- User block `~/.copilot/copilot-instructions.md` (`:17`). Project block is inlined only for the `applyTo: "**"` glob, written as `teamai-context.instructions.md` (`:18` to `:21`).
- MCP: user `~/.copilot/mcp-config.json` (`:33`). Project `.github/mcp.json`, gated by `copilot-folder-trust` (`:34`).
- Hooks: user `~/.copilot/hooks/teamai.json` (`:37`). Repo hooks `.github/hooks/teamai.json` are read only in a trusted folder (`:38` to `:40`).
- Token format `copilot-shutdown` (`:54`). `needsBundle: true` (`:45`).
- Callers: `tool-copilot/src/facts.ts:3` (imports `tools`); `tool-definitions/src/facts.ts:15` (imports `facts as copilot`); `tool-definitions/src/registry.ts:16` (imports `family as copilot`).

### `src/facts.ts`
- One append-only `events.jsonl` per session under `<copilot home>/session-state/<id>/` (`facts.ts:8` to `:9`). Resume `copilot --resume <id>` (`:10`).
- `readOnly: true` (`:18`). `instanceSessions: false` (`:19`). `thinking: false, images: false` (`:11`).
- `detect: {}` (`:24`). No version reader.
- Callers: `tool-copilot/src/sessions.ts:4` (imports `facts`).

### `src/launch.ts`
- Headless call: `-p <prompt> -s` with the prompt as an argv element (`launch.ts:8`). `-s` prints only the reply. The comment at `:6` says Copilot 0.0.x has no JSON output to read tokens from.
- Reply read by `readPlainReply` (`:8`).
- Callers: `tool-copilot/src/index.ts:3` (imports `launch`).

### `src/index.ts`
- Family `{ tools, launch, platforms, tokens: {}, detect: {} }` (`index.ts:7`). Empty token map.
- Callers: `tool-definitions/src/registry.ts:16`.

### `src/sessions.ts`
- `copilot` adapter `new CopilotAdapter(storeDir)` (`sessions.ts:10`).
- Callers: `tool-copilot/src/index.ts:4` (imports `platforms`).

### `src/session-adapter.ts`
- The store is read through `readdirSync` of `storageRoot`, taking `<entry>/events.jsonl` for each entry (`session-adapter.ts:158` to `:163`). A missing root lists nothing (`:159`).
- `isReady()` is `fs.existsSync(storageRoot)` (`:156`).
- A file not named `events.jsonl` is ignored (`:75`). A session id that is not a UUID is ignored (`:78`).
- `workspace.yaml` beside the event log gives the workspace (`:54`). Its parse failure is swallowed (`:58`).
- A log that fails to parse is skipped with a debug line, so one damaged session does not hide the others (`readCopilotFile`, `:141` to `:147`; debug call at `:145`).
- `readSession` throws `No Copilot session <id>` when nothing matches (`:200`).
- `writeSession` throws `ToolUnavailableError` with `TeamAI cannot write Copilot sessions: Copilot resumes only its own event log.` (`:219`).
- `deleteSession` returns `false` (end of `CopilotAdapter`).
- Callers: `tool-copilot/src/sessions.ts:10` (constructs it).

---

## tool-core

Shared vocabulary and adapters for every tool family. It has no tool of its own. Per-tool facts live in each family's `definitions.ts`, and this package reads them through the shared types.

### `src/definition.ts`
- Types for a tool's descriptor: `McpFormat` (`definition.ts:4`), `RuleFormatId` (`:7`), `DescriptorIds` (`:14`), `Evidence` (`:22`, one of `verified`, `source`, `docs`, `assumed`), `PromptForm` (`:32`), `ToolDescriptor` (`:416`).
- Sentinel values: `UNKNOWN_READS` (`:482`), `NONE` (`:485`), `UNKNOWN` (`:488`).
- Callers: every `tool-*/src/definitions.ts` (imports `ToolDescriptor` or sentinels), for example `tool-claude/src/definitions.ts:1`.

### `src/detect.ts`
- `VersionDetector` (`detect.ts:8`) is either a probe command (`probe`) or macOS app bundles (`apps`).
- `readVersion` (`:16`) reads the app bundle first and returns the first non-empty version, else `''` (`:17` to `:24`). For a probe it runs `[command, ...args]` through the injected `VersionProbe` (`:13`, `:27` to `:29`) and feeds the output to the detector's `read`.
- `readPlistVersion(appPath)` (`:33`) reads an app's Info.plist version, or `''` when it has none.
- Callers: `tool-claude/src/detect.ts:1` and `tool-codebuddy/src/detect.ts:1` (type import).

### `src/family.ts`
- `ToolFamilyFacts` (`family.ts:12`) holds the facts every command loads: tools, platform facts and the version detectors (`detect`, `:16`). `ToolFamily` (`:25`) adds the launch profiles, the platform definitions and the token formats.
- Callers: `tool-claude/src/index.ts:1`, `tool-codex/src/index.ts:1`.

### `src/instance.ts`
- `ToolInstance` (`instance.ts:6`) is a team or member tool instance layered over a shipped definition. `INSTANCE_KEYS` (`:22`) lists its allowed keys: `schemaVersion`, `name`, `extends`, `command`, `home`, `paths`.
- Callers (Read verified): `packages/tool-core/src/registry.ts:1` (types `InstancePlatform`, `ToolInstance`), `src/launch-registry.ts:4` and `src/tool-home.ts:8` (type `ToolInstanceHome`), `src/tool-instances.ts:7` (`INSTANCE_KEYS` and types), and `src/tool-registry.ts:1` (type `InstancePlatform`). Every import is a type or a constant; none calls a function here.

### `src/launch.ts`
- Access levels for confined runs: `ACCESS_LEVELS` = `answer`, `read`, `full` (`launch.ts:7`). Guarantee levels `CONFINED_LEVELS` = `best-effort`, `verified` (`:12`).
- `CallReading` (`:17`) is the result of reading a headless call: `ok` with the text, tokens and session, or `ok: false` with a message.
- `ASSUMED_OPENCODE_MAJOR` = 2 (`:29`). `opencodeMajorOf` (`:35`) reads the major version from printed text and falls back to 2 when none is found (`:38` to `:39`).
- `CallInput` (`:42`), `StepArgsInput` (`:79`), `StepLaunch` (`:109`) are the profile shapes the family launch files fill.
- `readClaudeResult` (`:235`) reads a Claude-style `-p --output-format json` reply. It is used by `tool-claude/src/launch.ts:32`, `tool-codebuddy/src/launch.ts:1` and `tool-cursor/src/launch.ts:1`.

### `src/registry.ts`
- `makeToolRegistry` (`registry.ts:45`) builds a registry that resolves a tool id to its instances and session platforms. `RegisteredTool` (`:7`), `ResolvedTool` (`:12`) and `ToolRegistry` (`:19`) are its types.
- Callers (Read verified): `src/tool-registry.ts:3` imports `makeToolRegistry` and `ResolvedTool` from `@teamai/tool-core/registry`. The grep for this module also matches `src/providers/registry.ts`, which is a different registry (`@teamai/provider-core/registry`) and is not a caller.

### `src/reply.ts`
- `extractReply(text, schema)` (`reply.ts:17`) returns a JSON value that passes the zod schema, taken from fenced blocks or the prose tail. It returns `undefined` when none passes.
- Callers (Read verified): `packages/runtime-tools/src/confined.ts:10`, `packages/runtime-paseo/src/conversation.ts:15`, `packages/runtime-sandbox/src/judge.ts:4`, `src/enrich-with-ai.ts:5`, `src/iwiki-dual.ts:11`, and `src/workflow/runtimes/tool-caller.ts:12`.

### `src/step-usage.ts`
- `StepTokenFormat` (`step-usage.ts:19`) is the key of the step-format table. `StepUsage` (`:28`) is either `measured` with usage or `unmeasured` with a cause and the next action. `UNTIMED_TURN` (`:31`) is the untimed value.
- `stepUsage` (`:67`) maps a step's transcript format to its reader and reports tokens the way the tool's end-of-run usage does. It rethrows a non-schema error (`:50`).
- Callers (Read verified): `packages/runtime-paseo/src/usage.ts:8` (`stepUsage` and types), `packages/runtime-paseo/src/conversation.ts:12` (`UNTIMED_TURN`, type `Unmeasured`), `packages/runtime-t3/src/conversation.ts:10` (`stepUsage`, `UNTIMED_TURN`), `packages/runtime-t3/src/sessions.ts:4` (type `StepTokenFormat`), `packages/tool-launch/src/run-step-launch.ts:7` (type `Unmeasured`), and `src/workflow/steps/prompt.ts:27` (type `Unmeasured`).

### `src/tokens.ts`
- `TokenUsage` (`tokens.ts:15`), `emptyTokenUsage` (`:30`), `addTokenUsage` (`:42`), `totalTokens` (`:35`).
- `TokenSource` (`:59`), `TokenRequest` (`:68`), `TokenReading` (`:85`), `TokenFormat` (`:98`) are the reader contract. Each family's token map (for example `tool-claude/src/index.ts:9`) maps a format name to a reader of this type.
- `INTERVENTION_SCAN_MAX_BYTES` = 50 MiB (`:101`) caps the scan. `forEachJsonLine` (`:108`) streams the lines that contain one of the given markers.
- Callers: `tool-claude/src/index.ts:9` (family token map).

### `src/usage-limit.ts`
- `isUsageLimitText(text)` (`usage-limit.ts:10`) matches the usage-limit messages of the tools, such as `you've hit your usage limit` and `claude ai usage limit reached`.
- Callers: `tool-core/src/stdout.ts:3` (imports it); `packages/runtime-paseo/src/conversation.ts:13` (imports it).

### `src/stdout.ts`
- `ToolReport` (`stdout.ts:24`): the output of one run, with `tokens`, `cost`, `session`, `reachedMaxTurns` and `unfinished` (`:33`). `unfinished` marks stdout that ends before the tool's final result.
- `ErrorKind` is `usage_limit` or `other` (`:44`). `stoppedOnUsageLimit(report, text)` (`:47`) decides from the report and its error text.
- `readToolMetadata(stdout)` (`:284`) reads a run's report. `toolStdout(adapter, stdout)` (`:491`) selects the adapter's parser. `budgeted(tokens)` (`:223`) counts tokens the way a budget does.
- `agyRun(stdout)` (`:314`) reads the agy `result` event. `tokenMeter(adapter)` (`:386`) returns a line-by-line token meter for budgeted runs.
- Callers: `tool-launch/src/call-launch.ts:151` (uses `stoppedOnUsageLimit` and `toolStdout`); `tool-codex/src/launch.ts:3` (imports `readToolMetadata`); `tool-agy/src/launch.ts:2` (imports `agyRun`); `tool-launch/src/run-step-launch.ts:6` (imports `tokenMeter` and `budgeted`).

### `src/sessions/base.ts`
- `SessionMeta` (`base.ts:10`), `SessionReadRef` (`:29`), `Subagent` (`:44`) and `SubagentsRead` (`:58`) are the adapter result types.
- `ToolUnavailableError` (`:65`) marks a tool or store that cannot be used. `AgentAdapter` (`:69`) is the abstract base every adapter extends.
- Callers: `tool-agy/src/session-adapter.ts:22` (imports `ToolUnavailableError`).

### `src/sessions/fs.ts`
- Working-directory encoding. `encodeCwdClaude` (`fs.ts:62`) calls `claudeProjectDirName` (`:50`). `encodeCwdGeneric` (`:71`) maps every non-alphanumeric character to `-`. `encodeCwdCodeBuddy` (`:84`) replaces `/`, `\` and `:` with `-`, then trims and collapses repeated `-`. The comment at `:66` to `:69` gives the generic example.
- Decoding is best-effort. `decodeCwdClaude` (`:116`) returns the encoded string unchanged. `bestEffortDecodeCwdClaude` (`:131`) checks candidates against the disk (`:136`, `:138`). `decodeCwdGeneric` (`:149`).
- JSONL helpers: `readJsonl` (`:171`), `readJsonlHead` (`:200`), `writeJsonl` (`:238`). `writeJsonl` writes a temp file with flag `wx` (`:249`) and throws on error (`:253`).
- Stat helpers: `fileExists` (`:270`), `dirExists` (`:278`). `scanFiles` (`:291`) walks a directory and skips a permission-denied folder through the `skipped` callback (`:303`).
- `safeFileName` (`:370`) sanitizes an attached image name, with fallback `image.png`. `removeDirRecursive` (`:384`).
- Callers: `tool-claude` and `tool-codebuddy` adapters (for example `tool-codebuddy/src/codebuddy-adapter.ts:266` uses `encodeCwdCodeBuddy`); `src/session-flow/scrub.ts:26` imports `claudeProjectDirName`.

### `src/sessions/ids.ts`
- `SessionIdFormat` (`ids.ts:26`) is `uuid`, `opencode` or `hermes`.
- `deriveTargetSessionId` (`ids.ts:39`) derives the id a target tool receives: a sha256 over the target platform, the canonical cwd and the source id (`:117`). It throws when the input is invalid (`:55`).
- `deriveOpencodeMessageIds` (`:79`) derives OpenCode message ids from the created times.
- Callers: `tool-codebuddy/src/codebuddy-adapter.ts:650` (calls `deriveTargetSessionId`).

### `src/sessions/ir.ts`
- Canonical session representation: `TextBlock` (`ir.ts:22`), `ThinkingBlock` (`:27`), `ToolCallBlock` (`:33`), `ToolResultBlock` (`:66`), `ImageBlock` (`:80`), and the union `ContentBlock` (`:97`).
- `blockFromDict` (`:145`) throws `Unknown content block type` for an unrecognized type (`:187`).
- `Message` (`:202`), `Session` (`:276`), with `sessionToDict` (`:299`) and `sessionFromDict` (`:333`) for round trips.
- Callers: every adapter imports the IR types (for example `tool-agy/src/session-adapter.ts:23`).

### `src/sessions/platform.ts`
- `SessionStore` (`platform.ts:13`), `SessionPlatformFacts` (`:23`), `SessionHost` (`:48`) are the store facts a platform declares and the host it is given.
- `locatesOwnStore(platform)` (`:80`) tells a platform that finds its own store (for example Cursor and OpenCode) from one that is stored in the home.
- Callers: every `tool-*/src/facts.ts` imports `SessionPlatformFacts` from this file (for example `tool-claude/src/facts.ts:2`).

### `src/sessions/sqlite.ts`
- `findSqlite3(platform)` (`sqlite.ts:21`) scans `PATH` for the `sqlite3` binary (`:24` to `:27`) and returns `null` when none exists.
- `snapshotSqlite(sqlite3, db, target, exec)` (`:52`) copies a live database into a snapshot with the sqlite3 backup command, so the source is not written. A missing `-shm` file is tolerated (`:53` to `:56`). A failed backup throws `sqlite3 could not snapshot <db>` (`:65`).
- Callers: `tool-agy/src/session-adapter.ts:29`; `tool-codebuddy/src/workbuddy-store.ts:25` (imports `findSqlite3`).

### `src/sessions/title.ts`
- `cutTitle(text, maxLen)` (`title.ts:16`) cuts a title to a length. `maskCutSecret` (`:27`) masks secret values in a title. `isInjectedText` (`:60`) recognizes injected wrapper text. `fallbackTitle(sessionId)` (`:124`) makes the fallback title.
- Callers: `tool-agy/src/session-adapter.ts:27` (imports `fallbackTitle`); `tool-codebuddy/src/codebuddy-adapter.ts:47` (imports `cutTitle`, `isInjectedText`).

### `src/formats/claude-code.ts`
- `ClaudeCodeAdapter` (`claude-code.ts:456`). Store is `~/.claude/projects/<encoded-cwd>/<session>.jsonl` (header `:4`). The constructor takes the platform and the store (`:464`).
- `isReady()` (`:470`). `resolveProjectDir` uses `encodeCwdClaude` (`:476`). `findSessionFile` builds `<dir>/<id>.jsonl` (`:484`, `:493`).
- `listConversations` (`:501`). `readSession` throws `Claude Code session not found` when no file matches (`:624`).
- `readSubagents` reads `<session>/subagents/*.jsonl` with `*.meta.json` (`:641`, `:646`).
- `writeSession` writes `<storeRoot>/<encodeCwdClaude(cwd)>/<id>.jsonl` (`:921` to `:922`). `deleteSession` unlinks the file (`:1113`).
- Callers: `tool-claude/src/sessions.ts:9`; `tool-qoder/src/sessions.ts:9`, `:14`.

### `src/formats/claude-jsonl.ts`
- `readClaudeJsonl` (`claude-jsonl.ts:57`) reads per-request token usage from Claude transcripts. Usage fields are `input_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens` (`:14` to `:17`), mapped at `:39` to `:42`.
- Messages with the model `<synthetic>` are skipped (`:9`, comment `:54`).
- Callers: `tool-claude/src/index.ts:2`; `tool-qoder/src/index.ts:2`.

### `src/formats/codex-rollout.ts`
- `readCodexRollout` (`codex-rollout.ts:178`) reads Codex rollout token usage. The comment at `:11` states that `input_tokens` already includes both cache buckets, so cache is not added twice.
- Callers: `tool-codex/src/index.ts:2`; `tool-joycode/src/index.ts:2`.

### `src/formats/codex.ts`
- `CodexAdapter` (`codex.ts:349`). Store is the platform's `sessions` directory, such as `~/.codex/sessions` (doc `:355` to `:357`). The constructor takes the platform, store and host (`:357`).
- Listing includes active rollouts and rollouts under `archived_sessions` (`:376` to `:378`). `listConversations` takes an `archived` flag (`:448`).
- `readSession` throws `Codex session not found: <id>` (`:544`). `readSubagents` (`:640`).
- `writeSession` (`:882`) writes a rollout that Codex can index. It may run `codex migrate-rollouts --apply --thread <id> --json` (`:1136`) to convert a fresh legacy rollout.
- `deleteSession` (`:1348`) scopes the lookup first (comment `:1350`), unlinks the rollout (`:1361`), then unregisters the thread (`:1358`).
- `unregisterThread` (`:1375`) removes the thread from `state_5.sqlite` (`:1390`) and `thread_history_1.sqlite` (`:1397`). It throws when the sqlite3 CLI is missing (`:1411`), naming the thread and saying nothing was deleted.
- Callers: `tool-codex/src/sessions.ts:9`, `:14`, `:19`; `tool-joycode/src/sessions.ts:9`.

---

## tool-cursor

Cursor, the editor, and its `cursor-agent` CLI. The CLI keeps transcripts under a data root. The IDE keeps its composers in `state.vscdb`, a SQLite database. teamai reads both and writes transcripts for the CLI store. It writes IDE composers into `state.vscdb` only through `cursor-store.ts`.

### `src/definitions.ts`
- Home `.cursor` (`definitions.ts:7`). The user rules come from `.cursor/rules`, walking up from the workspace (comment `:5`, path `:11`). The project rules are `<project>/.cursor/rules` (`:12`).
- User block file `teamai-context.mdc` in the rules dir, header `always-apply` (`:16`). `noRecallAgent: true` (`:18`), because the CLI reads no `~/.cursor/agents` (`:17`).
- Agents: `~/.cursor/agents` (`:28`) and `<project>/.cursor/agents` (`:29`).
- MCP: user `~/.cursor/mcp.json` (`:33`), project `.cursor/mcp.json` gated by approval (`:35`). The parser accepts comments and trailing commas (`:31`).
- Hooks: `~/.cursor/hooks.json` parsed by comment stripping then `JSON.parse` (`:37`, `:38`).
- Token format `none` (`:46`). `launch: 'cursor'` (`:40`).
- Callers: `tool-cursor/src/facts.ts:4` (imports `tools`); `tool-definitions/src/facts.ts:18` (imports `facts as cursor`); `tool-definitions/src/registry.ts:19` (imports `family as cursor`).

### `src/detect.ts`
- Probe `['cursor', '--version']`. The read keeps the first line only (`detect.ts:6`).
- Callers: `tool-cursor/src/facts.ts:3`, `tool-cursor/src/index.ts:3`.

### `src/facts.ts`
- Store `tool-home` / `cursor` / `projects` under root `cursor-data` (`facts.ts:10`). The comment at `:9` names `CURSOR_DATA_DIR`.
- Resume `cursor-agent --resume <id>` (`:11`). `sqliteRegistrationOnWindows: true` (`:18`). `instanceSessions: true` (`:20`). `thinking: false, images: false` (`:12`).
- Callers: `tool-cursor/src/sessions.ts:4` (imports `facts`).

### `src/launch.ts`
- Executable `cursor-agent` (`launch.ts:7`). Call args `-p --output-format json --mode ask --trust` (`:9`), with the prompt on stdin. Ask mode answers without editing (comment `:8`). Reply read by `readClaudeResult` (`:9`).
- Confined environment `CURSOR_API_KEY`, `CURSOR_CONFIG_DIR`, `CURSOR_DATA_DIR`, access `full` (`:10`).
- Callers: `tool-cursor/src/index.ts:4` (imports `launch`).

### `src/sessions.ts`
- `cursor` adapter `new CursorAdapter('cursor', storeDir, processes)` (`sessions.ts:10`). `adapterAs` takes an explicit platform (`:11`).
- Callers: `tool-cursor/src/index.ts:5` (imports `platforms`).

### `src/index.ts`
- Family with `tokens: {}` (`index.ts:8`). The comment says teamai reads no Cursor tokens.

### `src/cursor-store.ts`
- State root (`getCursorStateRoot`, `:35`): macOS `~/Library/Application Support/Cursor` (`:39`). Linux `$XDG_CONFIG_HOME/Cursor` or `~/.config/Cursor` (`:49`). The CLI's `CURSOR_CONFIG_DIR` and `CURSOR_DATA_DIR` do not apply here (comment `:45`). Windows returns `null` (`:52`).
- DB path `<root>/User/globalStorage/state.vscdb` (`getCursorStateDbPath`, `:59`). Workspace lookup reads `<root>/User/workspaceStorage` (`resolveCursorWorkspaceId`, `:70`).
- `registerCursorComposer` (`:586`) returns `{ ok: false }` with a reason in these cases: invalid id (`:589`), unsupported platform (`:593`), state db missing (`:595`), sqlite3 CLI missing (`:599`), no workspace for the cwd (`:603`), no renderable message (`:607`), and a non-zero sqlite3 exit (`:669`).
- Write path: `PRAGMA busy_timeout=5000` (`:626`). It deletes the `composerHeaders` row (`:629`), deletes bubble keys (`:638`), and inserts `cursorDiskKV` rows with `INSERT OR REPLACE` (`:640`, `:646`). sqlite3 runs with a 30 000 ms timeout (`:661`).
- `cursorComposerExists` (`:684`) returns `{ ok: true, exists: false }` when sqlite3 is missing (`:691`), so a missing CLI is reported as absent, not as an error.
- `unregisterCursorComposer` (`:726`) deletes the `composerHeaders` row (`:742`), the `composerData` key (`:743`), and the bubble keys (`:744`).
- Callers: `tool-cursor/src/session-adapter.ts:44` (imports the store functions).

### `src/session-adapter.ts`
- Transcript `<data root>/projects/<encoded-cwd>/agent-transcripts/<uuid>/<uuid>.jsonl` (header comment `:4`). `resolveProjectDir` uses `encodeCwdGeneric` (`:184`). `findSessionFile` builds the path at `:190` to `:196`.
- `isReady()` (`:176`). `listConversations` walks projects (`:222`, `:230`, `:235`).
- `readSession` throws `Cursor session file not found: session_id=<id>` (`:333`).
- `existingSessionId` returns the id when a transcript exists (`:491` to `:494`). Otherwise it asks the store. A store that cannot be read throws `ToolUnavailableError` (`:497`).
- `writeSession` writes `<storeRoot>/<encodeCwdGeneric(cwd)>/agent-transcripts/<id>/<id>.jsonl` (`:515` to `:517`) and registers the composer in the store (`registerCursorComposer` at `:643`).
- `deleteSession` (`:760`) first resolves the scoped transcript, so a different workspace's copy is not dropped (comment `:762` to `:764`). With no transcript it checks the store, and throws when the check or the removal fails (`:771`, `:776`). With a transcript it unregisters best-effort (`:783`), then removes the session directory.
- Callers: `tool-cursor/src/sessions.ts:10` (constructs it).

---

## tool-definitions

Shared registry of the built-in tool families. Every command loads the facts; only the app reads families through the registry.

### `src/facts.ts`
- Imports the `facts` of 17 families (`facts.ts:2` to `:18`) and exports `BUILT_IN_FACTS` (`facts.ts:24`). Loaded by every command (doc comment `:20` to `:21`).
- Covers claude, codex, qoder, joycode, pi, codebuddy, kiro, trae, zcode, openclaw, hermes, dsh, muse, copilot, opencode, agy and cursor. It does not list `tool-testing` or `tool-launch`.
- Callers: `packages/tool-definitions/src/registry.ts:20` imports the type `BUILT_IN_FACTS` (Read verified). The loader itself is `packages/tool-definitions/src/facts.ts`, which imports each family's `facts` (`:2-5` shown, Read verified).

### `src/registry.ts`
- Imports the `family` of 17 families (`registry.ts:3` to `:19`).
- `BUILT_IN_TOOLS` (`registry.ts:26`) is the only app-level route to a family.
- `SIGN_INS` (`registry.ts:30`) takes the sign-in variables of the claude, codex and codebuddy launch adapters. An oxlint disable comment on `:29` marks the exception to the tool-facts rule.
- `stepLaunchOf(id)` (`registry.ts:36` to `:42`) walks every family's `launch` for the adapter id, and returns its `step` profile (`:38`). It returns `undefined` when no family has that id (`:41`).
- Callers: `src/launch-registry.ts:9` (imports `BUILT_IN_TOOLS`) and `:14` to `:20` (reads each adapter's launch profile). `stepLaunchOf` is called by `packages/runtime-sandbox/src/step.ts:40` (Read verified). `SIGN_INS` (`registry.ts:30`) is read by `packages/runtime-sandbox/src/sign-in.ts:3` (the import) and in its `claude`, `codex` and `codebuddy` entries at `:57`, `:71` and `:82` (Read verified in pass 3: `SIGN_INS.claude.variables`, `SIGN_INS.codex.variables`, `SIGN_INS.codebuddy.variables`).

---

## tool-dsh

DeepSeek Harness (`dsh`). teamai keeps no dsh sessions, launches no dsh, and reads no dsh tokens. Only the user-level rules and MCP are proven.

### `src/definitions.ts`
- Home `.dsh` with move variable `DSH_HOME` (`definitions.ts:7`). Skills at `~/.dsh/skills` (`:9`).
- User rules are inline with label `DeepSeek Harness AGENTS.md` (`:11`). The user block file is `~/.dsh/AGENTS.md` (`:15`). Project rules come from the session-start hook `dsh-session-start` (`:12`, `:16`).
- MCP is read from `~/.dsh/cordis.patch.yml` (`:22`). Project MCP is `none` (`:23`). The comment at `:19` to `:20` says DSH applies that patch on every boot.
- Hooks use adapter `dsh-hooks` at the user level (`:25`). `stopReply: true` (`:25`).
- `sessions: 'none'`, `launch: 'none'`, `tokens: 'none'` (`:26`, `:27`, `:33`).
- Callers: `tool-dsh/src/facts.ts:3` and `tool-dsh/src/index.ts:2` (import `tools`); `tool-definitions/src/registry.ts:14`.

### `src/detect.ts`
- Probe `['dsh', '--version']` (`detect.ts:6`). The read takes the first `v?(\d+(\.\d+)*)` match, or `''` (`:6`).
- Callers: `tool-dsh/src/facts.ts:2`, `tool-dsh/src/index.ts:3`.

### `src/facts.ts`
- `platforms: {}` (`facts.ts:6`). Tools and detector only, no sessions.
- Callers: `tool-definitions/src/facts.ts:13`.

### `src/index.ts`
- Family with `launch: {}`, `platforms: {}`, `tokens: {}` (`index.ts:6`).
- Callers: `tool-definitions/src/registry.ts:14`.

---

## tool-hermes

Hermes Agent (`hermes`). Every profile's sessions are in one SQLite file, `<hermes home>/state.db`. teamai reads it read-only and writes no Hermes session.

### `src/definitions.ts`
- Home `.hermes`, moved by the `hermes-home` rule (`definitions.ts:9`). The comment at `:5` to `:6` pins the source revision and says which launch paths skip the active profile.
- User skills `~/.hermes/skills` (`:12`). Project skills resolve to the same home folder (`:13`).
- User rules are inline `SOUL.md` (`:15`). The user block file is `~/.hermes/SOUL.md` (`:17`). The project block goes through the `hermes-plugin` channel with a 4 000 limit (`:19`).
- MCP is read from `~/.hermes/config.yaml`, key `mcp_servers` (`:26`, comment `:23` to `:24`). No project MCP (`:27`).
- Hooks use adapter `hermes-plugin` (`:29`). `sessions: ['hermes']` (`:30`). `launch: 'hermes'` (`:31`). `projectFromHome: true` (`:35`). `tokens: 'none'` (`:37`).
- Callers: `tool-hermes/src/facts.ts:4` (imports `tools`); `tool-definitions/src/facts.ts:12`; `tool-definitions/src/registry.ts:13`.

### `src/detect.ts`
- Probe `['hermes', '--version']` (`detect.ts:6`). The read takes the version in parentheses or leading digits (`:5`, `:6`).
- Callers: `tool-hermes/src/facts.ts:3`.

### `src/facts.ts`
- Store `tool-home` / `hermes` / `.` (`facts.ts:10`): one `state.db` for all profiles (`:9`). Resume `hermes -c <id>` (`:11`).
- `idFormat: 'hermes'` (`:18`), `readOnly: true` (`:19`), `instanceSessions: false` (`:20`). Native tools include `terminal` and `delegate_task` (`:14`).
- Callers: `tool-hermes/src/sessions.ts:4` (imports `facts`).

### `src/launch.ts`
- Headless call `hermes -z <prompt>`, prompt as argv (`launch.ts:7`). Reply read by `readPlainReply`.
- Callers: `tool-hermes/src/index.ts` imports `launch`.

### `src/index.ts`
- Family `{ tools, launch, platforms, tokens: {}, detect }` (`index.ts:8`). No token reader.
- Callers: `tool-definitions/src/registry.ts:13`.

### `src/sessions.ts`
- `hermes` adapter `new HermesAdapter(storeDir, processes)` (`sessions.ts:10`).
- Callers: `tool-hermes/src/index.ts`.

### `src/session-adapter.ts`
- `HermesAdapter` (`session-adapter.ts:131`). The store is `<home>/state.db` (`:140`).
- Listing takes only coding sources (`SOURCE_SQL` and `LOCAL_SOURCE_SQL`, `:17` to `:18`) from table `sessions` (`:179` to `:181`).
- A missing sqlite3 CLI throws `ToolUnavailableError` (`:145` to `:148`). A missing `state.db` returns `[]` (`:152`).
- The db is copied to a `mkdtemp` folder named `teamai-hermes-state-` (`:153`), then queried with a 30 000 ms timeout (`:159`). A non-zero exit throws `sqlite3 could not read <db>` (`:165`).
- Messages come from table `messages` with `active = 1 OR compacted = 1` (`:193`). An older schema without `display_kind` or `_compressed_summary` is retried with NULL and 0 (`:203` to `:206`). Any other error is rethrown.
- `readSession` throws `No Hermes coding session <id>` (`:239`) and `Hermes session <id> has invalid timestamps` (`:246`).
- `writeSession` throws `TeamAI cannot write Hermes sessions: Hermes resumes only from its own state.db.` (`:267`).
- Callers: `tool-hermes/src/sessions.ts:10` (constructs it).

---

## tool-joycode

JoyCode, a Codex build with its own home. Sessions are Codex rollouts. No launch profile, no version detector.

### `src/definitions.ts`
- Home `.joycode`, move variable `JOYCODE_HOME` (`definitions.ts:8`). The comment at `:6` says JoyCode Desktop passes it on as `CODEX_HOME`. The IDE extension ignores it and keeps everything under `~/.joycode` (`:7`).
- User rules are inline `rules.txt` (`:12`, `:16`). Project rules at `<project>/.joycode/rules` (`:13`).
- Agents at `~/.joycode/agents` and `<project>/.joycode/agents` (`:21`, `:22`). The comment at `:19` says an `agent.json` index is maintained beside them.
- MCP: `NONE` (`:24`). Hooks at `~/.joycode/hooks.json` (`:26`) in the Claude shape.
- `tokens: 'codex-rollout'` (`:34`). `launch: 'none'` (`:28`).
- Callers: `tool-joycode/src/facts.ts:3`, `tool-joycode/src/index.ts:3`.

### `src/facts.ts`
- Store `tool-home` / `joycode` / `sessions` (`facts.ts:8`). Resume `joycode --resume <id>` (`:9`). `instanceSessions: true` (`:15`). `detect: {}` (`:20`).
- Callers: `tool-joycode/src/sessions.ts:3`.

### `src/index.ts`
- Family with the `codex-rollout` token reader (`index.ts:2`, `:7`). `launch: {}`, `detect: {}`.
- Callers: `tool-definitions/src/registry.ts:6`.

### `src/sessions.ts`
- `joycode` adapter is `new CodexAdapter('joycode', storeDir, host)` (`sessions.ts:9`). The adapter class is in `tool-core/src/formats/codex.ts`.
- Callers: `tool-joycode/src/index.ts:4`.

---

## tool-kiro

Kiro CLI (`kiro-cli`). Rules are steering files. teamai keeps no Kiro sessions and reads no Kiro version.

### `src/definitions.ts`
- Home `.kiro` (`definitions.ts:6`). Skill load is `unknown` (`:7`).
- Rules at `~/.kiro/steering` (`:10`) and `<project>/.kiro/steering` (`:11`). The owned block is `teamai-context.md` with header `inclusion-always` (`:14`).
- Agents at `.kiro/agents` (`:18`, `:19`). MCP at `.kiro/settings/mcp.json` (`:22`, `:23`).
- Hooks: adapter `kiro-hooks` at the user level. The comment at `:25` says every hook file in `~/.kiro/hooks` loads (`:26`).
- `sessions: 'none'` (`:28`). `launch: 'kiro'` (`:29`). `tokens: 'none'` (`:35`).
- Callers: `tool-kiro/src/facts.ts:2`, `tool-kiro/src/index.ts:2`.

### `src/facts.ts`
- Tools only. `platforms: {}`, `detect: {}` (`facts.ts:5`).
- Callers: `tool-definitions/src/facts.ts:8`.

### `src/index.ts`
- Family with `launch`, `platforms: {}`, `tokens: {}`, `detect: {}` (`index.ts:6`).
- Callers: `tool-definitions/src/registry.ts:9`.

### `src/launch.ts`
- Executable `kiro-cli` (`launch.ts:7`). Call args `chat --no-interactive <prompt>`, prompt as argv (`:8`). Reply read by `readPlainReply`.
- Callers: `tool-kiro/src/index.ts:3` (imports `launch`).

---

## tool-launch

Shared launch machinery for a tool run on a headless call or a workflow step. Each tool's launch profile (its arguments, stdin and reply reader) lives in that tool's package. This package runs the process and enforces the limits.

### `src/call-launch.ts`
- `runHeadless` (`call-launch.ts:34`) starts one process through `start`, collects stdout and stderr, and stops it on `timeoutMs` (timer at `:62`) or after `idleTimeoutMs` with no output (timer at `:44` to `:47`). An abort signal also stops it. A limit over the timer maximum (`MAX_TIMER_MS`, `:32`) is treated as no limit (`:44`, `:62`).
- `callLaunch` (`call-launch.ts:110`) creates a scratch folder with prefix `teamai-call-` under the OS temp dir (`:123`), builds arguments from the tool's `call` profile, and sends stdin only when the profile says `prompt: 'stdin'` (`:134`). The idle limit applies only to a profile that streams (`:131`).
- A timeout returns `{ kind: 'stopped', limit: 'timeout' }` with the message `AI call timed out after <n>s` (`:137`). An idle stop returns `{ kind: 'stopped', limit: 'idle' }` (`:140`).
- A failed reply returns `usage_limited` when the stdout matches a usage limit (`:151`), otherwise `call_failed` with `AI call failed (tool: <name>)` (`:153`). A usable reply returns `kind: 'answered'` (`:156`).
- The scratch folder is removed in `finally` with `maxRetries: 3` (`:164`).
- Callers: `callLaunch` is called by `packages/runtime-tools/src/answer.ts:20`, which passes `spawnHeadless` as its `start` (Read verified in pass 3). No caller in `src/` was found by grep. `runHeadless` is called by `packages/runtime-tools/src/headless.ts:39` inside `runTool` (Read verified in pass 3).

### `src/confined-launch.ts`
- `confinedVariables(profile)` returns the common environment names plus the profile's own `env` (`confined-launch.ts:14` to `:15`). The common list holds the proxy and base variables (comment `:4`).
- `confinedArgs(input)` builds the run arguments for a confined run of a family (`:39`). `confinedStdin(family, prompt)` sends only the request when the prompt goes in a file, else the request and the prompt (`:70`).
- Callers: `packages/runtime-tools/src/confined.ts:313`, `:347`, `:349`, `:354`, `:365`, `:371`, `:388` (`confinedStdin` and `confinedArgs`).

### `src/run-step-launch.ts`
- `StepFamily` lists the families a step can run: `claude`, `codebuddy`, `codex`, `opencode`, `agy` (`run-step-launch.ts:12`). `StepLaunchInput` (`:41`) carries the prompt, the result path, the working directory, the environment and `maxTurns` (`:61`).
- Limits (`StepLimits`, `:69` to `:79`): `budget` in tokens (`:71`), `timeoutMs` (`:73`), `idleTimeoutMs` (`:79`). Stop causes are `timeout`, `budget`, `max_turns` (`:27`), and internally `idle` and `aborted`.
- `runStepLaunch` (`:295`) rejects an unattended step on a tool with no known unattended mode with `tool_unavailable` (`:311`). An unsupported model returns `model_unavailable` (`:329`).
- The arguments come from `stepArgv` (`:349`), which asks for partial messages only when a budget is set (`streamsUsage: budget !== undefined`). Stdout is metered by `tokenMeter` (`:351`, `:378` to `:393`). Going over the budget stops the tool (`:393`).
- The environment sets `TEAMAI_WORKFLOW_RESULT` to the result path (`:362`). The `agy` gateway variables are added (`:359`). A launch environment is merged last (`:361`).
- The idle timer is armed only for the `claude` family (`:366`). The total timeout counts from the tool's start (`:396` to `:400`).
- Every stop goes through `stopAt` (`:423`). A stop after an idle timeout reports `tool_failed` with the idle message (`:459`). A missing executable reports `tool_unavailable` (`:473`). A start failure reports `tool_failed` with `<name> could not be started` (`:475`, `:483`).
- A result path that is not a regular file is reported as left in a bad state (`:500`). A leftover result file that is a plain file is removed (`:231`).
- `ToolLauncher` (`:116`) is the port a launcher implements; `toolLauncher(start)` marks an implementation as conformant (`:123`).
- Callers: `packages/runtime-tools/src/step.ts:125` (calls `runStepLaunch`).

### `src/testing/launcher-conformance.ts`
- `toolLauncherConformance(name, adapter)` (`:47`) defines a `describe` block that every `ToolLauncher` must pass (`:48`).
- Callers: no importer found by grep of `toolLauncherConformance` in `src`, `packages` and `oxlint-plugin-teamai`, other than the test files that name it (`src/__tests__/workflow-runtime-launcher.test.ts`, `packages/runtime-sandbox/src/step.test.ts`, `packages/runtime-tools/src/step.test.ts`); the `oxlint-plugin-teamai/rules/launcher-conformance.js` rule names it. Not read.

---

## tool-muse

Muse Code (`muse`). Config in `$XDG_CONFIG_HOME/muse`, or `~/.config/muse` when unset. Sessions are JSONL event logs under `$XDG_DATA_HOME/muse/sessions`. teamai reads sessions and writes none.

### `src/definitions.ts`
- Home `.config/muse`, moved by the XDG rule (`definitions.ts:5`, `:7`). The comment at `:5` says that with `XDG_CONFIG_HOME` set, `~/.config/muse` is never read.
- User skills at `~/.config/muse/skills`, `~/.agents/skills` and `~/.claude/skills` (`:12` to `:14`). Project skills at `<project>/.agents/skills` (`:16`), gated by `muse-workspace-trust` (`:17`).
- User rules are inline `AGENTS.md` (`:20`). The project block comes from the session-start hook `muse-session-start` (`:21`, `:25`). The user block file is `.config/muse/AGENTS.md` (`:24`).
- Agents at `~/.config/muse/agents` (`:28`). MCP at `~/.config/muse/settings.json` (`:32`). Project MCP at `.mcp.json` written by Claude, gated (`:33`).
- Hooks use the Codex shape in `~/.config/muse/settings.json` (`:35` comment, `:36`). The comment says Muse drops any hook group with a key other than `matcher` and `hooks`.
- `sessions: ['muse']` (`:38`). `launch: 'muse'` (`:39`). Token format `muse-session` (`:45`).
- Callers: `tool-muse/src/facts.ts:4` (imports `tools`); `tool-definitions/src/facts.ts:14`; `tool-definitions/src/registry.ts:15`.

### `src/facts.ts`
- Store `xdg-data` / `muse/sessions` (`facts.ts:10`). The comment at `:9` gives the layout `<XDG_DATA_HOME or ~/.local/share>/muse/sessions/YYYY/MM/DD/<id>/session.jsonl`.
- Resume `muse resume <id>` (`:11`). `readOnly: true` (`:20`). `instanceSessions: false` (`:21`). `idFormat: 'uuid'` (`:19`).
- Callers: `tool-muse/src/sessions.ts:4` (imports `facts`).

### `src/detect.ts`
- Probe `['muse', '--version']`. The read takes the first `\d+.\d+.\d+` match (`detect.ts:6`).
- Callers: `tool-muse/src/facts.ts:3`.

### `src/launch.ts`
- Headless call `exec --json --no-session-log --prompt-file <file>` (`launch.ts:42`). The prompt goes in a file because Muse reads no stdin (comment `:40`).
- Reply (`readMuseExec`, `:9` to `:36`): the last `run.terminal.*` record gives the answer (`:16` to `:20`). A terminal state other than `completed`, or empty text, returns `failed` with the reason (`:25`). Tokens are summed from `run.usage` records (`:27` to `:35`).
- Callers: `tool-muse/src/index.ts:5` (imports `launch`).

### `src/sessions.ts`
- `muse` adapter `new MuseAdapter(storeDir)` (`sessions.ts:10`).
- Callers: `tool-muse/src/index.ts:7` (imports `platforms`).

### `src/index.ts`
- Token map `muse-session` to `readMuseSession` (`index.ts:9`). Family `{ tools, launch, platforms, tokens, detect }` (`index.ts:12`).
- Callers: `tool-definitions/src/registry.ts:15`.

### `src/muse-session.ts`
- Data home `$XDG_DATA_HOME` or `~/.local/share` (`muse-session.ts:20`). Finds `<dataHome>/muse/sessions/<year>/<month>/<day>/<id>/session.jsonl`, scanning the numeric folders newest first (`:22` to `:28`).
- A missing or unreadable file returns empty tokens (`:80`).
- Each `model_completed` or `automated_review_completed` event becomes one request (`:84`, `:97`). A request with zero tokens is dropped (`:95`).
- The cached part is inside `input_tokens` (comment `:40`). Cache read is taken from the first non-zero field (`:91`). Cache creation is capped by what is left of the input (`:92`).
- When no request exists, a `session` rollup record supplies the total (`:105` to `:111`). Subagent logs are not read (comment `:75`).
- Callers: `tool-muse/src/index.ts:9`.

### `src/session-adapter.ts`
- `MuseAdapter` (`session-adapter.ts:165`). The file name must be `session.jsonl` (`:67`). The session id must be a UUID (`:70`).
- The model comes from the first `model_completed` event (`:155` to `:156`) or from `record.model_id` (`:106`). A bare id or `{ model_id }` is accepted (`:13` to `:14`).
- Callers: `tool-muse/src/sessions.ts:10`.

---

## tool-openclaw

OpenClaw. Its user state lives under `~/.openclaw` (moved by `OPENCLAW_STATE_DIR`). teamai keeps no OpenClaw sessions and reads no OpenClaw tokens.

### `src/definitions.ts`
- Home `.openclaw` (`definitions.ts:10`), moved by the `openclaw-state` rule (`:12`). The comment at `:11` names `OPENCLAW_STATE_DIR` and `OPENCLAW_PROFILE`.
- Rules are inline `OpenClaw workspace AGENTS.md` (`:17`). The user block file is `AGENTS.md` in the OpenClaw workspace (`:19`). The project has no block (`:21`). The retired file `.openclaw/workspace/AGENTS.md` is listed (`:22`).
- MCP servers are the `mcp.servers` key of `~/.openclaw/openclaw.json`, parsed as JSON5 (`:28`). No project MCP (`:29`).
- Hooks use adapter `openclaw-hook`, gated by `openclaw-hooks-enabled` and `openclaw-plugins-enabled` (`:31`).
- `sessions: 'none'` (`:33`). The comment at `:32` records that OpenClaw keeps rows in `~/.openclaw/agents/<id>/agent/openclaw-agent.sqlite`, which teamai does not read. `launch: 'openclaw'` (`:34`). `tokens: 'none'` (`:40`).
- Callers: `tool-openclaw/src/facts.ts:3` (imports `tools`); `tool-definitions/src/facts.ts:11`; `tool-definitions/src/registry.ts:12`.

### `src/detect.ts`
- Probe `['openclaw', '--version']`. The read takes the leading `[\d.]+` (`detect.ts:5`).

### `src/facts.ts`
- `platforms: {}` (`facts.ts:6`). Tools and detector only.

### `src/index.ts`
- Family with `platforms: {}`, `tokens: {}` (`index.ts:7`). Comment at `:6`: teamai keeps no OpenClaw sessions.

### `src/launch.ts`
- Call `agent exec --json --message-file -` with the prompt on stdin (`launch.ts:33`). The comment at `:30` to `:31` says the single embedded turn uses ephemeral state, so no call leaves a session behind.
- Reply (`readOpenClawExec`, `:13` to `:25`): the JSON envelope is parsed from the whole output, or from its last line (`:16`). An envelope that is not `ok`, or has no `final`, returns `failed` with the envelope's error message (`:23`). A usable answer returns the trimmed `final` text with input and output tokens (`:25`).
- Callers: `tool-openclaw/src/index.ts:4` (imports `launch`).

---

## tool-opencode

OpenCode. Its CLI owns the session store. teamai reads sessions by running `opencode session` commands against the data directory, and reads tokens from `opencode.db` directly with the sqlite3 CLI.

### `src/definitions.ts`
- Home `.config/opencode` (`definitions.ts:8`). Moves by `OPENCODE_CONFIG_DIR` (`:9`), then by the XDG config home (`:9`). The comment at `:5` gives the `Global.Path` rule.
- User skills `~/.config/opencode/skills` and `~/.claude/skills` (`:13`). Project skills `.opencode/skills` and `.claude/skills` (`:15` to `:16`).
- Rules have no directory scan. They load through the `instructions` key of the config file (comment `:19`, activation `:22`, `:26`). The user rules dir is `~/.config/opencode/rules` (`:23`). The project rules dir is `.opencode/rules` (`:27`).
- The owned block is `teamai-context.md` in `~/.config/opencode` (`:32` to `:33`) and in `<project>/.opencode` (`:36` to `:38`), each activated through `instructions` (`:32`, `:37`).
- Agents at `~/.config/opencode/agents` (`:42`).
- Callers: `tool-opencode/src/facts.ts:3` (imports `tools`); `tool-opencode/src/index.ts:3` (imports `tools`); `tool-definitions/src/registry.ts:17` (family); `tool-definitions/src/facts.ts:16`.

### `src/facts.ts`
- Store `xdg-data` / `opencode` (`facts.ts:8`). Resume `opencode --session <id>` (`:9`). `idFormat: 'opencode'` (`:16`). `instanceSessions: false` (`:17`).
- `detect: {}` (`:22`). The comment at `:5` says sessions are read through the OpenCode CLI.
- Callers: `tool-opencode/src/sessions.ts:9` (spreads the platform facts).

### `src/launch.ts`
- Call args `run [--standalone] --format json` with the prompt on stdin (`launch.ts:59`). `--standalone` is added when the OpenCode major version is 2 or later (`:41`).
- Resume `--session <id>` (`:61`). Streams the events as they come (`:64`).
- Reply (`readOpenCodeRun`, `:14` to `:32`): `text` events give the answer (`:22`). An `error` event, or no text, returns `failed` (`:21`, `:24`). The session id is read from `sessionID` in the stream (`:26` to `:30`). Tokens come from `readToolMetadata` (`:32`).
- Step args (`stepArgs`, `:44` to `:50`): interactive uses `--prompt`, headless uses `run ... --format json`. Unattended is `--auto` (`:35`), which approves every request a rule does not deny (comment `:67` area).
- The comment at `:37` to `:40` says OpenCode 2's `run` starts a background `opencode serve --service` unless `--standalone` is set.
- Confined environment includes the provider API key names (`:70` area, `env` list in `confined`).
- Callers: `tool-opencode/src/index.ts:4` (imports `launch`).

### `src/sessions.ts`
- `opencode` adapter `new OpencodeAdapter(storeDir, host)` (`sessions.ts:10`).

### `src/index.ts`
- Token map `opencode-db` to `readOpencodeDb` (`index.ts:8`). Family with `detect: {}` (`index.ts:11`). Comment at `:10`: teamai reads no OpenCode version.

### `src/session-adapter.ts`
- Store is `storageRoot`, the data directory `$XDG_DATA_HOME/opencode` by default (comment `:449`).
- `storeEnv()` sets `XDG_DATA_HOME` to the parent directory when the store is named `opencode` (`:468`), so the CLI reads the same store.
- The CLI is chosen by probing version: the first executable that reports major version 2 or later is used (`:479` to `:481`). Otherwise `ToolUnavailableError` is thrown, naming the version found (`:485` to `:487`).
- Every CLI call runs `session <args> --standalone` (`:494`).
- Listing takes one workspace at a time (`:505`). A missing project directory returns `[]` (`:508`). A non-zero list exit throws `opencode session list failed` (`:511`).
- Reading runs `session export <id>` (`:532`). A non-zero exit throws (`:534`).
- `existingSessionId` requires an id starting `ses_` (`:578`). A not-found stderr returns `undefined` (`:582`). Other failures throw `ToolUnavailableError` (`:584`).
- Writing imports a JSON file from a temp folder `teamai-opencode-` under the OS temp dir (`:621`). It throws when the directory does not exist (`:618`), when the import fails (`:629`), or when the imported id does not match (`:636`).
- `deleteSession` runs `session delete <id>` (`:644`) and throws on failure (`:649`).
- Callers: `tool-opencode/src/sessions.ts:10` (constructs it).

### `src/opencode-db.ts`
- `readOpencodeDb` (`:38`) requires `storeDir` (`:42`). It reads `<storeDir>/opencode.db` (`:43`). A missing db or an unsafe session id returns empty tokens (`:46`).
- Queries tables `message` and `session_message` read-only through the sqlite3 CLI (`:55`, `:64`), with a 30 000 ms timeout (`:64`).
- Callers: `tool-opencode/src/index.ts:8` (token map).

### `src/testing/index.ts`
- Fake `opencode` for `fakeAgent`, version `opencode v2.0.29` (`testing/index.ts:11`), replaying recorded `opencode run --format json` events (comment `:6`). The process exits 1 when the fake is set to fail, else 0 (`:25`).
- Re-exports the session fake (`testing/index.ts:29`).
- Callers: test only.

### `src/testing/fake-opencode.ts`
- Fake `opencode` (V2) for session commands. It keeps state under `$XDG_DATA_HOME/fake-opencode` (`:27`). `--version` is handled at `:39`. Only `session` commands are supported (`:61`).
- Callers: `tool-opencode/src/testing/index.ts:9` (fake agent). Test-only use.

---

## tool-pi

Pi Coding Agent (`pi`) and `omp`, its fork. Each keeps sessions in its own home. teamai reads them and writes none.

### `src/definitions.ts`
- Pi home `.pi`, with agent root `.pi/agent` moved by `PI_CODING_AGENT_DIR` (`definitions.ts:6`).
- User skills `~/.pi/agent/skills` (`:9`). Project skills `<project>/.pi/skills`, gated by `pi-project-trust` (`:10` to `:11`).
- Hooks use adapter `pi-extension` (`:27`). `stopReply: true` (`:27`).
- `sessions: ['pi']` (`:29`). Comment at `:28`: sessions are read from `--session-dir`, then `PI_CODING_AGENT_SESSION_DIR`, then the `sessionDir` setting, then `PI_CODING_AGENT_DIR/sessions`. `tokens: 'pi-session'` (`:36`). `projectFromHome: true` (`:34`).
- Callers: `tool-pi/src/facts.ts:4` (imports `tools`); `tool-definitions/src/facts.ts:6`; `tool-definitions/src/registry.ts:7`.

### `src/detect.ts`
- Probe `['pi', '--version']`. The read takes the first `\d+.\d+.\d+` match (`detect.ts:6`). No omp version is read (comment `:3`).

### `src/facts.ts`
- `pi` store `tool-home` / `pi` / `sessions` (`facts.ts:10`). The comment at `:9` gives the lookup order. Resume `pi --resume <id>` (`:11`). `readOnly: true` (`:17`).
- `omp` store `tool-home` / `omp` / `sessions` (`:22`). The comment at `:21` gives `<agent root>/sessions/<cwd>/<timestamp>_<id>.jsonl`. Resume `omp --resume <id>` (`:23`).
- Callers: `tool-pi/src/sessions.ts:4` (imports `facts`).

### `src/launch.ts`
- Calls use `-p --mode json --no-session` with the prompt on stdin (`launch.ts:38` for `pi`, `:48` for `omp`).
- Reply (`readPiJson`, `:16` to `:32`): the last assistant `message_end` event gives the reply (`:20`). A stop reason of `error` or `aborted` returns `failed` with the error message (`:26`), because pi exits 0 on a provider error (comment `:25`). Empty text returns `{ ok: false }` (`:29`). Usage maps `input`, `output` and `cacheRead` (`:32`).
- Confined run for `pi` (`:39` to `:44`): environment `PI_CODING_AGENT_DIR` plus provider API key names (`:41`). Access `full`.
- Callers: `tool-pi/src/index.ts:5` (imports `launch`).

### `src/sessions.ts`
- `pi` adapter `new PiAdapter('pi', storeDir, !process.env.PI_CODING_AGENT_SESSION_DIR)` (`sessions.ts:10`). The third argument is set when the session-dir variable is not set.
- `omp` adapter `new PiAdapter('omp', storeDir)` (`:14`). The adapter class is in `session-adapter.ts` (`:272` per the module index).

### `src/index.ts`
- Token map `pi-session` to `readPiSession` (`index.ts:9`). Family `{ tools, launch, platforms, tokens, detect }` (`index.ts:12`).
- Callers: `tool-definitions/src/registry.ts:7`.

### `src/session-adapter.ts`
- `PiAdapter` (`session-adapter.ts:272`), constructed with the platform id, the store and an optional flag (`sessions.ts:10`, `:14`).
- `isReady` takes a project path that defaults to the working directory (`:283`). `listConversations` (`:343`) and `readSession` (`:365`) read the JSONL graph. `readSession` throws `No <platform> session <id>` when nothing matches (`:376`).
- `writeSession` throws `TeamAI cannot write <platform> sessions: ... resumes only its own JSONL session graph` (`:406` to `:407`). `deleteSession` returns `false` (`:410`).
- Callers: `tool-pi/src/sessions.ts:2` (imports `PiAdapter`).

### `src/pi-session.ts`
- `readPiSession` (`:39`) reads Pi's JSONL session. Cache reads and writes are counted apart from `input` (comment `:9`, fields `:13` to `:14`).
- Each record keeps its usage; a compaction or branch summary has usage and no model (`:29`).
- Usage maps `cacheRead` and `cacheWrite` to `cacheRead` and `cacheCreation` (`:55`).
- Callers: `tool-pi/src/index.ts:9`.

---

## tool-qoder

Qoder CLI (`qodercli`) and Qoder CN. Both write Claude Code-shaped transcripts into their own home.

### `src/definitions.ts`
- Qoder home `.qoder`, moved by `qoder-home` (`definitions.ts:6`). Installed by `home-edition` (`:9`).
- User rules `~/.qoder/rules` (`:11`) and project rules `<project>/.qoder/rules` (`:12`). The owned block is `teamai-context.md` with header `trigger-always-on` (`:15`).
- Agents at `~/.qoder/agents` (`:19`) and `<project>/.qoder/agents` (`:20`).
- MCP and hooks are read from `~/.qoder/settings.json`, parsed as comments with no trailing commas (`:22` to `:24`). The comment at `:27` gives the load order for hooks.
- Sessions are `<id>.jsonl` under `<QODER_CONFIG_DIR or QODER_CLI_HOME/.qoder or ~/.qoder>/projects/<cwd>` (comment `:29`). `sessions: ['qoder']` (`:30`). `tokens: 'claude-jsonl'` (`:37`).
- Qoder CN (`'qoder-cn'`, `definitions.ts:50`): home `.qoder-cn` moved by `qoder-cn-home` (`:51`). Its settings and rules are under `~/.qoder-cn` (`:56`, `:68`). `launch: 'none'` (`:74`).
- Callers: `tool-qoder/src/facts.ts:3` (imports `tools`); `tool-definitions/src/registry.ts:5` (family); `tool-definitions/src/facts.ts:4`.

### `src/facts.ts`
- Store `tool-home` / `qoder` / `projects` (`facts.ts:9`). The comment at `:8` gives the path rule. Resume `qodercli --resume <id>` (`:10`). `legacyIdWithoutWorkspace: true` (`:16`).
- Store `tool-home` / `qoder-cn` / `projects` (`:23`). Resume `qoderclicn --resume <id>` (`:24`).
- `detect: {}` (`:38`).

### `src/launch.ts`
- Executable `qodercli` (`launch.ts:6`). Call `-p <prompt>` with the prompt as argv (`:7`). Reply read by `readPlainReply`. Qoder CN has no launch profile (comment `:3`).
- Callers: `tool-qoder/src/index.ts:4` (imports `launch`).

### `src/sessions.ts`
- `qoder` adapter is `new ClaudeCodeAdapter('qoder', storeDir)` (`sessions.ts:9`). `qoder-cn` is `new ClaudeCodeAdapter('qoder-cn', storeDir)` (`:14`). The adapter class is in `tool-core/src/formats/claude-code.ts`.

### `src/index.ts`
- Family with `tokens: { 'claude-jsonl': readClaudeJsonl }` and `detect: {}` (`index.ts:8`). Comment at `:7`: teamai reads no Qoder version.

---

## tool-testing

Test-support package for the tool families. Nothing here ships to members. Its files are fixtures and fakes that the family tests import.

### `src/fake-cli.ts`
- `fakeCli(command, { stdout, exitCode })` writes an executable named `command` into a fresh `teamai-fake-cli-` folder under the OS temp dir (`fake-cli.ts:11`). It prints `stdout` and exits with `exitCode` (`:10`). POSIX shells only (comment `:8`).
- Callers (Read verified): `packages/tool-testing/src/conformance.ts:14` (`fakeCli`). Grep found no other non-test importer.

### `src/fake-agent.ts`
- `FAKE_AGENT_MARKERS` (`:9`) are prompt markers that make the fake hang (`:11`), go slow, fail, start a subagent or commit.
- `fakeAgent(recording, options)` (`:78`) writes a call log `<bin>/<executable>.calls.jsonl` (`:80`) and a pid list `<bin>/<executable>.pids` (`:81`). It then writes the executable: a Node script built from `ENGINE` with the recording's script and `options.before` in place (`:95-98`). On start the script appends its pid to the pid list (`ENGINE`, `:140`). `--version` prints the recorded version (`:146`). Each call appends `{args, prompt, cwd}` to the call log when stdin ends (`:152`). `FakeAgent.calls()` reads that log (`:107`).
- `FakeAgent.stopLeft()` (`:102-106`) reads the pid list, keeps the entries that carry `spawnedAt` (`recordedFake`, `:115`), and SIGKILLs those `killSame` (`:129-135`) confirms are still the same process (`:105`). A pid now belonging to another process is not killed (comment `:125-128`). Tests call it in `afterEach`.
- `runFakeAgent(executable, args, prompt, opts)` (`:174-190`) spawns the fake detached, writes the prompt on stdin, and records its pid in `started` (declared `:167`, pushed `:180`). `stopAfterOutputMs` sends SIGTERM to the group that long after the first output (`:182`). `leftFakeAgents()` (`:194-196`) SIGKILLs the recorded processes that are still the same, by group, and is the cleanup for `runFakeAgent` (`afterEach`).
- Non-test importer: `src/__tests__/helpers/step-runtime-e2e.ts:8` (`fakeAgent`, used at `:68`). Test importers: `src/__tests__/workflow-local-answer.test.ts:7`, `src/__tests__/tool-launch-call-reply.test.ts:8`, `src/__tests__/workflow-local-driver.test.ts:8`, `src/__tests__/step-runtime-scenarios.test.ts:26`, `src/__tests__/e2e/codebase-enrich-workflow.test.ts:8`, `src/__tests__/workflow-fleet.test.ts:33`, `packages/tool-claude/src/launch.test.ts:5`, `packages/tool-codex/src/testing/fake-agent.test.ts:8`, `packages/tool-opencode/src/launch.test.ts:5` and `packages/tool-testing/src/fake-agent.test.ts:6`. Grep (Read verified on the lines cited).
- Comments only, no import: `tool-claude/src/testing/index.ts:7`, `tool-codex/src/testing/index.ts:6`, `tool-opencode/src/testing/index.ts:6`. `oxlint-plugin-teamai/utils.js:31` lists `@teamai/tool-testing/fake-agent` in `PROCESS_STARTERS`, the set of modules that start processes.

### `src/replay-transcript.ts`
- `replayTranscript(transcript, target)` (`:40`) writes a recorded session into the tool's store, filling in the cwd and the session id (`ReplayTarget` `:6`, `RecordedTranscript` `:17`).
- Callers (Read verified): `packages/tool-testing/src/conformance.ts:15` imports `replayTranscript` and `RecordedTranscript`, and `:20` re-exports the types. Its one call is in `replayed(platform, transcript, cwd)` (`conformance.ts:138-151`, call at `:141`), which the platform cases reach through `describePlatform` (calls at `:174` and `:191`). `replayed` stubs the recording's env variables (`:143`) and throws when a platform that locates its own store has a recording with no `env` (`:147`).

### `src/conformance.ts`
- `describeFamily(name, family, recordings)` (`:214`) defines the conformance suite for one family over its recorded calls, transcripts, token formats and versions.
- `fixtureText(url)` (`:54`) reads a fixture. A missing recording throws `No recorded <kind> for "<id>"` (`:66`).
- Each case works in its own folder under `teamai-conformance-<label>-` (`:72`), removed afterwards (`:169`, `:265`, `:292`).
- `PATH` is stubbed to put the fake executables first (`:259`).
- Wiring (Read verified): every entry of `family.launch` runs `describeLaunch` (`:75`, from the loop at `:228`), and every entry of `family.platforms` runs `describePlatform` (`:153`, from the loop at `:230-235`, which skips an unrecorded transcript). The version case for each recorded `--version` calls `fakeCli` (`:257`).
- A platform that locates its own store needs a recording whose `env` points at it, or it throws (`:147`). An unknown prompt transport throws (`:96`).
- Callers: test files only. Grep finds 18 files that import `@teamai/tool-testing/conformance`, among them the family `conformance.test.ts` files (for example `packages/tool-agy/src/conformance.test.ts:2`, Read verified) and `tool-claude/src/sessions.test.ts`.

---

## tool-trae

Trae and Trae CN. Both keep their own home. teamai launches neither, reads neither's sessions, and writes no app-support MCP config.

### `src/definitions.ts`
- Trae home `.trae` (`definitions.ts:7`), with `installedBy: 'home-edition'` (`:10`).
- User block `teamai-context.md` reads `.trae/user_rules` (`:16`). Project rules `.trae/rules` (`:13`, `:17`).
- Agents: user `unknown` (`:22`), project `.trae/agents` for `cwdOnly` (`:23`). The comment at `:19` says `.trae/agents` loads only while the Beta subagents switch is on.
- MCP: user `none` (`:26`). Project `.trae/mcp.json` (`:27`).
- Hooks `unknown` (`:29`). `sessions: 'none'` (`:31`), with chat history in the IDE's ModularData database (`:30`).
- Trae CN (`'trae-cn'`, `definitions.ts:51`): home `.trae-cn` (`:52`), user rules `.trae-cn/user_rules` (`:61`), agents `.trae-cn/agents` (`:66`).
- Callers: `tool-trae/src/facts.ts:2`, `tool-trae/src/index.ts:2`; `tool-definitions/src/facts.ts:9` and `tool-definitions/src/registry.ts:10`.

### `src/facts.ts`
- Tools only: `platforms: {}`, `detect: {}` (`facts.ts:5`).

### `src/index.ts`
- Family with no launch, sessions, tokens or detector (`index.ts:5`).

---

## tool-zcode

ZCode. Its CLI runs only user-level hooks, per the source pin in the comment at `definitions.ts:5`.

### `src/definitions.ts`
- Home `.zcode` (`definitions.ts:7`). Projects are read from home (`projectFromHome: true`, `:34`).
- User rules are inline `AGENTS.md` (`:11`). User block `~/.zcode/AGENTS.md` (`:15`).
- Project hook output has a limit of 32 768 bytes (`:16` to `:17`). The comment says ZCode drops a longer hook output whole.
- Agents at `~/.zcode/agents` (`:20`) and `<project>/.zcode/agents` (`:21`).
- MCP is under the `mcp.servers` key: user `~/.zcode/cli/config.json` (`:24`), project `.zcode/config.json` (`:25`). Retired user `.agents/mcp.json` (`:26`).
- Hooks: `~/.zcode/cli/config.json` (`:28`). `stopReply: true` (`:28`).
- `sessions: 'none'` (`:29`), `launch: 'none'` (`:30`), `tokens: 'unknown'` (`:36`).
- Callers: `tool-zcode/src/facts.ts:2`, `tool-zcode/src/index.ts:2`; `tool-definitions/src/facts.ts:10`, `tool-definitions/src/registry.ts:11`.

### `src/facts.ts`
- Tools only: `platforms: {}`, `detect: {}` (`facts.ts:5`).

### `src/index.ts`
- Family with no launch, sessions, tokens or detector (`index.ts:5`).

---

## Unverified items and gaps

- Callers are now grep-located with a line for each importer (coverage pass 2 closed the `fakeAgent`, `stepLaunchOf`, `SIGN_INS`, `callLaunch`, `toolLauncherConformance` and `writeIdeSession` items). Pass 3 opened the remaining grep-located caller lines named above (`answer.ts:20`, `headless.ts:39`, `sign-in.ts:57`, `:71`, `:82`). The `SIGN_INS` line in `registry.ts:30` was Read in pass 3 too. Any other caller that is still marked "grep-located" was not opened.
- Helpers in `tool-core` that were traced by their export line only (for example `instance.ts`, `registry.ts`, `reply.ts`, `step-usage.ts`) have their importers listed with Read-checked lines in their own sections; the bodies of those helpers were not read.
- Test files, `*.type-test.ts` and `__tests__/` folders are out of scope and were not read, except where a test file is named as a caller.

