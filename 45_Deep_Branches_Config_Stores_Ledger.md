# Deep Branches: Config Children, Session Evidence, Session Stores, Folder Reads, Piped-Git Rule, Suite Cache, Ledger Numbering
<!-- search-anchor: Deep Branches: Config Children, Session Evidence, Session Stores, Folder Reads, Piped-Git Rule, Suite Cache, Ledger Numbering, src/workspace-children.ts, src/workflow/folder.ts, src/benchmark/suite-cache.ts, src/session-flow/sync.ts, src/session-flow/session-evidence.ts, packages/tool-opencode/src/opencode-db.ts, src/resources/folder-files.ts, scripts/verify/ledger.ts, oxlint-plugin-teamai/rules/piped-git.js, src/config.ts, storeDir, readRegularFile, leftOut, EVIDENCE_DIR, tool-core, repoIdentity, updatedAt, sessionStoreDir, gitModes, openRegularFile, dataHome -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md). Companion detail pages: [35_Module_Detail_Workflow_Core.md](./35_Module_Detail_Workflow_Core.md), [39_Module_Detail_Session_Flow_Pkg.md](./39_Module_Detail_Session_Flow_Pkg.md), [26_Module_Index_WikiEngine_Benchmark_CI.md](./26_Module_Index_WikiEngine_Benchmark_CI.md).

## 🤖 AI Quick Reference

