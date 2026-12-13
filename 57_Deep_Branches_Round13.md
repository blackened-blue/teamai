# 57 Deep Branches, Round 13
<!-- search-anchor: Deep Branches, Round 13, src/deep-enrich.ts, src/codebase-freshness.ts, src/index.ts, src/status.ts, src/enrich-with-ai.ts, src/git-hook.ts, src/uninstall.ts, src/recall.ts, src/utils/partition.ts, workflows/teamai-codebase-enrich.yaml, WIKI_ROOT, MAX_MODULES, removeGitHook, safelyAbsent, baselineForPage, readRegularFile, readAnchorFile, runPhaseGraph, SourceAnchor, statusAll, projectRoot, listDirs -->
## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: freshness hash comparison, status orphan rule, uninstall post-merge hook, enrich steps, missing source state |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Position in the overall architecture: [teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (read-only). Every `file:line` below was opened with Read, a line-range print, or a grep that prints the exact line. Lines that were searched for and not traced say so. No repository file was modified and no status, uninstall, codebase or import command was run.

Premise notes (where the brief did not match the code):
- Item 3: uninstall does not remove `hook.teamai-post-merge` itself. It calls `removeGitHook` in `src/git-hook.ts`, and line 2930 of `src/uninstall.ts` is only the manual-cleanup message printed when that call throws.
- Item 4: the enrich workflow `env:` values are not read by any CLI verb. The CLI verbs take flags only. The values reach the shell that expands `"$WIKI_ROOT"` and the other variables in the command line.
- Item 5: `missing` is produced in one place only, `src/codebase-freshness.ts:308`. `src/source.ts` has no freshness state; its only `missing` text is path resolution (`src/source.ts:235-246`), which is unrelated.

## 1. The freshness comparison (current, stale, missing, unknown)

Entry: `annotateCodebaseSourceFreshness` (`src/codebase-freshness.ts:342-393`), called from `src/recall.ts:17` and `src/recall.ts:1504-1512`.

Inputs compared:
- Expected hash: the `sha256` of the manifest `files` entry whose `relativePath` equals the source path (`src/codebase-freshness.ts:289-300`). It is lowercased (`:294`) and must match `/^[a-f0-9]{64}$/i` (`:300`). A path listed twice maps to `null`, which fails the same check (`:294`, `:298-300`).
- Actual hash: `createHash('sha256')` over the file's UTF-8 decoded text, read with `readRegularFile(..., 'utf8')` (`src/codebase-freshness.ts:329-330`). The hash is over decoded text, not raw bytes. The manifest writer hashes the same decoded text (`src/wiki-engine/code-knowledge/code-collector.ts:139`, `:147`).

Rule for the two hashes: `actualHash === expectedHash ? 'current' : 'stale'` (`src/codebase-freshness.ts:332`).

States and their conditions:
- `current`: both hashes are present and equal (`src/codebase-freshness.ts:332`).
- `stale`: both hashes are present and differ (`src/codebase-freshness.ts:332`).
- `missing`: the candidate path is absent and the nearest existing ancestor is a directory inside the checkout. The code checks `realpath` ENOENT (`src/codebase-freshness.ts:305-307`), then `safelyAbsent` (`:199-239`), then returns `missing` (`:307-308`). Item 5 covers the trigger in detail.
- `unknown`: every other outcome. Each branch, in order:
  - No manifest repo identity, or the checkout's remotes do not contain it; invalid `sourceSubdir`; invalid or non-code or ignored source path (`src/codebase-freshness.ts:257-266`).
  - Source root outside the checkout, or not a directory (`:268-281`).
  - Candidate outside the source root, ignored, or not a code file (`:283-285`).
  - No baseline entry, or a baseline hash that is not 64 hex characters (`:298-300`).
  - `realpath` fails with anything other than an absent path that passes `safelyAbsent` (`:305-311`).
  - Resolved file outside the checkout, ignored, or not code (`:314`); `stat` fails (`:318-321`); not a regular file (`:324`); read or hash throws (`:333-334`).
  - No manifest for the page: `baselineForPage` returns null (`:377-379`).
  - No current checkout, or a checkout that cannot be read (`:381-388`). The anchor keeps its `lastScan`.

How the manifest is chosen (`baselineForPage`, `src/codebase-freshness.ts:157-197`): the colocated `evidence/code/<slug>/source-manifest.json` is used when it parses (`:172-178`). A corrupt or escaping colocated manifest returns null and is not masked by a root manifest (`:180-182`). The root `source-manifest.json` is used only when the teamwiki holds exactly one evidence codebase, which is this slug, and the root manifest names it or names no project (`:187-196`).

Result: the state is stored on the in-memory `SourceAnchor` (`src/codebase-freshness.ts:248-254`) and printed by recall as `source.path=freshness (last scan: ...)` (`src/recall.ts:786-793`). Nothing is written to disk (see item 5).

Not verified: the body of `readRegularFile` (`@teamai/shared/regular-file`) and `safeIgnore` / `isCodeFile` were not read; their behavior is taken from the names and call sites.

## 2. The status --all orphan rule

Entry: `teamai status --all` (`src/index.ts:291` declares the option; `src/status.ts:56-58` dispatches to `statusAll`). `statusAll` starts at `src/status.ts:245`.

Scan: list directories under `projectsRootDir()` (`src/status.ts:246-247`). `projectsRootDir(home = getUserHome())` (`src/utils/partition.ts:449`) follows the install-home override that the attempt clone sets (`src/index.ts:142-146`), so inside a workflow attempt's clone the scan reads that install's projects, not the member's home. For each slug, read the anchor file (`src/status.ts:263`, `readAnchorFile` at `src/utils/partition.ts:465-474`). The config's recorded root is read only for display (`src/status.ts:271-281`).

Verdict, in order (`src/status.ts:290-309`):
- No anchor: `unknown` (`:292-295`). An unknown partition is never called an orphan.
- Anchor present but `pathExists(anchor)` is false: `ORPHAN`, and `orphanCount` is incremented (`:296-298`).
- `projectSlug(anchor) === slug`: `active` (`:299-300`).
- `earlierProjectSlugs(anchor)` includes the slug: `active (legacy name; renamed automatically on next command)` (`:301-306`). The comment at `:303-304` states that status --all never renames anything.
- Otherwise: `corrupt — dir name does not match anchor` (`:307-308`).

The orphan rule therefore reads: the partition has an anchor file, and the anchor path no longer exists. The comment at `src/status.ts:284-289` gives the reason. The config's `businessRepoRoot` or `projectRoot` is a workspace path that can point at a linked worktree, so its disappearance does not prove the shared partition is orphaned.

The warning at `src/status.ts:318-323` says orphans are never deleted automatically and prints a manual command, `rm -rf "<root>/<slug>"`, as text only.

No deletion in the code path. Evidence:
- `src/status.ts` contains no `rm`, `unlink`, `rmdir` or `remove` call. Its imports come from `src/utils/fs.js` (`listDirs`, `pathExists`, `readFileSafe`, `src/status.ts:12`) and `src/utils/partition.js` (`readAnchorFile`, `projectSlug`, `earlierProjectSlugs`, `src/status.ts:24`).
- `listDirs` uses `fse.readdir` (`src/utils/fs.ts:616-622`). `pathExists` is `fse.pathExists` (`src/utils/fs.ts:710-712`). `readAnchorFile` only reads (`src/utils/partition.ts:465-474`).

Not verified: `readRegularFile` and `fse` internals were not read. The `status --all` path was not executed, per the brief.

## 3. The uninstall handling of the post-merge git hook

Git hook names: `GIT_HOOK_EVENTS = ['post-checkout', 'post-merge', 'post-rewrite']` (`src/git-hook.ts:35`). Each event's config section is `hook.teamai-<event>` (`src/git-hook.ts:47-49`), so the post-merge section is `hook.teamai-post-merge`.