| Dimension | Key information |
|---|---|
| **Purpose** | Branch-level reference for seven conditions the module detail pages do not spell out. |
| **Repository root** | `/Users/blackened-blue/Desktop/codespaces/teamai-cli` (all paths below are relative to it) |
| **Commit** | `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Line numbers refer to this commit. |
| **Method** | Read and grep only. Cited lines were displayed with the Read tool or `grep -n` / `sed -n` at the pinned commit. Nothing was run, built, committed or written to `~/.teamai`. |
| **Citation form** | `path:line` or `path:start-end`. Each claim cites the lines it rests on. |
| **Unverified marks** | Each section ends with a "Not verified" note that names what was searched. |

**Corrections to the brief, found while tracing:**

- There is no `EVIDENCE_DIR` constant. A search for `EVIDENCE` and `evidence` in `src/` found none. Item 2 traces the real paths instead.
- The agy-transcript and opencode-db readers are not in `tool-core`. They are in `packages/tool-agy/src/` and `packages/tool-opencode/src/`. `packages/tool-core/` holds only the shared store-kind type (`packages/tool-core/src/sessions/platform.ts:5-16`).
- There is no runtime "git is piped" message. The only "piped git" text is the lint rule `teamai/piped-git` (item 5).

---

## 1. The `children` field of LocalConfig

**Rule.** `LocalConfig.children` holds one read of a workspace's children. It is set in memory only, and the config writer strips it, so it is never saved to `config.yaml`.

- Type: `children?: WorkspaceChildren` on `LocalConfig` (`src/types.ts:1140`, `src/types.ts:1153`).
- `WorkspaceChildren` has `children`, `leftOut`, `roots` and `fingerprint` (`src/workspace-children.ts:59-75`, fields at `:61`, `:62`, `:68`, `:74`).
- A child is the workspace's walk result for folders set up with teamai, up to `MAX_CHILD_DEPTH = 3` levels down (`src/workspace-children.ts:38`, header at `:1-24`).

**Attach condition and result.** `readWorkspaceChildren(workspace)`:

- Returns the workspace unchanged when `scope !== 'project'` or there is no `projectRoot` (`src/workspace-children.ts:86`). Only the workspace scope has children.
- Returns the workspace unchanged when the walk finds no children and no left-out folders (`src/workspace-children.ts:125`).
- Otherwise returns `{ ...workspace, children: { children, leftOut, roots, fingerprint } }` (`src/workspace-children.ts:130`).
- A child whose config is self mode, or whose team repo differs, goes to `leftOut`, not `children` (`src/workspace-children.ts:116-119`).
- A child whose anchor equals the workspace's own anchor is skipped (`src/workspace-children.ts:109`).

**Who attaches it.** `autoDetectInit` attaches children after it loads the project config and team config (`src/config.ts:1535`, `src/config.ts:1549-1553`). `children: false` skips the walk (`src/config.ts:1549`). Callers that pass `children: false` are `src/config.ts:864` (a dry-run call) and `src/skill-content.ts:132`.

**Persistence rule.** `serializeLocalConfig` removes `children` before it writes (`src/config.ts:750`). The header comment says `children` is "one read of a workspace" and is never persisted (`src/config.ts:737-738`). The module header says the same (`src/workspace-children.ts:20-23`).

**How it is read.**

| Reader | Behaviour | Citation |
|---|---|---|
| `deliveredMembers` | Returns `null` when there are no children. Otherwise returns the workspace's own selection, if it has one, then each child's selection. When the team repo has a projects manifest, each child's projects are cut to those it declares (an undeclared one is left out of that child, with a warning). When the workspace has roles assigned in the team repo, its roles replace each child's (`src/workspace-children.ts:146-175`). | `src/workspace-children.ts:140-175` |
| `describeWorkspaceChildren` | Lines for `pull` and `status`. Empty when `children` is absent. | `src/workspace-children.ts:306-309` |
| `summarizeWorkspaceChildren` | One `status` line, or null. | `src/workspace-children.ts:325-328` |
| `hasWorkspaceChildren` | True when at least one child is read. | `src/workspace-children.ts:337-338` |
| `setChildren` (pull) | Writes `children` = fingerprint into the checkout record, or deletes the field when absent. | `src/pull.ts:1575-1580` |
| pull fast path | Compares the stored fingerprint to the current one. | `src/pull.ts:2342` |
| pull record | Stores the fingerprint in the delivery record. | `src/pull.ts:2267`, `src/pull.ts:3989` |
| recall index | Rebuilds when the index is missing or legacy, or its stored children fingerprint differs. | `src/recall.ts:974`, `src/recall.ts:1051` |
| doctor check | Builds a check for each folder left out. | `src/doctor.ts:1024-1025` |
| hook roots | Passes `children.roots` as team hook child roots. | `src/hooks.ts:5404` |
| other readers | Type pick, contribute fingerprint, viz, status and projects. | `src/locate.ts:67`, `src/contribute.ts:96`, `src/viz.ts:256`, `src/status.ts:77`, `src/projects-cmd.ts:100` |

**Root-of-walk detail.** When pull runs from a linked worktree, the roots found in the main checkout are mirrored into this checkout (`src/workspace-children.ts:127-128`).

**Not verified.**

- The body of `walk()` (the depth and dot-folder rules) was not read. Only the constant `MAX_CHILD_DEPTH` at `src/workspace-children.ts:38` and the header rules at `:13` were read.
- Consumers `src/hooks.ts:5404`, `src/recall.ts:974`, `src/status.ts:77`, `src/projects-cmd.ts:100` and `src/viz.ts:256` each reads the field at the matched line: `src/hooks.ts:5404` passes the roots to the team-hook reconcile, `src/recall.ts:974` rebuilds the index when its stored fingerprint differs, `src/status.ts:77` prints the workspace summary, `src/projects-cmd.ts:100` lists a workspace's children, and `src/viz.ts:256` takes its fingerprint.

---

## 2. The session evidence folder and its per-project fields

**Constant name.** No `EVIDENCE_DIR` constant exists: a grep of non-test `src` finds none. The matches are paths built inline, traced below.

**Where a step leaves evidence.** A step attempt writes files to its `out/` directory. The path is `runs/<run>/attempts/<attempt>/out`.

- `runsDirIn(dataHome)` = `<dataHome>/workflows/runs` (`src/workflow/store.ts:54-56`). `runsDir(config)` resolves the data home (`src/workflow/store.ts:49-51`).
- `attemptsDirIn` = `<runs>/<run>/attempts` (`src/workflow/store.ts:117-119`).
- `attemptDir` = `<attempts>/<attempt>` (`src/workflow/store.ts:122-124`).
- `attemptOutDir` = `<attempt>/out`. The comment says it holds the result file and the evidence archived with the session (`src/workflow/store.ts:136-142`).

**Where the archive keeps it.** The session archive keeps each session's evidence beside the session.

- Layout: `sessions/repos/<repo-identity>/<author>/<session>.jsonl`, `.meta.json`, `.evidence.json`. Unattributed sessions go to `sessions/_unattributed/<author>/` (`src/session-flow/sync.ts:8-21`).
- Repo directory: `repoDir` uses `sessions/repos/<encodeRepoIdentity>`, or `_unattributed` when there is no identity (`src/session-flow/sync.ts:810-818`).
- Author directory: `authorDir` = `<repoDir>/<sanitized author>` (`src/session-flow/sync.ts:973-974`).
- Evidence path: `<authorDir>/<session>.evidence.json` (`src/session-flow/sync.ts:978-984`, evidence at `:983`). A move scans the same file (`src/session-flow/sync.ts:921`).
- Passing the attempt's out directory: `passOutDir` returns the directory only for ids that parse (`src/session-flow/session-publish.ts:187-193`). It is set on the archive ref (`src/session-flow/session-publish.ts:256`).
- Reading it for archive: `evidenceOf` returns `{}` when no `evidenceDir` is set (`src/session-flow/archive.ts:230`). It collects the directory, leaving out the result file (`src/session-flow/archive.ts:234`). On failure it keeps the session with `evidence: 'none'` (`src/session-flow/archive.ts:236-240`).

**Evidence file fields.** `ArchivedEvidenceSchema` is strict: `{ version: 1, files, leftOut? }` (`src/session-flow/session-evidence.ts:40`). Each file is one of two kinds, selected by `kind`:

- `text`: `path`, `type`, `size`, `text`, `cut` (`src/session-flow/session-evidence.ts:34`). The text is masked. `cut` says a cap trimmed it.
- `listed`: `path`, `type`, `size`, `sha256` (`src/session-flow/session-evidence.ts:36`). The content stays on the machine.
- `path` must be relative. It may not contain `\`, and no segment may be empty, `.` or `..` (`src/session-flow/session-evidence.ts:26-30`).
- Text extensions: `.txt`, `.log`, `.json`, `.jsonl`, `.md`, `.html`, `.xml`, `.csv`, `.yaml`, `.yml` (`src/session-flow/session-evidence.ts:15-18`). Listed media types: `.png`, `.jpg`, `.gif`, `.webp`, `.svg`, `.mp4`, `.pdf`, `.zip` and others (`src/session-flow/session-evidence.ts:21-24`).
- Caps: 100 files per step (`src/session-flow/session-evidence.ts:62`), 1 MiB per file (`:65`), 10 MiB of masked text per step (`:68`), and 64 MiB read per text file before it is listed instead (`:71`). `leftOut` counts the files past the cap (`src/session-flow/session-evidence.ts:39-40`).

**Per-project fields (the repo index).** Each repo directory has `_index.json`, with path `<repoDir>/_index.json` (`src/session-flow/sync.ts:969-971`).

- `RepoIndex`: `version`, `repoIdentity` (nullable), `updatedAt`, `sessions` (`src/session-flow/sync.ts:525-530`). Schema defaults at `src/session-flow/sync.ts:553-558`.
- `IndexEntry` fields: `sessionName`, `author`, `platform`, `title`, `cwd`, `repoIdentity`, `messageCount`, `createdAt`, `updatedAt`, `status`, and optional `sessionId`, `teamRevision`, `commits` (`src/session-flow/sync.ts:536-550`). Unknown keys are kept (`looseObject`).

**Codebase evidence (a second "evidence" folder, per project).** The codebase wiki keeps `evidence/code/<project>/`. This is a different store from the session evidence above.

- Written by `writeEnrichResult`: `_manifest.json` and `_domains.json` (`src/enrich-with-ai.ts:305-315`). `writeManifest` writes `_manifest.json` (`src/enrich-with-ai.ts:531-537`). The project directory is `evidence/code/<project>` (`src/enrich-with-ai.ts:457`).
- Manifest V2 fields: `schemaVersion`, `project`, `generatedAt`, `components`, `edges`, `graphLayers?` (`src/wiki-engine/manifest-schema.ts:78-85`).
- Freshness reads the same directory (`src/codebase-freshness.ts:140-161`).

**Not verified.**

- The write path of a session's `.evidence.json` (the body of `saveSession`, `src/session-flow/sync.ts:747-762`) was not read. Only the path at `:983` was read.
- The mask and cap code past `src/session-flow/session-evidence.ts:80` was not read.
- The `_index.json` writer and `_domains.json` schema were not read.

---

## 3. Store directories for the agy-transcript and opencode-db readers

**Correction.** The readers are not in `tool-core`. `agy-transcript` is in `packages/tool-agy/src/`, and `opencode-db` is in `packages/tool-opencode/src/`. Their `storeDir` is passed in by the caller.

### 3a. agy-transcript

- Reader: `readAgyTranscript(source)` (`packages/tool-agy/src/agy-transcript.ts:30-57`).
- Condition 1: the session id must match a UUID, or the reader returns empty (`packages/tool-agy/src/agy-transcript.ts:33`).
- Condition 2: `storeDir` must be set, or it throws (`packages/tool-agy/src/agy-transcript.ts:35`).
- Store roots: `agyStoreRoots(cliStore)` returns `[cliStore, <dirname(cliStore)>/antigravity]` (`packages/tool-agy/src/session-adapter.ts:77-79`). The adapter is built with the same roots (`packages/tool-agy/src/sessions.ts:10`).
- Per root, the file read is `<store>/brain/<sessionId>/.system_generated/logs/transcript.jsonl` (`packages/tool-agy/src/agy-transcript.ts:39`). The first root that yields a `PLANNER_RESPONSE` step is used, and later roots are not read (`packages/tool-agy/src/agy-transcript.ts:45-54`).

**Default `storeDir` for agy.**

- The platform store is `{ in: 'tool-home', home: 'agy', dir: '../antigravity-cli' }` (`packages/tool-agy/src/facts.ts:6-10`).
- The agy tool home is `.gemini/config` (`packages/tool-agy/src/definitions.ts:5-7`).
- `sessionStoreDir` joins the store's `dir` onto the tool home: `p.join(dir, store.dir)` (`src/locate.ts:1680-1682`, `src/locate.ts:1694`). The tool home is the recorded root, else `toolHome(store.home)` on the profile home (`src/locate.ts:1680-1682`). `toolHome` is `src/tool-home.ts:282-284`.
- Result: `~/.gemini/config/../antigravity-cli`, which is `~/.gemini/antigravity-cli`. The app store is `~/.gemini/antigravity`.
- Final files read: `~/.gemini/antigravity-cli/brain/<id>/.system_generated/logs/transcript.jsonl`, then `~/.gemini/antigravity/brain/<id>/.system_generated/logs/transcript.jsonl`.

### 3b. opencode-db

- Reader: `readOpencodeDb(source, processes)` (`packages/tool-opencode/src/opencode-db.ts:38`).
- Condition 1: `storeDir` must be set, or it throws (`packages/tool-opencode/src/opencode-db.ts:42`).
- Path: `<storeDir>/opencode.db` (`packages/tool-opencode/src/opencode-db.ts:43`).
- Condition 2: the session id must be a safe id, and the file must exist. Otherwise the reader returns empty (`packages/tool-opencode/src/opencode-db.ts:45-46`).
- Condition 3: `sqlite3` must be found, or a warning is logged and the reader returns empty (`packages/tool-opencode/src/opencode-db.ts:47-53`).
- Tables queried: `message` and `session_message`, read-only (`packages/tool-opencode/src/opencode-db.ts:55`, `packages/tool-opencode/src/opencode-db.ts:60-64`).

**Default `storeDir` for opencode.**

- Platform store: `{ in: 'xdg-data', child: 'opencode' }` (`packages/tool-opencode/src/facts.ts:5-8`).
- Resolver: when the root kind is `tool-home`, the directory is `<root.dir>/opencode` (`src/locate.ts:1673`). Otherwise it is `$XDG_DATA_HOME/opencode`, or `<profileHome>/.local/share/opencode` when `XDG_DATA_HOME` is unset (`src/locate.ts:1697-1698`).
- Store kinds are documented at `packages/tool-core/src/sessions/platform.ts:5-16`.
- Result: `$XDG_DATA_HOME/opencode/opencode.db`, else `~/.local/share/opencode/opencode.db`.

**Not verified.**

- `defaultToolHome` (`src/tool-home.ts:430`) joins `$HOME` with the tool's home root from its descriptor (`:435-439`). For agy that root is `.gemini/config` (`packages/tool-agy/src/definitions.ts:7`).
- `storeDir` is set by `src/token-usage/index.ts:18-21` for the agy and OpenCode readers, from `sessionStoreDir`. The OpenCode reader fails without it (`packages/tool-opencode/src/opencode-db.ts:42`).
- The SQLite column contract beyond the columns in the query (`packages/tool-opencode/src/opencode-db.ts:28-30`) was not read.

---

## 4. WorkflowFolder.read: every condition that returns invalid

**Entry point.** `read(folderDir)` runs `FolderFiles.read` and `gitModes` in parallel, then `fromFiles` (`src/workflow/folder.ts:43-47`). The export is `WorkflowFolder` (`src/workflow/folder.ts:228`). The result type is `files` or `invalid` with a `problem` string (`src/workflow/folder.ts:35-37`).

**Invalid condition A: a file the folder walk cannot read as a plain file.** `FolderFiles.read` collects problems, and any problem makes the whole folder invalid (`src/resources/folder-files.ts:28-61`, result at `:61`).

| Trigger | Stored problem | Message | Citation |
|---|---|---|---|
| Directory cannot be listed | `unreadable`, path = relative directory | `<path> cannot be read` | `src/resources/folder-files.ts:34-37`, `:68` |
| Entry cannot be stat'ed | `unreadable` | `<path> cannot be read` | `src/resources/folder-files.ts:45`, `:47` |
| Entry is a symlink | `symlink` | `<path> is a symlink` | `src/resources/folder-files.ts:48`, `:67` |
| File cannot be read as a regular file | `unreadable` | `<path> cannot be read` | `src/resources/folder-files.ts:51-53` |

- Entries whose name starts with `.` are skipped and are not invalid (`src/resources/folder-files.ts:42`).
- Problems are joined with `, ` (`src/workflow/folder.ts:66`).
- `openRegularFile` throws for a non-regular file (`packages/shared/src/regular-file.ts:63`). `readRegularFile` is at `packages/shared/src/regular-file.ts:75`. The folder walk catches any throw from the read and records `unreadable` (`src/resources/folder-files.ts:51-53`). That `readRegularFile` reaches `openRegularFile` was not read (see Not verified).
- **Trap.** If the folder root itself cannot be listed, the relative path is `''`. The message then starts with a space: ` cannot be read` (`src/resources/folder-files.ts:34-37`, `:68`).

**Invalid condition B: a file that is not UTF-8 text.** Each file is decoded with a fatal decoder (`src/workflow/folder.ts:97-103`). A failure is recorded as binary. The check runs only when Condition A found no problems (`src/workflow/folder.ts:66`). The message is `<file> is not UTF-8 text`, joined with `, ` (`src/workflow/folder.ts:73`, `:77`).

**Invalid condition C: the folder holds more than 1 MiB.** The limit is `MAX_BYTES = 1024 * 1024` (`src/workflow/folder.ts:25`). The size is the sum of `Buffer.byteLength` of each file's content after CRLF is converted to LF (`src/workflow/folder.ts:74`, `:83-85`). It is checked in `withinLimit` (`src/workflow/folder.ts:87`). The message is:

`it holds <total> bytes, more than the 1048576 bytes (1 MB) a folder may hold. Its largest files: <up to 5 path (bytes)>` (`src/workflow/folder.ts:88-90`).

**Not invalid (silently handled).**

- `gitModes` failure returns an empty map, so each file keeps its disk executable bit (`src/workflow/folder.ts:50-61`, `:74`).
- A shipped folder skips git modes (`src/workflow/folder.ts:224-226`).
- An empty folder returns `files: []` (`src/resources/folder-files.ts:61`).

**Not verified.**

- `readRegularFile` (`packages/shared/src/regular-file.ts:75-83`) has one body. It opens a regular file and reads it, with no size cap. The 1 MB total check is in `read` (`src/workflow/folder.ts:87`).
- `read` does not check the `WORKFLOW.yaml` marker. The marker is only exported (`src/workflow/folder.ts:22`). Callers check it: `src/resources/workflows.ts:18` through `holdsMarker`, and `src/dashboard/layered-resources.ts:247`.

---

## 5. The piped-git fix message

**Correction.** There is no runtime message about a piped git command. The only match is the lint rule `teamai/piped-git`. A search of `src/` and `packages/` for "piped" with git, fix or hint returned only the rule. The other `piped` hits are about stdin.

**Rule file.** `oxlint-plugin-teamai/rules/piped-git.js`. It is registered in `oxlint-plugin-teamai/index.js:30` and `:85`. The README entry is `oxlint-plugin-teamai/README.md:24`.

**Condition.**

- The pattern is `/\bgit\s+(?:[^;&|\n]|>&)*\|(?!\|)/` (`oxlint-plugin-teamai/rules/piped-git.js:6`). It matches `git` followed by text that has no `;`, `&`, `|` or newline, then a single `|` that is not `||`. A `2>&1` redirect is allowed.
- The rule checks string literals and template literals (`oxlint-plugin-teamai/rules/piped-git.js:43-44`). A template's `${}` parts are read as `x` (`oxlint-plugin-teamai/rules/piped-git.js:14`).
- Lines that start with `|` are Markdown table rows, and they are ignored (`oxlint-plugin-teamai/rules/piped-git.js:27-28`).
- Files under `oxlint-plugin-teamai/` are skipped (`oxlint-plugin-teamai/rules/piped-git.js:40`).

**Result: the message (verbatim).**

> This script pipes a git command into the next one, and a pipe exits with its last command, so a git that fails reads as an empty answer: a hook that was to refuse a push lets it through. Capture the output first and exit when the git fails, as in subjects=$(git log …) || exit 1.

Source: `oxlint-plugin-teamai/rules/piped-git.js:31-32`.

**Fix hint.** The part after the colon: "Capture the output first and exit when the git fails, as in `subjects=$(git log …) || exit 1`" (`oxlint-plugin-teamai/rules/piped-git.js:32`).

**Not verified.**

- `stringLiteralValue` (`oxlint-plugin-teamai/utils.js:240`) returns a value only for an ESTree `Literal` that holds a string. A concatenation or template is not a `Literal`, so it gives undefined. An escape is already decoded in the Literal's value. `repositoryPath` (`:164`) returns the workspace root and the file's path relative to it.

---

## 6. The benchmark suite cache path

**Writer.** `syncTeamDefinitions` writes each valid suite to `suiteCachePath(config, name)`, with `validatedAt` added (`src/benchmark/suite-cache.ts:313-315`).

**Path pattern.** `suiteCachePath` = `<suiteCacheDir>/<name>.json` (`src/benchmark/suite-cache.ts:98-99`).

`suiteCacheDir` (`src/benchmark/suite-cache.ts:87-96`):

- Self mode (`isSelfMode(config)`): `<dataHome>/workspaces/<managedMcpWorkspaceId(businessRoot)>/benchmarks/cache` (`src/benchmark/suite-cache.ts:91-92`).
- Otherwise: `<dataHome>/benchmarks/cache` (`src/benchmark/suite-cache.ts:95`).
- `dataHome` is `getDataHome(config)` (`src/benchmark/suite-cache.ts:88`). `getDataHome` returns `localConfig.dataHome` when set (`src/types.ts:3876-3881`). The fallback past line 3882 was not read.

**The name is the directory, not the suite's own name field.** `name` = basename of the directory that holds the suite file (`src/benchmark/suite-cache.ts:295`). A suite whose `name` field differs from its directory is cached under the directory name.

**Write and prune rules.**

- A dry run writes nothing (`src/benchmark/suite-cache.ts:313`) and prunes nothing (`src/benchmark/suite-cache.ts:328`).
- A suite that fails validation keeps its last cached version, unless one of its diagnostics has a `code` (`src/benchmark/suite-cache.ts:320-322`). `dropsKeptVersion` is `src/workflow/cache.ts:721-723`.
- After a sync, every `<name>.json` not settled in this sync is removed (`src/benchmark/suite-cache.ts:337-340`).

**Reader.** `listCachedSuites` reads `*.json` names from the cache directory (`src/benchmark/suite-cache.ts:125-127`). `loadCachedSuite` reads one by name (`src/benchmark/suite-cache.ts:103`).

**Not verified.**

- `writeJsonAtomic` (`src/utils/fs.ts:392-`) creates the parent directory, writes the JSON to a temp file with a random name (`:410`), and defaults the mode to `0o600`, or to the existing file's mode (`:397-408`).
- `managedMcpWorkspaceId` (`src/types.ts:1833`) is the first 12 hex characters of the SHA-1 of the workspace root.
- `getDataHome` (`src/types.ts:3876-3884`) returns `dataHome` when it is set, else `getTeamaiHome(scope, projectRoot)`.

---

## 7. How the LEDGER-<n> number is chosen

**Rule.** The number is the count of existing `LEDGER-<digits>.md` files in the world directory, plus one. It is not the highest existing number plus one.

- `const n = fs.readdirSync(world.dir).filter((name) => /^LEDGER-\d+\.md$/.test(name)).length + 1;` (`scripts/verify/ledger.ts:823`).
- File: `path.join(world.dir, \`LEDGER-${n}.md\`)` (`scripts/verify/ledger.ts:824`).
- The heading is `# Ledger <n>: world <runId>`, with the build commit and version (`scripts/verify/ledger.ts:825`).

**When a ledger already exists.**

- There is no existence check. The write is `fs.writeFileSync(file, ...)` (`scripts/verify/ledger.ts:826`), so an existing file of the same name is replaced.
- Example: `LEDGER-1.md` and `LEDGER-3.md` exist. The count is 2, so `n = 3`, and `LEDGER-3.md` is overwritten.
- A gap is enough to overwrite, since the count does not track which numbers exist.

**Entry points and retention.**

- `runLedger(world)` writes the file, prints it, and returns `{ verdict, leaks }` (`scripts/verify/ledger.ts:798`, `scripts/verify/ledger.ts:827`, `scripts/verify/ledger.ts:829`).
- The `ledger <run>` verb calls it. It exits 0 only when `leaks === 0` (`scripts/verify/verify.ts:145`). The help text says it exits 1 on any LEAK (`scripts/verify/help.ts:11`).
- Cleaning a world keeps `world.json`, `logs`, `observed.jsonl` and every `LEDGER-<n>.md` (`scripts/verify/verify.ts:73-78`, the keep test at `:76`).
- The agent wait-budget script calls the same function on its own world (`scripts/agent-wait-budget.ts:685`). It excludes ledger files from its own listing (`scripts/agent-wait-budget.ts:698`).

**Not verified.**

- `world.dir` is `realpath(WORLDS_ROOT)/<runId>` (`scripts/verify/world.ts:365`). `buildWorld(runId, dir, tmp)` (`:407`) creates the `home`, `pkg`, `install`, `project` and `logs` folders under it.
- Two concurrent `ledger` runs on one world can pick the same number. `n` is the count of `LEDGER-<n>.md` files plus one (`scripts/verify/ledger.ts:823`), and the file is written with a plain `writeFileSync` (`:826`), with no exclusive-create flag. The second write replaces the first.

---

## Summary of checks

Each item in the sections above is answered from the code. Two findings matter: concurrent ledger runs can pick the same `LEDGER-<n>.md` number (`scripts/verify/ledger.ts:823-826`), and `readRegularFile` has no size cap of its own.