Planning condition (`src/uninstall.ts:1998-2017`):
- Runs only when `localConfig.projectRoot` is truthy (`:1998`).
- For each checkout in `plan.checkouts` (`:2004`), a checkout is counted once per git common dir (`:2005`, `:2007`).
- It runs `removeGitHook(root, { dryRun: true })` (`:2009`). A checkout is recorded only when the dry run returns at least one name (`:2011`, `:2012`).
- If any checkout is recorded, `plan.gitHook = { repoDir, entries, checkouts }` (`:2017`).
- In the empty-plan check, `plan.gitHook === null` is one of the conditions (`src/uninstall.ts:2053`). The enclosing function is `isPlanEmpty` (`src/uninstall.ts:2027`).

Action (`src/uninstall.ts:2922-2932`, in `executeRemoval`):
- If `plan.gitHook` is set (`:2922`), for each checkout it calls the real `removeGitHook(repoDir)` (`:2925-2926`) and logs success (`:2927`).
- If that call throws, the catch logs a warning (`:2928-2929`). The warning names `hook.teamai-post-checkout`, `hook.teamai-post-merge` and `hook.teamai-post-rewrite`, and the `# >>> teamai git hook` block in the three `.git/hooks` scripts (`:2930-2931`). Uninstall continues.

What `removeGitHook` does (`src/git-hook.ts:358-378`):
- If no hook directory is found, it returns an empty list (`:362`).
- For each event (`:365`), it checks the section `hook.teamai-<event>` (`:366-369`). If present, it records the section (`:370`) and runs `git config --local --remove-section` (`:372`). A non-zero exit throws (`src/git-hook.ts:389-393`).
- It then calls `removeHookScriptBlocks` (`:375`). For each script in the common hooks directory and the `core.hooksPath` directory (`:326-330`), it skips a symlink (`:333`), removes the block between the markers (`:337`, `withoutScriptBlock` at `src/git-hook.ts:74-79`), and deletes the file when only the shebang is left (`:344`). Otherwise it writes the file back (`:345`).

Not verified: `gitCommonDir` and `gitFindsNoRepository` were not read. Whether `removeGitHook` in dry-run mode can throw was not traced.

## 4. The codebase enrich steps: env and output per step

Runtime note: the local driver builds the command step's environment as the process environment, then the lease `env`, then the command-step marker (`src/workflow/drivers/local/local-driver.ts:1535-1537`). The command runs through `spawn(command, { shell: true, env })` (`src/command-shell.ts:12-13`, `src/workflow/shell-command.ts:45`). So `"$WIKI_ROOT"` in a command line expands from the step's `env:` block. No CLI verb reads `WIKI_ROOT`, `PROJECT`, `RESULTS`, `TEXT`, `WHY`, `MAX_MODULES` or `SLUG` from `process.env`; a grep of `src/` outside tests found no such reads.

### 4a. teamai-codebase-enrich (`workflows/teamai-codebase-enrich.yaml`)

| Step | env set (yaml line) | Command or prompt | CLI verb and handler | Output file |
|---|---|---|---|---|
| plan | `WIKI_ROOT`, `PROJECT` (`:14`) | `teamai codebase enrich-plan --wiki-root "$WIKI_ROOT" --codebase "$PROJECT"` (`:13`) | `enrich-plan` (`src/index.ts:2112`) calls `CodebaseEnrich.plan` (`src/enrich-with-ai.ts:374-381`) | None. Returns modules and interfaces as JSON |
| modules | none (`:18-41`) | `answer` per module, `for_each` over `plan` modules (`:20`, `:27-37`) | none, the workflow answers | None from the step |
| summary | `PROJECT`, `RESULTS` (`:51`) | `teamai codebase enrich-summary --codebase "$PROJECT" --results "$RESULTS"` (`:50`) | `enrich-summary` (`src/index.ts:2126`) calls `CodebaseEnrich.summary` (`src/enrich-with-ai.ts:433-447`) | None. Read-only |
| domain | none (`:56-72`) | `answer` for the repository domain (`:56`) | none, the workflow answers | None from the step |
| write | `WIKI_ROOT`, `PROJECT`, `RESULTS`, `TEXT`, `WHY` (`:88-92`) | `teamai codebase enrich-write ...` (`:86`) | `enrich-write` (`src/index.ts:2140`) calls `CodebaseEnrich.write` (`src/enrich-with-ai.ts:449-464`) | `_manifest.json` and `_domains.json` under `<wiki_root>/evidence/code/<project>` |

How `write` produces the files: the evidence directory is `path.join(target.wikiRoot, 'evidence', 'code', target.project)` (`src/enrich-with-ai.ts:457`), checked by `assertWithinRoot` (`:458`). `writeEnrichResult` (`src/enrich-with-ai.ts:305-316`) calls `writeManifest` (`:306`), which writes `_manifest.json` (`src/enrich-with-ai.ts:531-537`, path at `:533`). It then writes `_domains.json` (`src/enrich-with-ai.ts:315`). The step declares `writes: ["{{ inputs.wiki_root }}"]` (`workflows/teamai-codebase-enrich.yaml:94`). When no module answered, `write` returns `{ modules: 0, domain: '' }` and writes nothing (`src/enrich-with-ai.ts:452`).

Not verified: `extractedContext` (`src/enrich-with-ai.ts:359`), which `plan` and `write` call to read the teamwiki facts cache. The description at `src/index.ts:2113` says it reads the facts cache, but its body was not read here; it is outside this note.

### 4b. teamai-codebase-deep-enrich (`workflows/teamai-codebase-deep-enrich/WORKFLOW.yaml`)

| Step | env set (yaml line) | CLI verb and handler | Output written |
|---|---|---|---|
| plan | `WIKI_ROOT`, `PROJECT`, `MAX_MODULES` (`:16`) | `deep-enrich-plan` (`src/index.ts:1986`) calls `DeepEnrich.plan` (`src/deep-enrich.ts:1147`) | Deletes stale AI docs (see below), writes `_review/progress.json` |
| components, write per item | `WIKI_ROOT`, `PROJECT`, `SLUG`, `TEXT`, `WHY` (`:41-47`) | `deep-enrich-write --component` (`src/index.ts:2010`) calls `DeepEnrich.write` (`src/deep-enrich.ts:1216`) | `docs/<slug>.md` (`src/deep-enrich.ts:631`) |
| architecture-write | `WIKI_ROOT`, `PROJECT`, `TEXT`, `WHY` (`:70-74`) | `deep-enrich-write --architecture` (`src/index.ts:2010`) calls `DeepEnrich.write` and `writeArchitectureDoc` (`src/deep-enrich.ts:1225`, `:638`) | `docs/architecture.md` (`src/deep-enrich.ts:651`, path at `:1039-1041`) |
| graph | `WIKI_ROOT`, `PROJECT`, `MAX_MODULES` (`:80`) | `deep-enrich-graph` (`src/index.ts:2039`) calls `DeepEnrich.graph` (`src/deep-enrich.ts:1235`) | Graph docs from `runPhaseGraph` (`src/deep-enrich.ts:659`); `graph-g6-triples.md` (`:916`) |
| scenarios | none (`:86`, `answer_file: scenarios.md`) | none, the workflow answers | None from the step |
| finish | `WIKI_ROOT`, `PROJECT`, `MAX_MODULES`, `TEXT`, `WHY` (`:101-105`) | `deep-enrich-finish` (`src/index.ts:2055`) calls `DeepEnrich.finish` (`src/deep-enrich.ts:1260`) | `graph-g5-scenarios.md` (`:1268`, `:959`); index files via `runPhaseIndexEnhance` (`:1277`) |
| publish | `WIKI_ROOT`, `PROJECT` (`:112`) | `deep-enrich-publish` (`src/index.ts:2074`) calls `DeepEnrich.publish` | Commits and pushes the paths listed at `src/deep-enrich.ts:1322` |

Details of the plan step:
- The docs directory is `<evidence>/docs` (`src/deep-enrich.ts:1150`).
- Progress is persisted by `saveProgress` to `<evidence>/_review/progress.json` (`src/deep-enrich.ts:177-181`, writer at `:206-209`). `plan` calls it at `:1188` and `:1207`.
- When the manifest is newer than the progress start, `invalidateStaleAiDocs` runs (`src/deep-enrich.ts:1177-1183`). It deletes each component doc `<slug>.md`, `architecture.md`, `graph-g5-scenarios.md` and `graph-g6-multihop.md` (`src/deep-enrich.ts:1080-1093`).

Details of the other steps:
- `graph` saves progress (`src/deep-enrich.ts:1242`, `:1245`), runs `runPhaseGraph` (`src/deep-enrich.ts:1243`, defined at `:659`), and then `runPhaseAiGraph`, which writes `graph-g6-triples.md` (`src/deep-enrich.ts:912`, `:916`) and returns the scenario brief (`:1247`).
- `finish` writes the G5 scenarios (`src/deep-enrich.ts:1268`, writer at `:951-959`). It then calls `runPhaseIndexEnhance` (`src/deep-enrich.ts:1277`), which writes `docs/README.md` and `docs/graph-coverage.md` (`:983-984`), and updates `router.md` (`:999`, `:1007`) and `index.md` (`:1011`, `:1030`, `:1032`) under the wiki root.

Not verified:
- Which of the `graph-g1` to `graph-g9` docs `runPhaseGraph` writes. The list of names is at `src/deep-enrich.ts:867`, inside `writeQualityReports` (`:859`).
- The `answer_file` targets `component.md`, `architecture.md` and `scenarios.md` (`workflows/teamai-codebase-deep-enrich/WORKFLOW.yaml:31`, `:56`, `:86`) are written by the workflow engine. The engine code that writes them is outside this note.
- The commit and push body of `publish`: `src/deep-enrich.ts:1322-1326` lists the paths only (the evidence folder, `router.md` and `index.md`, relative to the repo), and `autoPushTeamRepo` is imported at `:1328`.

## 5. When a deleted source becomes missing

Trigger, all of which must hold (`src/codebase-freshness.ts:305-308`, `:199-239`):
1. A manifest baseline exists for the page (`baselineForPage`, `src/codebase-freshness.ts:157-197`).
2. The source's manifest identity is one of the checkout's remotes (`src/codebase-freshness.ts:265-266`). A remote mismatch returns `unknown` before any file check, so a deleted file in such a checkout is `unknown`, not `missing`.
3. The candidate path resolves to ENOENT from `realpath` (`src/codebase-freshness.ts:305-307`).
4. `safelyAbsent` returns true (`src/codebase-freshness.ts:199-239`):
   - `lstat` on the candidate throws ENOENT (`:202-208`). A dangling symlink succeeds here and returns false (`:202-204`, comment at `:222-223`).
   - Walking up from the candidate's parent, the first ancestor whose `realpath` succeeds must be a directory inside the checkout (`:210-217`). An ancestor that is a dangling link returns false (`:221-226`).

State written: `withFreshness('missing')` (`src/codebase-freshness.ts:307-308`), which sets `freshness: 'missing'` on a copy of the `SourceAnchor` (`:248-254`). The copy is assigned back to `result.sources` (`:378-391`).

Persistence: none traced. The annotation is in memory for one recall call. `freshness` is read in `src/recall.ts:786-793` for printing only, and in the fallback at `src/recall.ts:1510`, which sets `unknown`. The type is declared in `src/code-knowledge-recall.ts:23`. A grep of `src/` outside tests found no other writer of `freshness` and no file write of it.

Not verified: the behavior of `readRegularFile` and `realpath` on Windows was not traced, and no run was executed.

## Summary

| Item | Rule or result | Key citations |
|---|---|---|
| 1 | `current`/`stale` by SHA-256 of decoded text; `missing` and `unknown` as listed | `src/codebase-freshness.ts:289-332` |
| 2 | Orphan = anchor present but its path gone; never deleted | `src/status.ts:296-298`, `:318-323` |
| 3 | Plan when `projectRoot` set; remove `hook.teamai-{post-checkout,post-merge,post-rewrite}` and script blocks | `src/uninstall.ts:1998-2017`, `:2922-2932`; `src/git-hook.ts:358-378` |
| 4 | Each step's env and output as tabled | `workflows/teamai-codebase-enrich.yaml`, `workflows/teamai-codebase-deep-enrich/WORKFLOW.yaml` |
| 5 | `missing` only when absent path and absent ancestor chain; in memory only | `src/codebase-freshness.ts:305-308`, `:199-239` |
