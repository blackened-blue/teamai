# 43. Module Detail: scripts, oxlint plugin, website, root configs
<!-- search-anchor: Module Detail: scripts, oxlint plugin, website, root configs, package.json, oxlint-plugin-teamai/utils.js, oxlint-plugin-teamai/index.js, world.ts, verify.ts, scripts/check-docs.mjs, scripts/check-docs.ts, world.json, scripts/verify.mjs, src/tool-registry.ts, scopedFiles, measureAgentWait, onCleanup, runOn, TOOL_ORDER, cleanedAt, importVisitors, createTypeAliasEnvironment, createRequire, TEAMAI_WORKFLOW_ATTEMPT, renderToolSupportPage, createWorld -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Internal detail for scripts, lint plugin, website and root configs. |
| **Architecture layer** | As in the module index for the same files |
| **Upstream components** | Callers are listed per file where the code shows them |
| **Downstream components** | See each file's I/O notes |
| **Code entry** | Exports cited per file |
| **Core mechanisms** | Not applicable as a summary; see each file section |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per file |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



**Scope:** the non-test files of `scripts/` (including `scripts/verify/`, `scripts/verify/leftovers/`, `scripts/doc-checks/` and `scripts/codemods/`), `oxlint-plugin-teamai/` (rule files, helpers, the vendored anti-slop code and its test harness), `website/` (build and source files, not assets), and the root `tsup.config.ts`, `vitest*.config.ts`, `package.json` scripts and `.oxlintrc.json` (read for wiring only). File list and roles come from [31_Module_Index_Scripts_Plugin_Website.md](./31_Module_Index_Scripts_Plugin_Website.md).

**Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f` (branch `main`).
**Path base:** citations are repository-relative to `/Users/blackened-blue/Desktop/codespaces/teamai-cli/`. `file:line` points at the line in that file.
**Read-only:** nothing was built, linted, tested or run. No verify world was started. Test files were not read.
**Verification:** a line is cited as read when the file or range was opened with Read. Subsections 3.6 and 3.8 also cite lines that came from grep output; each bullet says where its body was not read.
**Coverage pass 2:** these files were read in full in this pass, and their sections now state the facts with Read-verified lines: `scripts/verify/observer.ts`, `ledger.ts`, `leftovers.ts`, `world.ts`, `leftovers/sbx.ts`, `leftovers/remote.ts`, `doc-checks/workflow-docs-examples.ts`, `mock-teamai-server.mjs`, and `website/styles.css` lines 41-103.
**Coverage pass 3:** the verify files `doctor.ts`, `instances.ts`, `members.ts`, `help.ts`, `target.ts`, `leftovers/containers.ts`, `leftovers/places.ts` and `leftovers/processes.ts` were read in full; `agent-wait-budget.ts` was read for its measuring, counting and comparing functions up to `measureAgentWait` line 600; the doc-check files `anchors.ts`, `readme-matrix.ts`, `skill-content.ts` and `skill-commands-exist.ts` were read in full; and the lint and anti-slop files `fs-calls.js`, `type-alias-resolution.ts`, `padding-line-ast.ts`, and the parts of `imports.js`, `dictionary-types.ts`, `padding-line-between-statements.ts` and `no-known-value-widening.ts` named in section 5 were read. What remains unread is listed in section 5.

## Table of contents

1. Root configuration: `tsup.config.ts`, the three vitest configs, `package.json` scripts, `.oxlintrc.json` wiring
2. `website/`
3. `scripts/`: loaders and wrappers, documentation checks, model prices, verify harness, agent wait budget, doc-checks
4. `oxlint-plugin-teamai/`: plugin entry, helpers, one section per rule group, anti-slop rules and vendored code
5. Gaps: bodies not read and files only partly covered

## 1. Root configuration

### 1.1 `tsup.config.ts` (79 lines)

- Entries (`tsup.config.ts:52-61`): five executables, `index` (`src/bin.ts`), `cli` (`src/cli.ts`), `runtime-sandbox`, `runtime-t3`, `runtime-paseo` (each `packages/runtime-*/src/main.ts`). The comment on lines 49-51 says each shipped runtime adds one line.
- Output (`tsup.config.ts:62-68`): `format: ['esm']`, `target: 'node20'`, `outDir: 'dist'`, `clean: true`, `splitting: false`, `sourcemap: true`, `dts: false`.
- Bundling (`tsup.config.ts:73`): `noExternal: [/^(?!web-tree-sitter$)/]`, so every dependency is bundled except `web-tree-sitter`, which loads its `.wasm` from its own package (comment lines 69-72).
- Banner (`tsup.config.ts:75-78`): a `#!/usr/bin/env node` line and a `createRequire` shim so bundled CommonJS can call `require`.
- Plugin `ascii-output` (`tsup.config.ts:13-46`, registered at line 74):
  - `NON_ASCII` regex `/[\u0080-￿]/g` (`:11`).
  - Parses each chunk with `acorn` (`:1`, `:18-26`) to collect comment and regular-expression token spans.
  - Rewrites non-ASCII characters inside those spans as `\uXXXX` (`:31-35`).
  - Throws `ascii-output: an escaped non-ASCII character at ... needs a manual \u escape` when the character is already escaped (`:32`).
  - Throws `ascii-output: non-ASCII character outside a comment or regular expression in ...` when any non-ASCII character is left (`:42`).
- Purpose stated in the comment (`:4-10`): a non-ASCII byte made V8 decode a 5.5 MB bundle as UTF-16, costing about 9 ms per command start. The comment reports this as the reason for the plugin.
- Callers: the `build` script, `package.json:41` (`"build": "tsup"`). `pretest:e2e` also runs the build (`package.json:46`).

### 1.2 `vitest.config.ts` (45 lines)

- Include globs (`vitest.config.ts:7`): `src/__tests__/**/*.test.ts`, `packages/*/src/**/*.test.ts`, `oxlint-plugin-teamai/**/*.test.ts`, `scripts/**/*.test.ts`.
- Exclude (`vitest.config.ts:9`): `src/__tests__/e2e/**`, `src/__tests__/*-e2e.test.ts`, `oxlint-plugin-teamai/anti-slop/**`. The comment on line 8 says the vendored anti-slop tests run through `oxlint-plugin-teamai/anti-slop.test.ts`. That file exists (`oxlint-plugin-teamai/anti-slop.test.ts`).
- `globalSetup` (`vitest.config.ts:6`): `src/__tests__/helpers/assert-safe-tmpdir.ts`.
- `env` (`vitest.config.ts:10-19`): fixed values for `LC_ALL` (`C.UTF-8`), `TEAMAI_MODE` (`unattended`), `CLAUDE_CODE_SESSION_ID`, `TEAMAI_WORKFLOW_ATTEMPT`, `TEAMAI_LAUNCHED_BY`, `CI`, `BASH_ENV`, `T3CODE_THREAD_ID`, `PASEO_AGENT_ID`, `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `CURSOR_DATA_DIR`, `CURSOR_CONFIG_DIR`. Most are set to `seeded-by-vitest-config`, so the setup files can check that they are removed.
- `setupFiles` (`vitest.config.ts:24-28`): `teardown-writers.ts`, `isolate-home.ts`, `clear-agent-session-env.ts`, run in list order (`:30`, `sequence: { setupFiles: 'list' }`).
- Timeouts (`vitest.config.ts:33-34`): 15000 ms for tests and hooks.
- Retry (`vitest.config.ts:36`): `retry: process.env.CI ? 1 : 0`. This is the only process-env read in the file. The comment on line 35 says a failing case recovers once on CI.
- Coverage (`vitest.config.ts:37-43`): provider `v8`; reporters `cobertura` and `text`; output `coverage/`.
- Callers: `npx vitest run` (default), and `vitest.windows.config.ts:2` imports this file as `base`.

### 1.3 `vitest.e2e.config.ts` (46 lines)

- Include (`vitest.e2e.config.ts:5-9`): `src/__tests__/e2e/**/*.test.ts`, `src/__tests__/*-e2e.test.ts`, and `validation/*.test.ts`. No `validation/` directory exists at the repository root, so that glob matches nothing.
- Env (`vitest.e2e.config.ts:10-19`): the same values as `vitest.config.ts`.
- `setupFiles` (`vitest.e2e.config.ts:24-30`): `teardown-writers.ts`, `isolate-e2e-env.ts`, `clear-agent-session-env.ts`, `yield-between-tests.ts`, `record-retried-tests.ts`.
- `globalSetup` (`vitest.e2e.config.ts:35`): `assert-safe-tmpdir.ts`, `prepare-opencode-e2e.ts` (OpenCode installer, comment at line 33), and `retried-tests.ts` (prints the tests that passed only on retry, per the comment at line 34).
- Limits: `testTimeout` 60000 (`:36`), `hookTimeout` 30000 (`:37`), `fileParallelism: true` (`:40`), `maxWorkers: 4` (`:42`, the comment on line 41 cites the GitHub runner's 4 vCPUs), `retry: 1` (`:44`).
- Callers: `npm run test:e2e` (`package.json:47`), which runs `vitest run --config vitest.e2e.config.ts`. `pretest:e2e` builds first (`package.json:46`).

### 1.4 `vitest.windows.config.ts` (9 lines)

- Imports the base config (`vitest.windows.config.ts:2`) and `WINDOWS_TESTS` from `src/__tests__/helpers/windows-tests.ts` (`:3`).
- Overrides `include` with `[...WINDOWS_TESTS]` and `exclude: []` (`:7`). Everything else is inherited.
- Caller: `.github/workflows/ci.yml:302` runs `npx vitest run --config vitest.windows.config.ts` (the step comment at `ci.yml:298-300` names the list).

### 1.5 `package.json` scripts (lines 40-54)

| Script | Command | Line |
|---|---|---|
| `build` | `tsup` | `package.json:41` |
| `verify` | `node scripts/verify.mjs` | `package.json:42` |
| `verify:world` | `node scripts/verify.mjs world` | `package.json:43` |
| `dev` | `tsup --watch` | `package.json:44` |
| `test` | `vitest run` | `package.json:45` |
| `pretest:e2e` | runs `npm run build` before `test:e2e` | `package.json:46` |
| `test:e2e` | `vitest run --config vitest.e2e.config.ts` | `package.json:47` |
| `test:watch` | `vitest` | `package.json:48` |
| `test:coverage` | `vitest run --coverage` | `package.json:49` |
| `typecheck` | `tsc --noEmit && tsc -p oxlint-plugin-teamai` | `package.json:50` |
| `lint` | `oxlint --type-aware --deny-warnings --report-unused-disable-directives && node scripts/check-docs.mjs` | `package.json:51` |
| `release` | `standard-version` | `package.json:52` |
| `prepublishOnly` | `npm run build` | `package.json:53` |

- CI runs `npm run lint` (`.github/workflows/ci.yml:47`) and `npm run typecheck` (`.github/workflows/ci.yml:50`).
- `.oxlintrc.json` is the oxlint config (not in the index's scope). Notes on it are in section 4.1.

### 1.6 `.oxlintrc.json` (root oxlint config, read for the wiring)

- Loads the teamai plugin: `"jsPlugins": ["./oxlint-plugin-teamai/index.js"]` (`.oxlintrc.json:5`).
- Ignores the vendored anti-slop folders (`.oxlintrc.json:19-22`): `oxlint-plugin-teamai/anti-slop/rules/**`, `shared/**`, `vendor/**`. The comment says they are "Vendored unchanged from anti-slop, and linted there."
- Enables the `teamai/*` rules at `error`, for example `teamai/remove-delivered` (`.oxlintrc.json:93`), `teamai/attempt-result-writes` (`:95`), `teamai/signal-owner` (`:110`), and the anti-slop rules `teamai/no-array-filter-map` (`:160`), `teamai/no-module-mocking` (`:164`), `teamai/no-reflect-apply` (`:167`), `teamai/no-reflect-get` (`:168`), `teamai/no-unknown-returns` (`:172`), `teamai/require-readable-spacing` (`:176`). `.oxlintrc.json` enables 62 `teamai/*` rules at `error`. `index.js` registers 44 of them in its `rules` block, and the other 18 come from the anti-slop rules it spreads in (`oxlint-plugin-teamai/index.js:54`, `:103`).
- An override block for `src/__tests__/**`, `**/*.test.ts` and `oxlint-plugin-teamai/test/**` (`.oxlintrc.json:193-197`, `files` at `:197`) turns several anti-slop rules `off` (`:199`, `:203`, `:206`, `:207`, `:211`, `:215`). The comment at `:194-196` says the rules hold production code, since tests build partial values on purpose.
- An override at `.oxlintrc.json:186-192` sets `import/no-cycle` to error (`ignoreTypes: true`) for `src/**` and `packages/*/src/**`, excluding tests and `src/testing/` (`:189-191`).

## 2. Website (`website/`, separate from the CLI)

### 2.1 `website/build.mjs` (18 lines)

- Creates `use-cases/` in the source folder (`build.mjs:7`), removes `dist/` (`:9`), recreates `dist/use-cases/` (`:11`).
- Copies `index.html`, `styles.css`, `assets` and `use-cases` into `dist/` (`:13-15`). `use-cases/` is empty in the source tree (`find` showed no files there), so the copy yields an empty folder.
- Logs `Built website at <dist path>` (`:17`).
- Failure: any `fs` call throws and the script exits non-zero (no try/catch). Top-level `await` is used throughout.
- Caller: `website/package.json:7` (`"build": "node build.mjs"`). The CI workflow `.github/workflows/website.yml:25-26` runs `npm test` in `website/`, not `build`.

### 2.2 `website/package.json` (11 lines)

- Private ESM package named `teamai-website` (`website/package.json:2-4`), Node `>=20` (`:5`).
- Scripts: `build` runs `node build.mjs` (`:7`); `test` runs `node --test test.mjs` (`:8`). `test.mjs` is out of scope (excluded by the index).

### 2.3 `website/index.html` (67 lines)

- A single static landing page with `lang="en"` (`index.html:2`), a title `TeamAI — Make Every Team AI Native` (`:7`), and an icon `assets/logo.svg` (`:8`). It loads `styles.css` (`:9`). No script tags. The file has no JavaScript.
- Sections: a skip link to `#main` (`:12`); a header with nav links to `#how-it-works` and `#use-cases`, and an external link to `docs/guide/getting-started.md` on GitHub (`:13-19`); a hero with the install line `npm install -g teamai-cli` (`:33`); a three-step section `#how-it-works` (`:48-54`); a `#use-cases` section with a link to issue `1131` for contributions (`:56-58`); and a terminal block with `teamai init https://github.com/your-org/your-repo` (`:59-63`).
- External links all point to `github.com/Tencent/teamai-cli` (`:18`, `:20`, `:30`, `:44`, `:57`, `:59`, `:65`).

### 2.4 `website/styles.css` (123 lines; read to line 40)

- `:root` colour tokens (`styles.css:1`): `--ink`, `--muted`, `--paper`, `--line`, `--blue`. `color-scheme: dark` on the same line. There is no light-mode block.
- Layout: `.wrap` (`styles.css:8`) is `min(1100px, calc(100% - 80px))`, which leaves 40 px gutters at each side. There is no media query in lines 1-40. Lines 106-122 hold four media queries (Read `:104-123`): at 980 px the wrap is `calc(100% - 48px)` wide and the sync map and gaps shrink; at 800 px the steps and case layouts become one column (`:109-114`); at 650 px the wrap is `calc(100% - 32px)`, so the side gutter is 16 px (`:115-118`), and touch targets are 44 px tall (`:117`); at 360 px the tool grid becomes one column (`:119-122`). A reduced-motion query disables smooth scrolling and button transitions (`:123`). Lines 41-103 were read in the coverage pass 2. They are component rules with no media query. The one light island is `.cases-section`, which sets `color-scheme: light` and a light background (`:78`); its `.cases-layout` is two columns (`:79`).
- Header: `.site-header` height 80 px (`styles.css:11`). Hero grid background (`:19`).
## 3. scripts/ (top level)

### 3.1 Loader and wrappers

#### `scripts/typescript-loader.mjs` (28 lines)
- Node module hooks (`resolve`, `load`), registered by the wrappers with `register(...)` (for example `scripts/verify.mjs:3`, `scripts/check-docs.mjs:3`, `oxlint-plugin-teamai/index.js:52`).
- `resolve` (`typescript-loader.mjs:5-19`): a relative `.js` specifier from a `file:` parent is rewritten to the `.ts` file when that file exists (`:6-12`). A missing file (`ENOENT`) falls through to the default resolver (`:13-15`); any other error is rethrown (`:14`).
- `load` (`typescript-loader.mjs:21-27`): a `file:` URL ending in `.ts` is read and transpiled with esbuild `transform` to ESM for target `node20.19` with an inline sourcemap (`:24`). Other URLs use the default loader (`:22`).
- Imports `esbuild` (`:3`). It is declared in `devDependencies` as `^0.28.2` (`package.json:112`), and `overrides` pins the same range (`:98`).

#### `scripts/verify.mjs` (5 lines)
- Registers the loader (`verify.mjs:3`) and imports `verify/verify.ts` (`:5`). Top-level `await`, no try/catch. Errors surface from `verify.ts`.
- Callers: `package.json:42` (`verify`) and `package.json:43` (`verify:world`, which passes the verb `world`).

#### `scripts/agent-wait-budget.mjs` (8 lines)
- Registers the loader (`agent-wait-budget.mjs:3`), imports `main` from `agent-wait-budget.ts` (`:5`), and sets `process.exitCode = await main(process.argv.slice(2))` (`:7`).
- No try/catch. A thrown error from `main` becomes an unhandled rejection. A local Node run of the same shape prints the error stack and exits with code 1.
- Callers: CI workflow `.github/workflows/agent-wait-budget.yml` runs it on the main checkout at `:49`. If that run fails, the step writes `main could not be measured.` and still succeeds (`|| echo`).

#### `scripts/agent-context-budget.mjs` (6 lines)
- Registers the loader (`agent-context-budget.mjs:3`) and imports `agent-context-budget.ts` (`:5`). The `.ts` file runs its top-level code on import (`agent-context-budget.ts:206-217`).
- Callers: `.github/workflows/agent-context-budget.yml:51-52` (main's budget, then `--compare`).

#### `scripts/update-model-prices.mjs` (6 lines)
- Registers the loader (`update-model-prices.mjs:3`) and imports `update-model-prices.ts` (`:5`).
- Callers: `.github/workflows/model-prices.yml:55` runs it.

#### `scripts/check-docs.mjs` (5 lines)
- Registers the loader (`check-docs.mjs:3`) and imports `check-docs.ts` (`:5`).
- Callers: `package.json:51` (the `lint` script runs `node scripts/check-docs.mjs`), `oxlint-plugin-teamai/rules/tool-facts.js:35` (its message tells the reader to run it with `--write`), and `scripts/check-docs.ts` itself.

### 3.2 Documentation check runner

#### `scripts/check-docs.ts` (55 lines)
- Arguments (`check-docs.ts:14-23`): `--write`, and `--only=<check>` for one of ten check names (`CHECKS`, `:11`). Any other argument throws `USAGE` (`:22`), a plain `Error`, which exits non-zero through the loader.
- Generated files (`check-docs.ts:27-33`), compared or written:
  - `COMMANDS_REFERENCE_PATH` from `commands-reference.ts` (rendered with `renderCommandsReference(program)`, `:28`).
  - `TOOL_SUPPORT_PAGES.en` and `TOOL_SUPPORT_PAGES['zh-CN']` (rendered by `renderToolSupportPage`, `:29-30`).
  - `oxlint-plugin-teamai/tool-ids.generated.json`, the JSON array `TOOL_ORDER` from `src/tool-registry.ts` (`:32`; import at `:8`). This is the file the `teamai/tool-facts` and `teamai/shipped-tool-ids` rules read. The source comment at `:31` gives the reason: the lint plugin is plain JavaScript and cannot import the registry.
- Write mode (`:39-42`): `--write` creates the directory and writes each file.
- Check mode (`:43-46`): a file that is missing or differs from the rendered text (compared with `readMarkdown`) prints `Generated documentation is stale: <file>. Run node scripts/check-docs.mjs --write.` (`:44`) and sets `process.exitCode = 1` (`:45`).
- Then the checks (`:49-52`): `setSilent(true)` from `@teamai/shared/log` (`:3`, `:49`), and each check is loaded by dynamic `import('./doc-checks/<name>.js')` (`:52`), in the order of `CHECKS`, or only the one `--only` names. Each check module reports through `check()` in `doc-check.ts`.
- Success: prints `Documentation checks passed.` when `process.exitCode` is unset (`:54`).
- Callers: the `lint` script (`package.json:51`). CI runs `npm run lint` (`.github/workflows/ci.yml:47`).

#### `scripts/doc-check.ts` (13 lines)
- Export `check(name, run, cleanup?)` (`doc-check.ts:2`): awaits `run()` (`:4`). On error it prints `Documentation check failed: <name>` and the error message to stderr (`:6-7`), and sets `process.exitCode = 1` (`:8`). `cleanup` runs in `finally` (`:10`).
- Callers: the doc-check modules import it, for example `scripts/doc-checks/driver-can.ts:2`, `glossary-terms.ts:1`, `lint-rules-readme.ts:3`, `double-encoded-utf8.ts:3` and `team-wiki-codebase-skill.ts:3`.

#### `scripts/doc-checks/read-markdown.ts` (7 lines)
- Export `readMarkdown(file)` (`read-markdown.ts:4`): reads UTF-8 with `readFileSync` and replaces each `\r\n` with `\n` (`:5`). Its comment says this keeps comparisons independent of Git checkout line endings (`:3`).
- Used by `check-docs.ts:3` and `check-docs.ts:43`.

### 3.3 Verify harness (CLI entry)

#### `scripts/verify/verify.ts` (199 lines)
- Verbs (dispatch in `main`, `verify.ts:89-192`): `world` (`:91-97`, calls `createWorld()`, prints the world directory and build to stderr and the run id to stdout); `doctor [run] [--drivers]` (`:99-110`); `origin <run>` (`:112-117`); `member <run> <name> [flags]` (`:119-127`); `teamai` and `sh` (`:129-141`, both through `runOn`, `--pass` keys checked with `passedKeys`, `:133-135`); `ledger <run>` (`:144-145`); `cleanup <run>|--all` (`:146-155`); `reap` (`:157-161`, delegates to `reap.ts`); `dir <run>|--all` (`:163-179`); `help`, `--help` or no verb (`:181-186`).
- Unknown verb: prints `Unknown verb <verb>.` and the help, exit 1 (`:187-190`).
- Exit: `process.exitCode = await main()` (`:195`). Any thrown error prints its message and sets exit 1 (`:196-199`).
- Environment: no env variables are read here. `process.env` is passed to `passedKeys` (`:133`) and to `runOn` through the `pass` option.
- `cleanup` (`verify.ts:40-87`): refuses and returns false when `planCleanup` says `refuse` (`:43-47`, messages `Not cleaning <run>: ...`). Prints each unobserved item (`:49`). Removes each planned leftover, refusing on a failed removal (`:51-61`). Removes the harness containers from `removeMachines` (`:63-71`). Deletes everything in the world directory except `world.json`, `logs`, `observed.jsonl` and `LEDGER-<n>.md` (`:73-78`). Removes TMPDIR directories outside the world (`:81`). Stamps `cleanedAt` with `updateWorld` (`:83`). The comment at `:36-38` says cleanup never signals a process or closes a place.
- `doctor` (`verify.ts:13-33`): prints `ok`/`warn` lines for node, git and each `TOOL_COMMANDS` entry (`:16-25`, `probeHostCommand` from `./doctor.js` at `:14`). For a run, it compares the world's build commit with `HEAD` (`:28-32`).
- Verb `ledger` exits 0 only when `runLedger(...).leaks === 0` (`:145`).
- Callers: `scripts/verify.mjs:5`; `package.json:42-43`. The verify help text in `scripts/verify/help.ts` lists the same verbs.

### 3.4 Agent wait budget

#### `scripts/agent-wait-budget.ts` (890 lines; header, `main`, `measureOrFail`, the measuring, counting and comparing functions read in passes 2 and 3; `measureAgentWait` from line 600 and `cleanupWorld`, `checkInvariants` not read)
- Purpose (`:1-16`): counts the processes a hook or pull makes an agent wait on, and the files it writes, in a verify world, first run and second. The header says the budget is the counts, not elapsed time (`:2-5`).
- Usage in the header (`:7-10`): no argument prints the budget as JSON and exits 1 on a broken invariant; `--compare <main.json> [<head.json>]` prints a Markdown report; `--keep` keeps the world for debugging.
- Constants: `PRELOAD` (`:25`, `scripts/agent-wait-preload.cjs`); `FAKE_CLAUDE_VERSION = '2.1.322'` (`:28`); `NOT_MEASURED` (`:30`), the list of cases the budget does not cover (Windows, other tools, user scope, self mode, HTTP mode, and so on).
- Measure (`measure`, `:389-443`): runs each command or hook through `<world>/bin/run` with `GIT_TRACE2_EVENT`, `GIT_TRACE2_ENV_VARS`, `AGENT_WAIT_NODE_LOG` and `NODE_OPTIONS=--require <preload>` set (`:400-407`).
- Counts (`:68-72`): `gitWaited`, `gitAfter`, `nodeWaited`, `nodeAfter`, `ghWaited`, `ghAfter`, `otherWaited`, `otherAfter`, `filesWritten`, `fsWaited`, `fsAfter`.
- Remote git subcommands (`REMOTE_GIT`, `:214`): `fetch`, `pull`, `push`, `ls-remote`, `clone`. An `npm` spawn is added to the remote set (`:457`).
- Invariant checks (`checkInvariants`, `:705`): a waited git started from Node is a failure (`:753`); SessionStart must call `gh` exactly once (`:757-760`); a git that reaches the project's remote is a failure (`:770`). Failures are printed as `Agent wait invariant broken: <failure>` (`main`, `:875`).
- Scenario (`measureAgentWait`, `:508`): creates a world, seeds a team repo, runs `teamai init` with the git provider and the Claude agent (`:541-551`), writes a fake `claude` (`writeFakeClaude`, `:346-348`), and deletes its worktrees and branches at the end (`:676-677`). The fake `claude` answers only `--version` (comment at `:345`).
- Time stamps: `stampFetch` writes `lastFetch` into `<home>/.teamai/projects/<slug>/last-fetch.json` (`:326-332`), and `pinUpdateCheck` writes `lastUpdateCheck` and `availableUpdate` into `<home>/.teamai/state.json` (`:339-342`). These keep the second run from fetching again.
- `main` (`:853-872`):
  - `--compare` without a base file throws `--compare needs the JSON file a run on main wrote.` (`:857`).
  - With a head file, it reads that budget and uses its stored failures (`:859`). Otherwise it measures this checkout (`measureOrFail(false)`).
  - Prints the Markdown report to stdout (`:861`), prints `Agent wait grew: ...` to stderr when a row grew (`:863`), and returns the failure code (`:865`).
  - Without `--compare`, prints the JSON budget and returns `reportFailures` (`:868-871`).
- `reportFailures` (`:874-878`): returns 1 when there are failures, otherwise 0.
- `measureOrFail` (`:881-890`): sends stdout to stderr while measuring, then restores it.
- `measure` (`scripts/agent-wait-budget.ts:389-485`, read in pass 3) takes a `failures` array and adds a row failure when settings.json has no teamai entry for the hook (`:399`). Each command runs through `<world>/bin/run env … sh -c` with the instruments (`:400-407`). `waitedMs` counts only commands that are waited on (`:410`). A command that fails to start, exits non-zero or is signalled adds a failure (`:413-416`). An `onReturn` failure is added (`:419-421`). `waitForBackground` runs before counting, and a timeout throws (`:423`). Git processes are read from trace2 and filtered so the scenario's own command is not counted (`:425-433`). Nodes, spawns, `gh` lines and `[hook-dispatch]` debug lines are read (`:435-439`). Files written are the world snapshot diff, minus debug.log and git's own files (`:440-441`), written to `files-written.txt` (`:442`). The `remote` set takes fetch-like subcommands, `npm` spawns and any `gh` line (`:453-459`).
- `waitForBackground(files, logs)` (`:219-240`): polls up to 60 s, stops when no recorded pid is alive and the logs have not grown for three polls (`:232-235`).
- `gitProcesses(file)` (`:174-198`): reads trace2 events, skips any sid with a `/` (a git started by git, `:180`), and reads argv, params (`AGENT_WAIT_SIDE`, `AGENT_WAIT_FROM`) and worktree per sid.
- `subcommand(argv)` (`:202-212`): skips global options with values (`GLOBAL_OPTIONS_WITH_VALUE`, `:200`), and returns the first non-flag word, `--version`, or `(none)`.
- `fileSystemCalls(records)` (`:131-138`): sums each Node process's `fs` call counts by side. `otherProcesses(records)` (`:144-163`): counts spawns that are not git, gh or Node, by side and by name. A detached spawn is `after` (`:155`). Names come from `processName` (`:119-128`).
- `measureAgentWait(options)` (`:508-695`): the scenario's first lines (`:508-525`) create the scratch folder and the worktrees, and write the fake claude. The team repo is seeded with a skill, a rule and a members manifest (`:542-546`). The project gets a GitHub origin so that a hint which asks gh is measured (`:548`). The rows (`:569-600`) are pull, pull of a new team commit, SessionStart, SessionStart with a stale fetch, UserPromptSubmit, PostToolUse Read and TodoWrite, Stop, and PostToolUse outside any scope. The rest of this function (after `:600`) was not read.
- `compareAgentWait(head, base)` (`:795-849`): a row whose waited count grew is listed in `grew` (`:811`). The table shows main / this PR per row and column, and the ms column is not compared (`:839`). With no change it says "What the agent waits on did not change." (`:831`). `signed` and `key` are at `:788-793`.
- Callers: `scripts/agent-wait-budget.mjs:5-7`, and `.github/workflows/agent-wait-budget.yml:55-57`, which runs the budget on the PR head and compares it with main.

#### `scripts/agent-wait-preload.cjs` (90 lines)
- A Node `--require` preload (`NODE_OPTIONS=--require ...` set at `agent-wait-budget.ts:400`).
- Guard (`agent-wait-preload.cjs:6-8`): active only when `AGENT_WAIT_NODE_LOG` is set and the process is the main thread.
- Reads `AGENT_WAIT_SIDE` and sets `AGENT_WAIT_FROM=node` (`:22`). `--bg-only` in argv makes the side `after` (`:21`).
- Deletes `GIT_TRACE2_PARENT_SID` (`:24`) so teamai's git under a git hook is not counted as git's own.
- Writes JSONL records to `AGENT_WAIT_NODE_LOG` (`write`, `:13-19`, errors swallowed by a comment-marked empty catch, `:16-18`):
  - `start` with pid, argv and side (`:25`).
  - `spawn` for `ChildProcess.prototype.spawn` (`:28-41`, with `detached` rewriting `AGENT_WAIT_SIDE` to `after` in `envPairs`, `:33-35`), and for `spawnSync`, `execFileSync`, `execSync` (`:44-53`).
  - A `fs` count (`:56-80`): calls to `FS_CALLS` names (`:57`), wrapped on `fs`, `fs.promises` and the sync forms. It writes `{ev:'fs', calls}` on process exit (`:80`).
  - A `spawn` record for `ps` when `teamai:process-read` reports `spawned === false` (`:87-89`).

### 3.5 Model prices and one-time helpers

#### `scripts/update-model-prices.ts` (57 lines)
- Network reads (`update-model-prices.ts`): the latest commit that changed `model_prices_and_context_window.json` from `https://api.github.com/repos/BerriAI/litellm/commits?path=...&per_page=1` (`:19`), then that file at the commit's SHA from `raw.githubusercontent.com` (`:34`).
- Header (`:1-8`): regenerates `src/token-usage/model-prices.json` (`:18`) from the latest LiteLLM commit that changed prices. Usage: `node scripts/update-model-prices.mjs [--summary <file>]`.
- Environment: `GITHUB_TOKEN`, sent as a bearer token when set (`:25`). User agent `teamai-cli-model-prices` (`:23`).
- Writes: the target JSON, only when `models` differ from the file (`:44`, `:46`, via `formatCatalog`). A `--summary <file>` argument writes the change summary (`:49-51`).
- Failures: a non-2xx response throws `GET <url> failed: HTTP <status>` (`:28`). An empty commit list fails `LatestCommit.parse` (`:20`, `.min(1)`). `parseCatalog` on the current file (`:41`) throws on a schema mismatch (no try/catch). The top-level `await` makes any throw an unhandled rejection; the script sets no exit code of its own.
- Prints one of two lines (`:53-55`): `Wrote N models (<version>)...` or `Kept <file> (<version>): no price changed ...`. Then the first line of the summary (`:57`).
- Callers: `scripts/update-model-prices.mjs:5` (the wrapper), and `.github/workflows/model-prices.yml:55`.

#### `scripts/backfill-contributors.ts` (84 lines)
- Standalone script run with `npx tsx` (shebang at line 1, usage at `:6-10`). Its header says it is one-time (`:3`).
- Input: `process.argv[2]`, the team repo path (`:16`). Exits 1 with a usage line when missing (`:18-21`), and when `<repo>/skills` does not exist (`:25-28`).
- For each skill directory without a `CONTRIBUTORS` file (`:36-47`), runs `git log --format='%an' -- 'skills/<name>/'` in the repo (`:52-55`). The directory name is put into the shell string as written (`:53`).
- Writes `CONTRIBUTORS` with the unique author names, earliest first (`:63-76`).
- Failures: an empty history skips the skill (`:57-61`). An exception from `execSync` or the write prints `error <name>: <message>` and continues (`:79-81`). The script exits 0 even after such errors (no exit code set after the loop, `:84`).
- Callers: none. A grep of `scripts/`, `src/`, `oxlint-plugin-teamai/`, `docs/`, `.github/` and `package.json` finds the name only in the file itself.

#### `scripts/command-table.ts` (15 lines)
- `loadCommandTable()` (`command-table.ts:2-14`) sets `TEAMAI_COMMAND_TABLE_ONLY=1` (`:4`), imports `program` from `src/index.js` (`:7`), and restores the previous value in `finally` (`:10-13`), deleting the variable when it was unset before.
- Callers: `scripts/check-docs.ts:4` and `scripts/commands-reference.ts` (not grepped; the check-docs caller is the one verified).

#### `scripts/commands-reference.ts` (93 lines)
- `COMMANDS_REFERENCE_PATH = 'skill-data/core/references/commands.md'` (`commands-reference.ts:17`), the generated page.
- `renderCommandsReference(program)` (`:78-92`) writes a header (`:19-28`), a `## Global options` section (`:81-85`), and one `## <name>` section per visible top-level command (`:87-89`).
- Hidden commands and the implicit `help` entry are left out (`visibleSubcommands`, `:47-49`). Hidden options are shown with `(hidden)` (`renderOption`, `:30-35`). `--help` is not listed (`visibleOptions`, `:37-40`).
- Usage line: `teamai <path> <args>`, where a required argument is `<name>` and an optional one is `[name]`, and a variadic argument ends in `...` (`renderCommand`, `:51-64`).
- Header text (`:19-28`) says the file is generated and must be regenerated with `node scripts/check-docs.mjs --write`.
- Callers: `scripts/check-docs.ts:7` and `:28`.

#### `scripts/glossary-avoid.ts` (71 lines)
- `GLOSSARY_PATH = 'docs/dev/glossary.md'` (`glossary-avoid.ts:4`).
- `avoidSpellings(root)` (`:7-18`) reads each `_Avoid_:` line in the glossary and collects every quoted spelling (regex `"([^"]+)"` at `:14`), sorted.
- `proseFiles(root)` (`:20-42`) lists `.md`, `.yml` and `.yaml` files under `docs`, `skill-data`, `skills`, `agents`, `rules`, `hooks`, `workflows`, `scorers` (`:35`), the root `README*.md` and `AGENTS.md` (`:37`), and `.github/CONTRIBUTING.md` (`:39`). The glossary itself is skipped (`:30`).
- `prose(text)` (`:45-51`) drops fenced code, inline code, HTML tags and link targets before matching.
- `findAvoidSpellings(root)` (`:58-70`) builds one case-insensitive pattern per spelling (`:62-64`; a word boundary is added where the spelling starts or ends with an ASCII letter or digit, and spaces match `[\s-]+`), and returns each file with a non-zero count.
- Callers: `scripts/doc-checks/glossary-terms.ts:4` (the doc check, which fails on any hit). The check fails with `<file> uses "<spelling>" <count> times.`, then tells the author to use the term that the glossary gives instead.

### 3.6 Documentation check modules (`scripts/doc-checks/`)

Each module runs its checks at import, through `check(name, run)` from `scripts/doc-check.ts`, and is imported by `scripts/check-docs.ts:52`. A failed check sets `process.exitCode = 1` (`doc-check.ts:8`).

#### `driver-can.ts` (30 lines)
- Reads `src/workflow/requirements.ts` and matches `export type DriverCan = Omit<Can, ...> & {...};` (regex `:11`). Throws with a message when that shape is not found (`:17`).
- Collects the keys added by the type literal, minus those in `Omit` (`addedKeys`, `:15-22`).
- Reads `docs/dev/workflow-engine.md` and requires exactly one sentence `The engine-only DriverCan keys are ...` (`:12`, `:25-26`), and compares its backquoted keys with the added keys (`:27-29`).
- Failure messages: `:17` (shape changed), `:26` (sentence count), `:29` (keys differ).

#### `glossary-terms.ts` (10 lines)
- Calls `findAvoidSpellings(process.cwd())` from `scripts/glossary-avoid.ts` (`:2`, `:5`). Throws with each `<file> uses "<spelling>" N times.` and the hint `Use the term docs/dev/glossary.md gives instead ...` (`:8`).

#### `lint-rules-readme.ts` (44 lines)
- Reads `oxlint-plugin-teamai/index.js` and the `rules: {...}` block by regex (`:11`), each entry by `RULE_ENTRY` (`:12`), skipping the `...antiSlopRules` line (`:15`, `:23`). Throws when a line does not match (`:25`).
- Reads `oxlint-plugin-teamai/README.md` rows matching `` | `teamai/<name>` | `` (`ROW`, `:16`).
- Fails with `no row: ...` (`:40`) for a registered rule without a row, and `no rule: ...` (`:41`) for a row without a registered rule.
- Callers: `scripts/check-docs.ts:11` (in `CHECKS`).

#### `double-encoded-utf8.ts` (36 lines)
- Pattern (`:8`): Latin-1 lead bytes followed by continuation characters, the signature of UTF-8 encoded twice.
- Scope: every file under `docs/` and `skill-data/` (`ROOTS`, `:11`), except image extensions (`BINARY`, `:12`; `filesUnder` `:14-24`).
- Failure: no file found throws (`:30`). Any matching line throws, listing `<file>:<line>` (`:32-35`).

#### `team-wiki-codebase-skill.ts` (67 lines)
- Checks the packaged skill files under `skill-data/wiki/` (`SKILL_DIR`, `:8`): `SKILL.md`, `references/overview.md`, `references/phases/phase0-init.md`, `references/methodology/phase0-collection.md` (`SKILL_FILES`, `:10-15`).
- Checks (each `check(...)`): the files exist (`:28-32`); Phase 0 files mention `teamai import --dir` (`:34-39`); no file mentions `codebase --extract` (`:41-45`); `SKILL.md` mentions `` `teamai codebase --deep-enrich --project <slug>` `` (`:47-50`); no file mentions `GRAPH-CAPABILITIES.md` (`:52-57`); no file mentions the five forbidden required commands (`FORBIDDEN_REQUIRED_COMMANDS`, `:20-26`, `:59-67`).
- Failure: `assert` throws, which `check` reports.

#### `anchors.ts` (148 lines; read in full in pass 3)
- Not a `check()`: the file runs at import. `files` (`:90-94`) are the `README*.md` files at the root, then every `.md` under `docs/` and `skill-data/`. `readDocument` (`:54-88`) collects the heading slugs (`slug`, `:38-42`, with `-N` suffixes for repeats, `:60-66`), explicit `id` or `name` anchors in raw `<a>` HTML (`:67-77`, entities decoded by `decodeEntities`, `:44-52`), link definitions, and links (`:78-84`). Each link with a `#fragment` to a `.md` file that exists (`:114-130`) must match a heading or an explicit anchor of that file (`:141-146`). A failure prints `<file>:<line> links <url>, which has no heading for it.` and sets `process.exitCode = 1` (`:143-145`). Links that are external, protocol-relative, contain `{`, or have no fragment are skipped (`:114`, `:118`). Paths and fragments are URI-decoded, and an invalid encoding is kept as written (`:122-139`).

#### `readme-matrix.ts` (137 lines; read in full in pass 3)
- `COLUMNS` (`:22-37`, 14 columns). `LABELS` maps each README row label to a tool id (`:42-64`). `UNLISTED` tools are `claude-internal`, `codex-internal`, `tclaude` and `tcodex` (`:67`). `rows(file)` parses each `<tr><td>label</td>…` row and asserts 14 `align="center"` cells (`:69-80`). `decided(support)` maps a descriptor's mark to `✓`, `—`, or undefined for `?` (`:87-93`).
- Checks: the README lists every tool except the unlisted ones (`:97-103`). Every other `README*.md` has the same rows as `README.md` (`:105-109`). For each row, the descriptor decides: the `rules` cell is `✓¹` for an inline user rule channel (`:118`). `culture` is `✓` when a user or project block exists (`:119`). `models` is `✓` for a model-capable agent (`:120`). `hooks` is `✓` when the user hooks and a SessionStart team hook exist (`:122-125`). `usage` follows `features.stats` when decided (`:126-128`). `workflows` equals `skills` (`:130`). `scorers` is `✓`, `✓³` for a session judge without a session reader, else `—` (`:131-133`). `benchmarks` is `✓` for a launch tool (`:135`).

#### `skill-commands-exist.ts` (154 lines; read in full in pass 3)
- `collectInvocations()` (`:33-67`): reads every `.md` under `skill-data/` and the deployed stub, skips the front matter (`:43-47`), and takes each backtick span or bare line that starts with `teamai` (`:51-53`). A span counts only when the token after `teamai` looks like a command name or a flag (`:60`).
- `resolveCommand(program, tokens)` (`:70-83`) walks the commander subcommand chain. `knownFlags` (`:85-95`) adds `--help`/`-h` and the command's and program's own options.
- `validate(program, invocations)` (`:97-147`): a first word that is not a known command is an unknown command (`:108-110`). A group with subcommands and no arguments rejects an unknown word, unless it is a placeholder (`:113-127`). After `--`, words belong to another command and are skipped (`:131`). Each remaining flag must be known to the resolved command (`:133-143`).
- The check (`:149-154`) loads `loadCommandTable()` and asserts no problems.

#### `skill-content.ts` (181 lines; read in full in pass 3)
- Checks (each a `check()`): every servable skill's `SKILL.md` has `name: <directory>` and no `allowed-tools:` line (`:13-27`). The deployed stub declares `name: teamai` and pre-approves only the read-only skill calls (`:29-37`). The stub's description is at most 1024 characters (`:96-102`).
- `{SKILL_DIR}` and `$(teamai skill path …)` must be quoted in each command line of each skill's Markdown and references (`:39-76`). No CJK or fullwidth character may appear under `skills/` or `skill-data/` (`:78-94`).
- Pre-approved patterns (`:104-127`) must equal `Bash(<invocation> <call>:*)` for the read-only calls `skill`, `list workflows`, `workflow start --describe`, `workflow next`, `workflow report` and `workflow respond`. None of the `start` literals may begin with those patterns.
- The workflow guide (`skill-data/workflow/SKILL.md`) must include the describe literal (`:129-132`). Its "run it, except for" rule must name every `CONFIRMABLE_REFUSALS` code (`:134-140`).
- `documentedRows()` (`:149-170`) reads the `## The skill driver` table in `docs/dev/workflow-engine.md` and must match `TRANSITIONS` cell by cell (`:172-181`).

#### `workflow-docs-examples.ts` (972 lines; read in full in the coverage pass 2)
- **Pages.** `ROOT` is `process.cwd()` (`:39`). `docPages(dir, name)` lists `docs/<dir>` recursively (`:42-48`). `PAGES` takes `workflow*.md` guide pages (`:52`), `SCORER_PAGES` `scorers*.md` (`:53`), `BENCHMARK_PAGES` `benchmarks*.md` (`:54`). `OTHER_PAGES` is every other guide page and `designs/` note, minus the first two lists (`:57`).
- **Temp team repo.** `teamRepo()` (`:177-195`) makes a directory under `os.tmpdir()` with the prefix `teamai-workflow-docs-` (`:178`) and records it for cleanup (`:179`). It writes `knowledge/manifest/roles.yaml` with the roles `review` and `spec` (`:183-184`). It returns a self-mode config with username `tester` and usage reporting off (`:186-194`). `cleanup` removes every recorded directory with `rmSync` (`:243-245`).
- **Writes into that repo.** `writeExamples` writes each single-file example (`:232`) and each `prompts/` file (`:234-236`). `folderFailures` (`:105-122`) writes `WORKFLOW.yaml` and each prompt file (`:109`, `:113`), then runs `syncScorersThenWorkflows(config, { dryRun: true })` and returns the invalid and unrunnable entries as failure lines (`:116-121`). Scorer examples are written from `SCORER_PAGES` (`:373-376`).
- **Runs.** `startExample` (`:279-292`) writes the examples, runs `syncScorersThenWorkflows`, and calls `startRun`. An error envelope throws `<page>: <message>` (`:289`). `driveExample` (`:295-317`) leases steps with `scriptDriver` and reports each attempt as `success` or `failed`, for at most 50 turns (`:302`). A run that still holds a lease after 50 turns throws (`:316`).
- **Drivers.** `driver` is kind `local` (`:197`), and `scriptDriver` is kind `script` (`:250`).
- **Shipped runtimes.** `shippedRuntimes` (`:767-771`) reads `bin` from `package.json` and returns `tools`, `local`, and each `teamai-runtime-<name>`. A shipped runtime with no entry in `RUNTIME_OPTIONS` fails the check (`:775-779`). `RUNTIME_OPTIONS` covers `local`, `tools`, `fleet`, `sandbox`, `t3` and `paseo` (`:750-758`). `GUIDE_RUNTIMES` (`:764`) lists the example-only names `toy`, `threads`, `my-app` and `my-sandbox`.
- **Shipped definitions.** A block whose first line is `drivers/<name>.yaml` is checked as a driver definition (`DEFINITION_FILE`, `:745`; `definitionProblem` from `:787`). Every `drivers/*.yaml` must parse (`:880-887`). A guide block whose heading names a shipped definition must equal that file word for word (`:889-897`). A name with no shipped file fails (`:896`).
- **Checks, in file order.** Each `check(name, run, cleanup)` (from `scripts/doc-check.ts`) runs at import. `cleanup` removes every temp team repo made under `teamai-workflow-docs-` (`dirs`, `:175`, `:243-245`). The English and Chinese page sets are asserted (`:319-346`).
- **Pages pass pull** (`:348-404`, each page of `PAGES`, `SCORER_PAGES` and `OTHER_PAGES`). `writeExamples` (`:203-241`) writes each complete single-file example as `workflows/<name>.yaml`, or `workflows/docs-<page>-<line>.yaml` when it names none (`:227`), and each `prompts/` file (`:234-237`). Two examples with the same file fail (`:230`). A folder example (`exampleFolder`, `:97-99`) goes to `folderFailures` (`:105-122`), which dry-runs pull. A `✖ [workflows] …` line the page shows is an allowed diagnostic (`:360-364`). Any other invalid entry, unknown scorer (`:381-382`), unrunnable file, or shown line that no example produces is a failure (`:381-399`). A page with no complete workflow and no shown diagnostic must have no failure (`:367-370`).
- **Start lines** (`startsOf`, `:136-162`): each `teamai workflow start <name> … --inputs '<json>'` (`:141`) is a start. A `--inputs` on any other line fails, unless the line holds `${{` (`:150-159`). The checks at `:406-437` require the `fan-publish` and `fix` starts, and that `fix` (`DECLARED_IN_PROSE`, `:125`) is declared in prose. Its `inputs: {…}` is written from its paragraph (`:451-462`). Each start's JSON must parse and `startRun` must succeed, and the first `leaseNext` must lease a step, offering every workspace mode and a role (`:439-504`).
- **Advanced page** (`ADVANCED`, `:247`; checks `:506-589`): the `next` table's three rows must equal what `leaseNext` answers (`:512-539`). The second `e2e` lease of `loop-implement-task` must match, with the `e2e` step failing its first pass (`:551-561`). The `fan-build` `for_each` results must match the `explain` prompt, in item order (`:567-588`).
- **Driving** (`driveExample`, `:295-317`) leases with `scriptDriver` (`:250`), reports each attempt as `success` or `failed`, and throws after 50 reports that still lease (`:302`, `:316`).
- **CI and links** (`:591-638`): each GitHub Actions job of a workflow or benchmark page names `runs-on` (`:591-603`). The recipe commands match in both languages (`:605-622`). Each relative `.md` link resolves (`:624-638`).
- **Scorer pages** (`:640-669`): each scorer file passes a dry-run `syncScorerDefinitions`, and the cached count equals the files not named like a default scorer (`:665`).
- **Benchmark pages** (`:697-742`): each YAML block parses. The page shows one suite file (`SUITE_FILES`, `:672`), and each task sits in `<suite dir>/tasks` (`:705-713`). `parseSuite` reports no diagnostic or warning (`:715-719`). The GitLab job runs the same `npx teamai-cli` commands as the GitHub job (`:722-726`), and files and commands match across languages (`:729-742`).
- **Runtimes** (`:744-779`): `RUNTIME_OPTIONS` (`:750-758`) covers `local`, `tools`, `fleet`, `sandbox`, `t3` and `paseo`. A shipped runtime without an entry fails closed (`:775-779`).
- **Definitions** (`definitionProblem`, `:787-818`; `runtimeOptionsProblem`, `:821-831`): a block whose first line names `drivers/<name>.yaml`, or that lists `runtimes` and no `steps`, is parsed with `parseDriverDefinition` (`:796-798`). Shadowed fleet entries (`:799-801`) and options nested through another runtime (`:805-807`) are checked. A sandbox entry goes to `sandboxEntryProblem` (`:811`), and each other runtime to `runtimeOptionsProblem` (`:824-830`). A runtime name that is neither shipped nor in `GUIDE_RUNTIMES` (`:764`) fails (`:824`).
- **Sandbox profiles** (`PROFILE_FILE`, `:834`; `shippedProfile`, `:837-841`; `profileProblem`, `:844-854`; `sandboxEntryProblem`, `:860-873`): a profile block is checked with `parseSandboxOptions` (`:851`). An entry names a profile: the last one the page showed under that name, else the one teamai ships as `sandboxes/<name>.yaml` or `teamai-<name>.yaml` (`:867`). An inline sandbox option fails (`:866`).
- **Shipped definitions** (`:876-904`): `SHIPPED_DEFINITION` (`:876`) matches the heading of a block that names a shipped file. On English pages the block must equal the file after trimming (`:898`). On `zh-CN` pages the YAML must parse to the same value (`isDeepStrictEqual`, `:898`).
- **Ids** (`:935-972`): `SHOWN_RUN_OR_ATTEMPT_ID` (`:940`) matches a run or attempt id a page shows, either in a `teamai-<owner>-<run>-<attempt>` handle or as a bare hex id of 8 or more characters with a digit. Each must parse with `RunIdSchema` or `AttemptIdSchema` (`:955`). The check fails when it matched nothing (`:970`).

#### `read-markdown.ts` (7 lines)
- See 3.2 above.

### 3.7 Other top-level tooling

#### `scripts/tool-support.ts` (293 lines; read by grep only)
- Exports `TOOL_SUPPORT_PAGES` and `renderToolSupportPage` (index, `scripts/tool-support.ts:17`). `renderToolSupportPage` (`:241`) reads the language's text and builds one row per tool from `DEFAULT_TOOL_PATHS` and each tool's descriptor (`:244`).
- Callers: `scripts/check-docs.ts:6` (import), `:29-30` (render for `en` and `zh-CN`). `scripts/doc-checks/readme-matrix.ts` and `scripts/doc-checks/skill-content.ts` were not grepped for this import.

#### `scripts/model-prices.ts` (215 lines)
- `LITELLM_FILE = 'model_prices_and_context_window.json'` (`model-prices.ts:13`).
- `perMillion` (`:19-21`) converts USD per token to USD per million tokens, rounded to 12 significant digits.
- `readRates(entry, suffix)` (`:24-44`): input and output are required (`:28`). Cache rates fall back to the input rate when absent (`:29-39`). `cacheWrite1h` is read only when present (`:41`).
- `readTiered` (`:46-61`) reads tiers `input_cost_per_token_above_<N>k_tokens<suffix>` and sorts by token count.
- `readModel` (`:79-100`) keeps only `chat` and `responses` modes (`ChatMode`, `:14`, `:80`) and drops a model whose standard input and output are both zero (`:84`). `fast` comes from `provider_specific_entry.fast` (`:85-89`) or the `_priority` suffix. `flex` comes from `_flex` (`:91`).
- `consensus(own, resold)` (`:107-122`): the model's own listing wins. Otherwise the most common standard rates win, and a tie leaves the model unpriced (`:119`).
- Exports: `catalogFromLiteLlm(document, source)` (`:125-156`), which throws `<file> is not a JSON object` (`:126`), and sets `version` to `litellm-<date>-<sha7>` (`:152`) and `source` to a GitHub blob URL (`:153`); `parseCatalog(json)` (`:168-170`), a zod parse that throws on any other shape; `formatCatalog(catalog)` (`:173-177`), one model per line; `describeCatalogChange(before, after)` (`:182-215`), a Markdown table of added, removed and repriced models, which says `Model prices unchanged at <version>.` when nothing differs (`:204`).
- Callers: `scripts/update-model-prices.ts:15`. Its only other importer is the test `scripts/model-prices.test.ts`. `src/token-usage/pricing.ts` reads the generated JSON, not this module.

#### `scripts/mock-teamai-server.mjs` (123 lines; read in full in the coverage pass 2)
- A standalone local mock of the teamai HTTP backend: `server.listen` at top level (`mock-teamai-server.mjs:119`). Routes are read (`:58-101`, Read verified). `GET /download?slug=` returns a zip built by `buildSkillZip(slug)` with `application/zip`, default slug `skill` (`:64-70`), and it needs no auth. Every other route requires `Authorization: Bearer <API_KEY>`, or it answers 401 `unauthorized` (`:72-76`). `POST /api/local-agent/report` logs the body and answers `{ ok: true, instance_id: 'local-mock-abc123' }` (`:78-84`). `POST /api/local-agent/sync` logs the body, returns `pendingCommands` and clears them (`:86-94`). `POST /api/local-agent/commands/ack` logs the id and answers `{ ok: true }` (`:97-100`). No disk write appears anywhere in the file: the only output is `console.log` and `console.error`. `PORT` defaults to 8787, `API_KEY` to `dev-key`, and `SEED_INSTALL` seeds one `install_skill` command whose download URL carries `access_token=smh` (`:25-39`). `readBody` (`:47-54`) parses JSON, and an empty body is `{}`; invalid JSON reaches the request error handler (`:108-116`), which answers `500 internal error`. Other routes answer `404 not found` (`:105`). The server listens on `127.0.0.1` (`:119`).
- Callers: none executable. `src/__tests__/helpers/mock-server.ts:6` names it in a comment that says that mock mirrors this script.

#### `scripts/model-routes-e2e.mjs` (141 lines; read by grep only)
- Provider loop at top level (`model-routes-e2e.mjs:32`), against `dist/index.js` per the index. It runs the provider loop over `git`, `gitlab` and `github` and calls `dist/index.js` (`:7`). No file in `.github`, `package.json`, `AGENTS.md`, `docs` or `scripts` names it.

#### `scripts/codemods/1304-move-drivers.mjs` (155 lines; partly read)
- Header (`1304-move-drivers.mjs:1-4`): moves the local driver and place helpers, rewrites relative specifiers, and fails when a relative specifier resolves to no file.
- `MOVES` (`:9-14`): four moves, from `src/workflow/local-driver.ts`, `local-tool-adapter.ts`, `setup.ts`, `worktree-snapshot.ts` to their `drivers/local/` or `place/` locations.
- Uses `web-tree-sitter` (`:6`, `:9` import line) and a query for import and call specifiers (`SPECIFIER_QUERY`, `:16-22`).
- `process.exit(1)` at `:32`, inside `fail(...)` (`:30-33`). Reads and writes files at `:101`, `:130` and `:146`.
- Callers: none. The name appears only in the file itself (grep of `scripts/`, `src/`, `docs/`, `.github/`, `package.json`). It is a one-time codemod by its header.

### 3.8 Verify harness modules (`scripts/verify/`)

Read-checked citations in this subsection include all of `world.ts` (coverage pass 2), `target.ts:114-153`, `reap.ts`, `secrets.ts`, `shipped-homes.ts`, `doctor.ts:18-50, 133-159`, `help.ts:132-141`, `members.ts:12-16, 70-99, 112-128`, `observer.ts:54-56, 67-69, 234-238, 322-325`, `leftovers.ts:55-58, 80-83, 116-118, 129-132`, `leftovers/*` as noted. Other line numbers in this subsection come from grep output and were not re-read.

The harness runs commands in a "world": a directory under `os.tmpdir()/teamai-verify/<run id>/` (`world.ts:18`), with its own HOME, TMPDIR, project and bare team repo (`world.ts:1-5`). Commands get an environment built from nothing (`world.ts:318-333`). Windows is refused (`world.ts:362`).

#### `world.ts` (755 lines; read in full in the coverage pass 2)
- Constants: `REPO_ROOT` (`world.ts:17`), `WORLDS_ROOT` (`:18`), `TEAM_URL = 'https://teamai.test/team/repo.git'` (`:21`), `TOOL_COMMANDS = ['claude','codex','codebuddy','opencode']` (`:204`), `CANARY_NAME = 'VERIFY_WORLD_CANARY'` (`:316`).
- `World` schema (`:44-73`): `runId`, `dir`, `project`, `team`, `home`, `tmp`, `logs`, `bin`, `build` (commit, dirty, version, tarball, sha256, node), `createdAt`, `baseline`, optional `env`, `origin`, `members`, `passed` (names only), `driverSeen`, `cleanedAt`.
- `worldEnv` (`:319-334`) sets `HOME`, `USERPROFILE`, `TMPDIR`, a `PATH` of fake, bin, tools and system folders (`:320`), `GIT_CONFIG_NOSYSTEM=1`, `npm_config_cache`, `LANG` and `TERM` (from the harness, with defaults `C.UTF-8` and `dumb`), and a random `VERIFY_WORLD_CANARY` (`:332`).
- `writeFakeGh` (`:340-359`) writes a `gh` shell script that logs each call to `fakes/gh.log` (`:347`), prints `fakes/gh-pr-list.json` or `[]` for `pr list` (`:349-351`), and fails for anything else (`:354-355`).
- `createWorld` (`:361-376`): run id from the time and 3 random bytes (`:363`), then `buildWorld`. On failure it removes the world directory and TMPDIR and rethrows (`:371-374`).
- `packCheckout` (`:382-405`): lists the files `npm pack --dry-run --json` would ship (`:385-387`), copies them to a staging folder (`:390-394`, `dist/` skipped), runs `npm run build` into the staging `dist` (`:396`), and packs it (`:398-400`).
- `buildWorld` (`:407`) creates `home`, `pkg`, `install`, `project`, `logs` (`:410`) and a TMPDIR at mode `0700` (`:411`), then records the commit and checkout status (`:413-414`) and packs the checkout (`:415`).
- `loadWorld(runId)` (`:601-634`) refuses an empty or malformed run id (`:602-604`), a missing `world.json` (`:607`), unreadable JSON (`:614`), a schema mismatch (`:620`), a `dir` that is not the run's folder (`:626`), and a TMPDIR that is not the run's own (`:630`).
- `refuseCleaned` (`:582-584`) throws when the world has `cleanedAt`.
- `rewriteLocked` (`:514-546`) takes `<file>.lock` with the `wx` flag (`:520`), waits up to 30 s (`:514`), and throws `... is held by process <pid> ...` when a live holder keeps it (`:528`). A dead holder's lock is broken through `<lock>.break` (`breakDeadLock`, `:562-579`, called at `:531`). The write goes through a rename (`:538-540`).
- `signalPid` is imported from `@teamai/shared/process-group` (`:14`) and `runtimeStateRoot` from `@teamai/runtime-protocol/state-root` (`:13`).
- Failure: `createWorld` throws on Windows (`:362`). `packCheckout` throws when `npm pack` output does not parse (`:385-387`, `:398-400`).
- `worldFiles(world)` (`:132-171`) snapshots a HOME and a project as `label/path` entries. A directory is `dir` (`:152`), or `UNREADABLE` (`:152`). A link is `-> target` (`:147`). A git config is its settings (`:142`, `:156-157`). Any other file is its sha256 (`:162`). An entry that vanishes during the read is skipped as `GONE` (`:151`, `:161`), and project entries in `GIT_OWN` are skipped (`:140`).
- `gitconfigText` (`:174-178`) writes the world's `.gitconfig`: the user name and email, `init.defaultBranch = main`, `gc.auto = 0`, `maintenance.auto = false`, and an `insteadOf` mapping for each fake URL (`:175-177`).
- `checkoutStatus()` (`:184-186`) lists `git status --porcelain` of the checkout. `teamRefs(team)` (`:188-199`) maps each ref to its object name with `for-each-ref`.
- `runtimeHostCommands()` (`:216-229`) reads each `teamai-runtime-*` executable's package from package.json `bin`, and imports its `./host-commands` export (`HOST_COMMANDS`). A runtime with no such export throws (`:222-224`). `worldCommandNames()` (`:232-234`) is `git`, the four `TOOL_COMMANDS` (`:204`), and each runtime's host commands.
- `hostCommand(name)` (`:254-262`) runs `command -v` through `sh` with the PATH minus `node_modules/.bin` folders (`:255`), a 10 s timeout (`:256`), and throws when the lookup itself fails (`:258`). `runProbe` (`:278-284`) runs a probe that SIGKILLs at its timeout, and a timeout becomes a NOT OBSERVED reason (`:281`).
- `linkHostCommands(tools)` (`:290-303`) links `node`, `npm` and `npx` (`:294-296`), then each host command one symlink each into the world's `tools` folder (`:298-302`).
- `worldHomes` (`:306-308`) is the HOME of each install; `runtimeStateDirs` (`:311-313`) is each HOME's runtime state root.
- `saveWorld` (`:488-490`) writes `world.json`. `updateWorld` (`:501-507`) writes a change to the file as it is on disk, under the lock. `markDriverSeen` (`:587-590`) sets `driverSeen` once through `updateWorld`.
- `loadWorld` checks beyond the list above: `liveWorlds()` (`:648-665`) returns the worlds not cleaned up, and each folder whose `world.json` cannot be loaded with its reason (`:659-660`). `isCleanedUp` (`:639-645`) reads `cleanedAt` whatever harness wrote the file. `tmpDirsOutside` (`:593-599`) lists each TMPDIR outside the world directory.
- `MEMBER_PROGRAMS` (`:669`) is the set of commands a member runs on their own: the tools, `cp`, `mkdir`, `touch`, `git` and `sbx`. `HOOKED_GIT` (`:672`) lists the git subcommands that run teamai's hooks. `memberProgramOf(args)` (`:675-688`) returns the program a command runs, or undefined when teamai may be the one running (a hooked git subcommand, or `commit --amend`, `:687`).
- `recordWriters(file, args, before, after)` (`:705-719`) records, for each changed entry, the member program and its value (`:714`). `loadWriters` (`:700-702`) reads the file. `worldWritersFile` (`:695-697`) is `<world>/writers.json`.
- `writeCommandLog` (`:722-739`) writes `logs/<n>-<name>.log` with the command and its exit status, never overwriting (`:732`). `runInWorld(world, args)` (`:745-755`) runs a command through `bin/run`, writes its log, records the writers (`:752`), and returns the exit status, or 1 (`:754`).
- Every line of `world.ts` was read in the coverage pass 2.

#### `verify.ts` (see 3.3 above)

#### `target.ts` (281 lines; `runOn` start read)
- `runOn(world, target, argv, { pass })` (`target.ts:114`): refuses a cleaned world (`:115`). Refuses `--pass` on a world made before it, with `World ... was made before --pass` (`:118`). Records the names of passed variables in `world.json`, never the values (`:120-121`). Masks output with `worldRedactor` (`:122`), records a file snapshot (`:123`), spawns the command with the built environment (`:124-125`), and starts sandbox watching (`:127`).
- Output is masked per line (`lineRedactor`, `:132-146`) and written to stdout or stderr.
- Spawn error: prints the message, resolves exit code `127` (`:151-153`).
- Other functions, read in pass 3 (`scripts/verify/target.ts:1-281`):
  - `parseTarget(arg)` (`:19-34`): splits `<run>@<member>` at the `@`. The member name must match `MEMBER_NAME` (`:30`).
  - `memberOf(world, name)` (`:37-43`): throws a message naming the `member` command when the member is missing.
  - `placeOf(world, target)` (`:49-70`): the world's HOME, project, env and writers, or the member's, with its machine (`host` or `container`).
  - `containerCommand` (`:76-86`): `docker exec -i -w <cwd> -e PATH=… -e NAME …`. Only the names cross, never the values. `DOCKER_HOST` and `DOCKER_CONTEXT` are taken from the harness's env (`:78`). `DOCKER_CONFIG` falls back to the harness HOME's `.docker` (`:83`).
  - `commandOf` (`:89-108`): a host command with no frozen env runs through the world's `bin/run` (`:94`). Otherwise it runs with the place's env plus the passed variables. A container command goes through `containerCommand` (`:101`).
  - `runOn` (`:114-178`): a write of the passed names into `world.json` happens before the command runs (`:121`). After the run, the output log is written (`writeCommandLog`, `:165`) and the writers are recorded (`:166`). For a host install with an env, instance homes and shipped homes are recorded (`:170-173`). A runtime state folder marks the driver as seen (`:175`).
  - `hasRuntimeState` (`:181-183`), `startWatching` (`:186-196`): the observer is imported lazily. A failure of the observer is a `NOT OBSERVED` output line, never a harness exit (`:194`).
  - `sandboxJournalStamp` (`:199-207`) and `watchSandboxes` (`:213-234`): poll each HOME's sandbox `places` and `ops` listing once a second, and start the observer once the listing changes during the command.
  - `captureOn` (`:242-249`): runs a probe from `/` with the place's env, or the harness's env for a world made before its env was kept (`:243-245`).
  - `machinesOf` (`:252-257`): this machine, plus each container member as linux.
  - `hostInstalls(world)` (`:265-281`): one entry per install on this machine (world and host members), with its `at`, HOME, env and a `commandLine` that runs argv under `env -i` when the env is kept (`:278`).

#### `reap.ts` (135 lines; read in full)
- `NAME_PREFIX = 'teamai-'` (`reap.ts:13`). Imports `VERCEL_AUTH` from `packages/runtime-sandbox/src/providers/vercel.ts` (`:6`) and `journalOfSandboxName` from `packages/runtime-sandbox/src/provider.ts` (`:9`).
- Arguments (`parseReapArgs`, `:16-30`): `--delete`; `vercel:<name>` where the name starts with `teamai-` (`:23`); a run id of the form `YYYYMMDDTHHMMSS-xxxxxx` (`:25`). `vercel:` names without that prefix are refused (`:24`), and any other word is refused (`:26`).
- Credentials (`vercelSignIn`, `:33-43`): `VERCEL_TOKEN`, `VERCEL_TEAM_ID` and `VERCEL_PROJECT_ID` together, or `VERCEL_OIDC_TOKEN` alone (`:35-40`).
- Judgement (`judgeRemote`, `:53-64`): a sandbox is in scope when its name has a journal or is named on the command line (`:59`). It is `isAlive` unless its status is `stopped`, `failed` or `aborted` (`:48`, `:62`). It is `isDeletable` when named or when its attribution is `own` (`:62`).
- `reap` (`:67-107`):
  - A bad argument prints the message and returns 1 (`:70-73`).
  - No Vercel credentials prints `UNVERIFIABLE: no Vercel key here ...` and returns 0 (`:78-81`). A missing key is not a failure.
  - Lists with `Sandbox.list({ namePrefix: 'teamai-', ... })` (`:86`), deletes deletable and alive sandboxes with `Sandbox.get(...).delete()` when `--delete` is given (`:89-97`), and lists again (`:99`).
  - Returns `reportRemote(found).exitCode` (`:106`, `:113`): 1 while any listed sandbox is alive, else 0.
- Imports `@vercel/sandbox` dynamically (`:84`).

#### `secrets.ts` (118 lines; read in full)
- `VARIABLE_NAME = /^[A-Za-z_]\w*$/` (`secrets.ts:8`).
- `splitPassOption` (`:11-16`) accepts `--pass NAME[,NAME]` or `--pass=NAME[,NAME]`.
- `passedKeys(names, env)` (`:19-25`) returns the names that are not valid variable names or are unset in `env` (`:20`). Otherwise a map of names to values.
- `worldRedactor` (`:28-32`) masks passed values and each secret-looking value from the harness's environment (`collectEnvSecrets`, `redact` from `@teamai/shared/redact`, `:6`).
- `ledgerRedactor` (`:39-43`) returns the mask and the names the harness does not set (`unmasked`).
- `lineRedactor` (`:46-64`) masks whole lines, so a value split across chunks is masked.
- `parseEnviron` (`:67-73`) parses NUL-separated `NAME=value` text.
- `declaredCredentialNames` (`:79-91`) collects names under `credentials` keys of a driver definition.
- `judgeSandboxEnv` (`:102-118`) returns `{kind:'leak', names}` for a variable holding the canary (`:112`) or a host secret under a name not declared (`:114`), and `{kind:'ok'}` otherwise. The result carries names only.
- `MIN_ENV_VALUE_LENGTH` is imported (`:6`); its value was not read.

#### `shipped-homes.ts` (83 lines; read in full)
- `movedShippedHomes(home, { env, cwd })` (`shipped-homes.ts:37-55`) finds, for each tool in `TOOL_ORDER`, homes under the install's HOME that are not the tool's default home (`descriptorOf(tool).home.dir`, `:51`). The sources are: the `toolRoots` each install config records (`:40-44`), the root named by the tool's relocation variable (`variableRoot`, `:26-30`), and `movedToolHome` (`:46`).
- Reads `~/.teamai/tool-homes.json` through `parseToolHomes` (`:38`).
- Record file: `shipped-homes.json` in the world directory (`:62-64`), keyed by HOME, written under a lock (`recordShippedHomes`, `:67-76`) and read back by `recordedShippedHomes` (`:79-83`).
- Imports: `absoluteOn`, `movedToolHome`, `parseToolHomes`, `realHost` from `src/tool-home.ts` (`:9`); `descriptorOf`, `TOOL_ORDER` from `src/tool-registry.ts` (`:10`); `TOOL_IDS` from `src/tools.ts` (`:11`); `LocalConfigSchema`, `recordedToolRootDir`, `RELOCATABLE_TOOLS` from `src/types.ts` (`:12`).
- Failure: a malformed record throws at `RecordSchema.parse` (`:71`, `:82`). No try/catch.

#### Other verify modules (outlined; the observer, ledger, leftovers, world and sbx bullets were read in the coverage pass 2, the rest is grep-located)
- `doctor.ts` (159 lines): `probeHostCommand(argv, {timeoutMs=20000})` (`doctor.ts:20`) returns `{ok, first, stdout}` or `{ok:false, why}`. `PROVIDER_READINESS` (`:41`) reads Vercel auth variables from `process.env` (`:48`). `cheapestListed` (`:62`) and `CHEAPEST_MODEL` (`:81`) pick each tool's cheapest model. `doctorDrivers(line, {world})` (`:135`) prints readiness and key presence (`:157`, `collectEnvSecrets(process.env)`). Read in pass 3 (`scripts/verify/doctor.ts:1-159`):
  - `probeHostCommand` (`:20-38`): the command is resolved by `hostCommand` (`:25`), run by `runProbe` with the harness's own environment and cwd `os.tmpdir()` (`:31`). ENOENT gives "not installed" (`:33`), a non-zero exit gives its last stderr line (`:35`).
  - `PROVIDER_READINESS` (`:41-52`): docker and podman run `info` with a version format, sbx runs `version`, bwrap is Linux only (`:45`), seatbelt is macOS only with the `sandbox-exec` path present (`:46`), and vercel reads `VERCEL_AUTH` names set in the environment, with no value shown (`:47-51`).
  - `priceOf` and `cheapestListed` (`:56-78`): parse a `codex debug models` catalog and take the cheapest listed model by teamai's price table. A catalog that fails to parse gives undefined (`:65-69`).
  - `CHEAPEST_MODEL` (`:81-90`): claude is `haiku`, codex asks its catalog, and codebuddy and opencode have none.
  - `sbxNotSignedIn` and `sbxInWorld` (`:96-108`): a `sbx login` refusal gives the sign-in line naming `sh <run> sbx login`, else a "`sbx ls` failed" line.
  - `askSbxIn` (`:114-121`) runs `sbx ls --json --no-input` in the world and records its writes as sbx's (`:118`).
  - `foundHere` (`:124-132`) and the drivers loop (`:135-159`): each `runtimeHostCommands` command is checked for presence, cheapest models are checked only for tools found, and the keys line lists names only (`:157-158`).
- `help.ts` (141 lines): `helpFor(topic)` (`help.ts:137`) returns the basic page or one page per topic from `TOPICS` (`:134`: `drivers`, `fleet`, `keys`). Callers: `verify.ts:3`, `:184` and `:188`. Read in pass 3 (`scripts/verify/help.ts:1-141`): `BASIC`, `DRIVERS`, `FLEET` and `KEYS` are template strings (`:5`, `:56`, `:103`, `:124`). `helpFor(undefined)` gives the basic page, and an unknown topic gives "No help topic" with the basic page after it (`:137-140`). The basic page's verb list was not checked against `verify.ts` here.
- `instances.ts` (141 lines): `toolInstancesIn(home)` (`:26`), `installConfigs(home)` (`:46`), `installInstances(home, {env, cwd})` (`:100`), `recordInstallInstances` (`:115`, writes a record), `recordedInstallInstances` (`:127`). Read in pass 3 (`scripts/verify/instances.ts:1-141`):
  - `toolInstancesIn` (`:26-43`): reads each data home's `config.yaml` (`installConfigs`, `:46-57`), keeps the repo and scope that parse (`InstallRepo`, `:19`), and merges the team repos with the member's own `.teamai` through `declaredTable` (`:33-39`). Home directories are normalised (`:42`).
  - `installConfigs` (`:46-57`): reads `config.yaml` of `~/.teamai` and of each project slug. A file that cannot be read or parsed is left out (`:53-55`).
  - `installInstances` (`:100-110`): resolves each declared home with `instanceHomeDir` and the host's env, cwd and `tool-homes.json` (`:101`, `:105`). A home outside HOME gives `home: undefined` (`:106-108`).
  - `recordInstallInstances` (`:115-124`) and `recordedInstallInstances` (`:127-131`) write and read `instances.json` in the world's directory, keyed by HOME and by `name` plus home (`:112`, `:118-123`). A later sighting replaces an earlier one at the same key. An unreadable record throws (`RecordSchema.parse`).
  - `judgedInstances` (`:137-141`): each sighting gets its home as `{dir}`, or is dropped when found outside HOME.
- `members.ts` (217 lines): `MEMBER_NAME = /^[a-z][a-z0-9-]{0,11}$/` (`members.ts:13`), `ORIGIN_URL = 'https://teamai.test/world/project.git'` (`:16`), `parseMachine` (`:19`), `memberLayout` (`:32`), `setupBaseline` (`:45`), `ensureOrigin(world)` (`:71`) which removes `origin` and unsets a git config mapping on failure paths (`:97-99`), `removeMachines(world)` (`:127`). Container image build with `docker build -q -t <image> -` (`:116`) and `docker image inspect` (`:114`). Read in pass 3 (`scripts/verify/members.ts:1-217`):
  - `parseMachine(flags)` (`:19-29`): `--machine host|container`, host by default. Any other flag or value throws (`:24`, `:26`).
  - `setupBaseline` (`:45-57`): takes the origin setup's own writes (`ORIGIN_SETUP_WRITES`, `:42`) from the after-state. Other changes stay as changes.
  - `ensureOrigin(world)` (`:71-107`): refuses a cleaned world (`:72`). A `mkdir` on the bare path is exclusive, so a second concurrent command throws with a retry message (`:83-88`). It inits the bare repo, adds the `url.<bare>.insteadOf` mapping, adds the remote, and pushes main (`:91-94`). Any failure undoes the remote, the mapping, and the bare folder before it rethrows (`:95-101`).
  - `machineImage()` (`:110-121`): tags `teamai-verify-machine:node<major>`, built from `node:<major>` with git, procps and bubblewrap (`:115`). A failed build throws (`:118`).
  - `removeMachines(world)` (`:127-145`): lists containers by the `teamai.verify.world` label (`:128`). A list failure is an error only when the world has container members (`:131-133`). Each container is removed with `rm -f` (`:139-141`).
  - `startMachine` (`:148-157`): runs the container with `--init`, the world and tmp folders mounted at their own paths, and `sleep infinity` as entrypoint (`:151`). It installs the packed tarball into `/opt/teamai` as root (`:154`).
  - `addMember(world, {name, machine})` (`:171-217`): validates the name (`:174`), refuses a duplicate (`:176`), and makes the origin first (`:177`). It creates the member folder exclusively (`:186-193`), writes the `.gitconfig` (`:198`), and clones the origin (`:199`). A container member is started (`:201`). Any failure removes the folder, the tmp folder and the container (`:202-207`). The member's record is saved into `world.json` (`:216`).
- `observer.ts` (438 lines): `OBSERVER_READS` (`observer.ts:55`) marks which sandbox providers are observed (`docker`, `podman`, `sbx`, `bwrap` true; `seatbelt`, `vercel` false). `attemptsObserved(world)` (`:68`) reads the observed journal and returns `read` or `unreadable`, with JSON parse per line (`:83`). `startObserver(world, {pass, label, listed})` (`:236`) runs `env`, `sh -c` and the sandbox listing (`:116`), and parses the output (`:324`). A later pass read `:55-93`, `:168-186`, `:236-247` and `:356-377`:
  - `observerReads` (`:58-60`) returns the table value, and true for a provider the table does not name.
  - `attemptsObserved` (`:68-94`) reads `OBSERVED_FILE` in the world's directory (`:72`). A missing file is an empty read (`:74`), and any other error is `unreadable` with its message (`:76`). Each line is parsed as a record with `what` and `read` (`:79-83`). A line that does not parse, and a record with `read` 0, count for nothing (`:84-85`, `:90`).
  - `listedHere` (`:173-186`) runs the argv with `execFile`, a 10 s timeout and a 16 MB output buffer (`:177`). A missing binary is `missing` (`:179`). Other failures are `failed`, and a kill by the timeout gives `it took over 10 s` (`:183-185`).
  - `startObserver` (`:236-247`) takes the canary from `world.env` (`:237`), and the secrets from `process.env` merged with `pass` (`:238`). It reads the declared credentials (`:239`) and the owner of each world journal (`:240`). An engine that is down is asked again at the next look. One that is missing or whose `info` hung is not asked again (`:245-246`).
  - The process scan (`:360-369`) reads `/proc/<pid>/cmdline` and `stat` for each numeric pid, and skips any it cannot read. For each bwrap step it judges `/proc/<step>/environ` (`:371-374`). A read failure adds an unobserved note (`:375-377`).
  - **Attempt names** (`attemptObserved`, `:42-49`): a `<provider>:<name>` record names an attempt by its sbx journal name, or by its container name (`containerNamed`, `:45`). A step's filter (`<handle>-proxy`) names no attempt (`:46`).
  - **Environment reads.** `OBSERVER_MARK` (`:97`) marks the observer's own shell. `ENVIRONS` (`:105-113`) prints each process's environment, skipping PID 1 (`:109`), the idle loop of a container (`IDLE`, `:107`, `:110`) and any process carrying the mark (`:111`). `READ_ENVIRONS` (`:116`) runs it as `env VERIFY_OBSERVER_SHELL=1 sh -c …`. `environsOf` (`:162-164`) splits the output on double NUL.
  - **Declared credentials** (`declaredCredentials`, `:132-159`): the sign-in variables of each `SIGN_INS` entry (`:133`), plus the `credentials` names of every YAML file under each world HOME's, project's and member's `.teamai`. The walk stops at depth 8 and skips `node_modules` and `.git` (`:137-140`, `:156`). A YAML file that does not parse is listed as unreadable (`:147`).
  - **Parsing helpers.** `SbxListedSchema` (`:189`) is the shape of `sbx ls --json`. `bwrapSteps(procs, roots)` (`:203-233`) takes each outermost bwrap whose arguments name a root (`:220`). A bwrap under another bwrap is that step's own (`:208-218`). The step is the first non-bwrap child in the breadth-first frontier (`:223-229`), named by the first path segment that is a place key (`:227`), or by the pid.
  - **Looks** (`startObserver`, `:236-421`). `judgeEnvirons` (`:249-261`) counts each environment read and its leaking names. `judge` (`:264-269`) records why nothing was read. `containers` (`:271-306`) asks each engine's `info` (`:277`); a timeout marks the engine `hung` and adds a note (`:279-282`); a missing engine is never asked again (`:285-287`); each container labelled with one of the world's owners is read (`:298-305`). `sbx` (`:309-350`) lists each host install's sandboxes (`:311`) and reads only a running one of the world's owners (`:338-348`); a stopped one is noted (`:342`). `bwraps` (`:353-380`) reads `/proc` on Linux only, and notes container members elsewhere (`:354-356`). `look` (`:384-395`) runs the three in turn and notes a seatbelt place (`:389`). `poll` shares one look in flight (`:397`), every `POLL_MS` = 500 ms (`:34`, `:399`).
  - **Stop** (`stop`, `:402-419`) clears the timer and takes one last look (`:403-405`). It appends one record per sandbox seen to `observed.jsonl` (`:407-411`), with verdict `env ok` or `ENV LEAK`. It returns the lines to show: each record, each NOT OBSERVED note (`:415`), the seatbelt note (`:416`), and each non-YAML file (`:417`).
  - `owners` (`:240`) holds each world HOME's journal owner. Every line of `observer.ts` was read in the coverage pass 2.
- `ledger.ts` (830 lines): `ledgerRules(instances, moved)` (`ledger.ts:490`) builds the rule set; `runLedger` is called from `verify.ts:145` and `agent-wait-budget.ts:685`. `TEAMAI_LEFTOVERS` (`:244`) lists known leftover paths; `USER_FIELDS` (`:320`) lists user-scope fields; `hostHomes` (`:219`); `unobservedEntries` (`:582`). A later pass read `:490-519` and `:785-830`, which are described here.
  - **Verdict** (`ledgerVerdict`, `:785-792`): the LEAK count is the sum of every section's leaks. With no leak, the verdict is `no LEAK, N NOT OBSERVED` when any note matches `NOT_OBSERVED` (`:787`, `:791`), else `CLEAN`. A leak gives `N LEAK` or `N LEAKS` (`:789`).
  - **Run** (`runLedger`, `:798-830`): it reads the leftover records before uninstall (`:800`) and each place's install instances, both recorded and live (`:804-808`). It also reads the shipped homes that moved (`:811`). `reverseState` runs (`:813`), then `leftovers.observe()` runs after uninstall (`:814`). It builds the sections and the verdict (`:815-817`). It writes `LEDGER-<n>.md` into `world.dir`, where `n` is one more than the existing `LEDGER-N.md` files (`:823-826`), and prints the body (`:827`). It returns `{ verdict, leaks }` (`:829`).
  - **Rule set** (`ledgerRules`, `:490-519`): writes are `TEAMAI_ROOTS` (`home/.teamai` and `project/.teamai`, `:441`, `:500`), each tool view's home and project writes, and `GIT_EXCLUDE` (`:493-500`). Any tool state file is tracked per view (`:504`). A tool's own home directory is not removed by uninstall, only what teamai put inside it, and the folders above it are kept (`:506-515`). The comment at `:509-511` cites #1808 for this.
  - **Constants:** `TEAMAI_LEFTOVERS` (`:244`) lists known leftover paths. `USER_FIELDS` (`:320`) lists the user-scope fields: skills, rules, settings, agents, hooks and claudemd.
  - **Sections** (`runLedger`, `:798-830`, sections built at `:815`):
    - **(a) Team repo and project** (`teamRepo`, `:35-64`): notes each team ref that moved since the baseline (`:40-45`), each moved origin ref, marked as a run's branch by `RUN_BRANCH` (`:413`, `:53`), and each project's working-tree status (`:58-61`). It has no LEAK line.
    - **(b) Leftover worktrees** (`worktrees`, `:66-78`): a LEAK for each worktree of the project, the team repo or the origin whose path is not the repo itself, or whose directory is missing (`:67-75`).
    - **(c) Host files** (`hostFiles`, `:183-212`): a LEAK for each checkout status line new since the baseline (`:188`) and when HEAD moved from the build commit (`:192`). A real file under the checked homes that names the world is a LEAK (`:199-206`), found by `namingWorld` (`:101-162`: depth 3, changed since the world was made, under 1 MiB, `.jsonl` skipped, `:146`, `:151`, `:154`). An unreadable file is a note: unchanged since the world was made, or NOT OBSERVED (`hostUnreadableNote`, `:169-181`). The homes are `hostHomes` (`:219-224`).
    - **(d) Environment** (`environment`, `:227-236`): notes only. It names the variables each install's commands got, from `world.bin/run` (`:228-231`).
    - **(e) After teamai uninstall** (`reverseState`, `:592-604`; `reverseOf`, `:606-633`): a place with no snapshot is a LEAK (`:607`). `teamai uninstall --force` runs in the world through `runOn` (`:621`), and a non-zero exit is a LEAK (`:623`). A worktree of a repo under the place still present is a LEAK (`:625`). `uninstallChanges` (`:639-765`) then judges each changed entry, excusing as notes: the member's own files (`:672`); files a member's program left as it wrote them (`:678`, `:684`); a tool's own state file with no MCP server and nothing of teamai's (`:690`); a tool's empty TOML table (`:699`); a tool's own state folder (`:704-711`); git's remote refs, `FETCH_HEAD` and `COMMIT_EDITMSG` (`:713-726`); a member branch moved to a remote commit (`:728`); the repository's own tracked content (`:738-746`); and a run's result branch (`:748-751`). A known leftover (#1808, `knownLeftover`) is a note (`:753-755`). Anything else is a LEAK (`:757`).
    - `unobservedEntries` (`:582-589`): an entry unreadable before and after is a NOT OBSERVED note, and nothing under it is compared (`:587`).
  - **Rules** (`ledgerRules`, `:490-549`): the write set is `TEAMAI_ROOTS` (`:441`), each tool view's home and project writes, and `GIT_EXCLUDE` (`:500`). `isTeamaiPlace` (`:526-530`) marks teamai's own entries. `PROGRAMS_STATE` (`:397-407`) lists what other programs keep: T3 Code's `project/.git/refs/t3`, OpenCode's XDG folders, and sbx's `com.docker.sandboxes` paths. `TOOL_LEFTOVERS` (`:260-270`) lists Codex's `skills` folder and `config.toml` with its `[hooks.state]` table. `TEAMAI_LEFTOVERS` (`:244-252`) lists `home/.teamai` and `projects` as folders, and `debug.log` and `known-skills.json` as any content.
  - `withoutEmptyTable(text, table)` (`:771-779`) returns the TOML text without an empty table, in each way a writer sets the table off. `repositoryView(project)` (`:416-429`) reads `git ls-files -z` and `git status --porcelain -z --ignored --untracked-files=all`; a repository git cannot read gives empty lists (`:427-428`).
  - `instanceView` (`:323-340`), `stateFilesOf` (`:346-351`), `isToolOwnState` (`:363-383`), `mentionsTeamai` (`:354-356`), `toolReads` (`:281-293`) and `movedInstance` (`:482-484`) feed those rules. `ledgerPlaces` (`:563-568`) gives the world's own place (empty label), then each member (`@<name> `).
  - Every line of `ledger.ts` was read in the coverage pass 2.
- `leftovers.ts` (428 lines): `attributeLeftover(ties, self, others)` (`leftovers.ts:57`) returns an attribution (own, other world, ambiguous, unrelated). `worldTier` (`:82`) classifies a world's tier. `probeHere(argv, {timeoutMs=30000})` (`:131`) runs a probe and returns `missing` or `ran`. A later pass read `:365-428`, which covers the cleanup path that `verify.ts:5` imports.
  - **`cleanupPlan`** (`:380-416`): a row whose `onCleanup` is `refuse` turns each of its own findings into a refusal, grouped by reason (`:384`, `:398-399`). A `not_observed` result becomes a refusal for `refuse` rows (`:389`) and is listed as unobserved otherwise (`:390`). Only findings whose attribution is `own` count (`:395`). A `remove` row queues each finding that has a `remove` command, with its `gone` pattern (`:401-402`). The plan is a refusal when any refusal exists (`:415`), else a removal list with the unobserved items.
  - **`planCleanup`** (`:419-428`): runs every row for the world's tier (`:420-422`), then masks each printed line with the ledger's redactor (`:423-427`).
  - **`removeLeftover`** (`:370-377`) runs one removal through `spawnSync` with stdin ignored and a 60 s timeout (`:372`). Exit 0 is `{ ok: true, wasThere: true }` (`:374`). A non-zero exit whose stderr matches `gone` is `{ ok: true, wasThere: false }` (`:376`). Any other failure is `{ ok: false, why }` (`:376`).
  - **Ties** (`tieOf`, `:44-54`; `attributeLeftover`, `:57-66`): a leftover is `own` when this world's paths, journals or runs tie it (`isWithin`, `:42`). Otherwise it is `other_world` when another world ties it, `ambiguous` when it is teamai's mark and no world ties it (`:65`), else `unrelated`.
  - **Tier** (`worldTier`, `:82-86`): `driver` when `driverSeen`, an external record, a runtime journal, or a container member is present (`:83`); `middle` when there are in-process records (`:85`); else `basic`. `Finding` (`:89-98`) holds `what`, `attribution`, and optionally `remove`, `gone` and `next`. `Observed` (`:101-103`) is `observed` or `not_observed`. `CleanupRule` (`:117`) is `remove`, `keep` or `refuse`.
  - **Records** (`scanRecords`, `:162-189`): each attempt's `runtime.json` under the world's HOMEs (`runsDirsUnder`, `:141-151`), the count of runtime state folders (`:184`), and the placements read from those files (`leftovers/places.js`, `:186`).
  - **Other worlds** (`otherWorlds`, `:233-243`): each `WORLDS_ROOT/<name>/world.json` except this run's. One that fails to parse ties nothing. **Journal owners** (`sandboxJournalIds`, `:226-230`) load only for a driver world.
  - **Rows** (`rowsFor`, `:290-300`): `basic` runs the process row only; `middle` adds places; `driver` adds containers, sbx and remote sandboxes (`:293-299`). **Section (f)** (`leftoversSection`, `:336-359`) reads ties before uninstall and observes rows after it (`:336-341`); a basic world gets `no step runtime used` (`:354`).
  - **Lines** (`linesOf`, `:246-287`): an own finding is a LEAK (`:264`); another world's and an ambiguous finding are notes (`:267`, `:270`); an unrelated one is silent (`:272`). With nothing to show, `no <title> left` (`:284`). `probeHere` (`:131-138`) runs with the harness's own environment and reports `missing` on ENOENT (`:135`). `tiesOnThisMachine` (`:322-329`) gives `reap` the ties of the world and every other world.
  - Every line of `leftovers.ts` was read in the coverage pass 2.
- `leftovers/containers.ts` (117 lines, read in full in pass 3): `containers` leftover kind (`:111`), `onCleanup` remove (`:113`). Parsers `parseContainers` (`:12-18`, `ps` tab lines of id, name, owner, run, state), `parseMounts` (`:21-27`, ids cut to 12 characters, with each mount source) and `parseLabelled` (`:30-36`, for networks and images). `labelledImages` (`:42-59`) lists images by the `teamai.owner` label. Docker 29 has no `.Label` in `image ls`, so the owner comes from `image inspect` (`:39-41`, `:49`). An image removed since the listing is not a failure (`:52`, `:56`). `onEngine` (`:66-109`) asks each engine that `info` answers: a missing engine is a note, a failed `info` is NOT OBSERVED (`:70-72`). It lists containers with `ps -a` and the owner label (`:73`), reads mounts with `inspect` (`:77-79`), and reads networks (`:90-96`) with the owner format per engine (`:88-89`). Each finding has a `remove` command: `rm -f` for containers, `network rm` for networks, and `image rm` by name, or by id for an untagged image (`:103`).
- `leftovers/places.ts` (87 lines, read in full in pass 3): `places` kind (`:39`), `onCleanup` refuse (`:41-45`). `readPlacements(files)` (`:15-17`) reads each record with `readAttemptPlacementAt`. `attemptOf` and `keyOf` (`:19-30`) name a record by its run and attempt folders. `cancelOf` (`:33-37`) names the `workflow cancel` command for the HOME's install, own or member. `observe` (`:46-86`): a held place gives a finding with its driver, runtime and phase, or a finding that says the record cannot be read (`:55-59`). Each sandboxed external attempt whose provider has no observer line (`attemptsObserved`) gives a NOT OBSERVED note (`:63-83`). The note says the observer does not read that provider when `observerReads` is false (`:80-82`).
- `leftovers/processes.ts` (129 lines, read in full in pass 3): `processes` kind (`:89`), `onCleanup` refuse (`:91-95`). `parsePs` (`:16-22`), `parseLsofCwd` (`:25-35`), `readDarwinTable` (`:45-51`) for macOS, `lsofGap` (`:54-61`) (an `lsof` that fails, or whose stderr is not empty, may have missed a process), `parseProcLines` (`:66-72`) for Linux `/proc` (the `PROC_SCRIPT` at `:64` reads cwd, cmdline and ppid and never environ), `pathsNamed` (`:75-77`), `lineageOf` (`:80-87`, the harness's own parents are never a leftover). `observe` (`:96-128`): macOS uses `ps` and `lsof` (`:102-108`), and Linux and container members use `/proc` through `captureOn` (`:110-113`). A container's process table is noted as read (`:116`). Each process is attributed by its cwd and the absolute paths in its command, and only attributions other than `unrelated` are reported (`:121-126`).
- `leftovers/remote.ts` (10 lines, read in full): `remoteSandboxes` kind (`:4`), `onCleanup` keep (`:6`). It reports NOT OBSERVED (`:8`), since the ledger asks no remote service and `reap` does.
- `leftovers/sbx.ts` (126 lines, read in full): `sbxLeftovers` kind (`:112`), `onCleanup` remove (`:114`). `sandboxesOn` (`:25-39`) attributes each sandbox `sbx ls --json` names with a journal (`:33`, `:35`), and it has a removal command for cleanup. `templatesOn` (`:86-110`) asks `sbx template ls --json` in the install's HOME (`:93`). It refuses to count when the install's PATH may run a different sbx from the host's (`whySbxMayAnswerFromAnotherHome`, `:67-83`, used at `:88-91`). Warm templates are marked (`:102`); kit templates are sbx's own and unmarked (`:101-102`). Removal is `template rm --force <ref>`, and `image not found` means gone (`GONE`, `:42`, `:105-106`). `observe` (`:115-124`) lists sandboxes before templates, so cleanup removes a sandbox before the template it runs from (`:122`). A missing sbx is a note (`:120`).
- `world.ts` also exports `liveWorlds` (`:648`) and `tmpDirsOutside` (`:593`), used by `verify.ts:63` and `:81`.
## 4. oxlint-plugin-teamai: plugin entry and shared helpers

### 4.1 `oxlint-plugin-teamai/index.js`

- Registers 44 `teamai/*` rules by name in `rules: {...}` (`oxlint-plugin-teamai/index.js:58-102`), then spreads the vendored anti-slop rules (`oxlint-plugin-teamai/index.js:103`). The plugin `meta.name` is `teamai` (`oxlint-plugin-teamai/index.js:57`).
- Registers the TypeScript loader before loading anti-slop: `register('../scripts/typescript-loader.mjs', import.meta.url)` (`oxlint-plugin-teamai/index.js:52`), then a dynamic `import('./anti-slop/index.ts')` (`oxlint-plugin-teamai/index.js:54`). The comment at lines 49-51 gives the reason: CI runs `npm run lint` on Node 20, which cannot import TypeScript.
- Exports `definePlugin(...)` as the default export (`oxlint-plugin-teamai/index.js:56`).
- Failure: the top-level `await` on line 54 and the `register` call on line 52 run on every lint load. A failure to load `typescript-loader.mjs` or `anti-slop/index.ts` fails plugin load (no try/catch in the file).
- Caller: oxlint loads the plugin through the root oxlint config. The root config is `.oxlintrc.json` (its `jsPlugins` entry is `.oxlintrc.json:5`). The `lint` script is `package.json:51`: `oxlint --type-aware --deny-warnings --report-unused-disable-directives && node scripts/check-docs.mjs`.

### 4.2 `oxlint-plugin-teamai/utils.js`

Exported helpers used by most rules:

| Export | What it computes | Citation |
|---|---|---|
| `FAMILY` | regex `^tool-(?!(?:core\|testing\|definitions\|launch)$)` for tool-family package folders | `oxlint-plugin-teamai/utils.js:10` |
| `PROCESS_STARTERS` | Set of module specifiers that start processes (`child_process`, `cross-spawn`, workspace runtime/shared exec modules, test fakes) | `oxlint-plugin-teamai/utils.js:16-32` |
| `lintedPath(context)` | `context.filename` with `\` changed to `/` | `oxlint-plugin-teamai/utils.js:39-41` |
| `isOneOf(context, files)` | true when the linted path ends with `/<file>` for any entry | `oxlint-plugin-teamai/utils.js:49-53` |
| `manifest(dir)` | parses `<dir>/package.json` with zod; undefined if missing or schema fails | `oxlint-plugin-teamai/utils.js:78-85` |
| `workspaceRoot(dir)` | nearest ancestor whose package.json has `workspaces` | `oxlint-plugin-teamai/utils.js:95-102` |
| `workspaceFile(root, specifier)` | maps `@teamai/<pkg>/<sub>` to a file via the package's `exports` map (`*` patterns supported); undefined otherwise | `oxlint-plugin-teamai/utils.js:114-144` |
| `sourcePath(context)` | linted path relative to its nearest package.json root | `oxlint-plugin-teamai/utils.js:151-156` |
| `repositoryPath(context)` | `{ root, relative }` with root = workspace root, else package root | `oxlint-plugin-teamai/utils.js:164-170` |
| `isTestSupportPath(file)` | `^(?:packages/[^/]+/)?src/testing/` | `oxlint-plugin-teamai/utils.js:179-181` |
| `inTestSupport(context)` | `isTestSupportPath(sourcePath(context))` | `oxlint-plugin-teamai/utils.js:188-190` |
| `isProductionSource(file)` | under `src/` of root or of `packages/<name>/`, not `src/__tests__/`, not `*.test.*` | `oxlint-plugin-teamai/utils.js:197-201` |
| `isScriptSource(file)` | starts with `scripts/`, not a test file | `oxlint-plugin-teamai/utils.js:209-211` |
| `inProductionSource(context)` | `isProductionSource(sourcePath(context))` | `oxlint-plugin-teamai/utils.js:218-220` |
| `scopedFiles(files)` | throws `Lint rule scope file missing: ...` when a listed repository file does not exist, so a rename fails at rule load | `oxlint-plugin-teamai/utils.js:227-233` |
| `stringLiteralValue(node)` | the value of a string `Literal`, else undefined | `oxlint-plugin-teamai/utils.js:240-243` |
| `variableOf(sourceCode, node, name)` | walks scopes upward from `node` to find a binding named `name` | `oxlint-plugin-teamai/utils.js:252-263` |

- Invalid input: `manifest` returns undefined on a schema mismatch (`oxlint-plugin-teamai/utils.js:84`), but `JSON.parse` on malformed JSON throws (line 82, no guard).
- `workspaceFile` returns undefined for an unmapped subpath (`oxlint-plugin-teamai/utils.js:140`).

### 4.3 `oxlint-plugin-teamai/rules/*.js`: rule files

Each rule file exports a default `defineRule({ meta, create })`. The rule name is the key in `index.js`, not in the file. Unless a row says otherwise, a rule reports with `context.report` and `meta.type: 'problem'`. Each entry gives: the scope (which files it checks), the pattern it rejects, the message (quoted in full or in part), and the failure behaviour.

#### `teamai/home-env` (`oxlint-plugin-teamai/rules/home-env.js`)

- Scope: production source (`home-env.js:15` calls `inProductionSource`), except `packages/shared/src/home.ts` (`HOME_OWNER`, `home-env.js:7`, checked at line 15).
- Pattern: a `MemberExpression` read of `process.env.HOME` (or `process.env['HOME']`). Lines 18-29 match `process.env` then a `HOME` identifier or string-literal property. The rule does not check for an assignment, so a write is also reported.
- Message (`home-env.js:32`): `Read the user home through getUserHome() in @teamai/shared/home so USERPROFILE and platform fallbacks remain supported.`
- Description (`home-env.js:12`): `Use getUserHome instead of reading process.env.HOME directly.`

#### `teamai/no-provider-merge` (`oxlint-plugin-teamai/rules/no-provider-merge.js`)

- Scope: any file under `src/providers/` (`no-provider-merge.js:11`), or `src/workflow/pr-delivery.ts` (`DELIVERY`, `no-provider-merge.js:4`; `scopedFiles` throws if it is missing, `utils.js:227-233`).
- Pattern (`MERGE` regex, `no-provider-merge.js:6`): `pr merge`, `mr merge`, a bare `merge`, `merge-pulls`, a `/merge` path not followed by `request`, `/accept`, `auto_merge`, `merge_when_pipeline_succeeds`, `mergePullRequest`. Checked on string literals (line 18), template quasis (line 21), identifiers named `autoMerge`-like (line 24) and non-computed member properties `merge` or `accept` (lines 27-29).
- Message (`no-provider-merge.js:12`): `Providers and workflow delivery must not merge, accept or enable auto-merge on pull requests.`

#### `teamai/learnings-root` (`oxlint-plugin-teamai/rules/learnings-root.js`)

- Scope: production source except `src/utils/learnings-roots.ts` (`learnings-root.js:11`).
- Pattern: (a) `path.join(...)` or `path.resolve(...)` with a string argument `'learnings'` (lines 17-22); (b) any string literal equal to `/learnings` (line 27); (c) a template literal whose last quasi is `/learnings` (line 30).
- Message (`learnings-root.js:13`): `Use learningsRoots(localConfig) instead of rebuilding a learnings root.`

#### `teamai/piped-git` (`oxlint-plugin-teamai/rules/piped-git.js`)

- Scope: every file except those under `oxlint-plugin-teamai/` (`piped-git.js:40`), so rule fixtures are not flagged.
- Pattern: `PIPED_GIT` regex (`piped-git.js:6`), `git` followed by text that contains a single `|` (not `||`). A line whose first non-space character is `|` is skipped as a Markdown table row (line 28). Template literals are joined with `x` in place of each interpolation (line 14).
- Checked on `Literal` and `TemplateLiteral` nodes (lines 43-44).
- Message (`piped-git.js:31-32`): `This script pipes a git command into the next one ... Capture the output first and exit when the git fails, as in subjects=$(git log …) || exit 1.`

#### `teamai/uncached-entry` (`oxlint-plugin-teamai/rules/uncached-entry.js`)

- Set `UNCACHED` (`uncached-entry.js:11-17`): `src/bin.ts`, `src/hook-fast-path.ts`, `src/utils/hook-stdin.ts`, `packages/shared/src/debug-log.ts`, `packages/shared/src/home.ts`. The header (lines 6-10) says this set loads before the CLI compile cache and every hook pays for it (issue #1788).
- Scope: a linted file whose workspace-relative path is in `UNCACHED` (line 26).
- Pattern: every import whose specifier is not `node:*` and not type-only, unless it resolves to a file in `UNCACHED` (lines 29-35). Relative specifiers are normalised, `.js` is changed to `.ts`; bare specifiers resolve through `workspaceFile` (line 33).
- Message (lines 37-41): `<file> runs before the CLI bundle loads, for every hook (#1788), so it imports only node: modules and the files in UNCACHED ...`
- No other source file imports `UNCACHED`: a grep outside the file finds only the README row (`oxlint-plugin-teamai/README.md:49`) and a test string (`oxlint-plugin-teamai/rules/uncached-entry.test.ts:21`).

#### `teamai/remove-delivered` (`oxlint-plugin-teamai/rules/remove-delivered.js`)

- Scope: `src/pull.ts` (`PULL_FILE`, line 8) and any file under `src/resources/` (`RESOURCES_DIR`, line 9; check at line 36).
- Pattern: a call to `remove` that came from `fs-extra` or from `src/utils/fs` (relative import, `.js`/`.ts` stripped, `removesFiles` lines 19-26). Named `remove` imports are tracked (line 54), and calls to `<namespace or default>.remove(...)` (lines 60-63).
- Message (line 11): `Delete a delivered copy with removeDelivered(ledger, dest): it also takes the copy off the delivery record, and a bare remove( leaves a stale entry. For a path pull never records, such as a team-repo file, disable this line and say why.`

#### `teamai/attempt-result-writes` (`oxlint-plugin-teamai/rules/attempt-result-writes.js`)

- Owner `src/workflow/attempt-result.ts` (line 7); scope is production source except the owner (line 39).
- Writers (line 10): `writeJsonAtomic`, `writeFileAtomic`, `writeFile`, `writeFileSync`, `appendFile`, `appendFileSync`.
- Pattern: a call to a writer whose first argument names an attempt result file: `attemptResultPath(...)` directly (line 30), a variable initialised from it (VariableDeclarator, line 58), an identifier named `resultPath`, or a `.resultPath` member (lines 49-53).
- Message (line 66): `Write an attempt's result file with AttemptResult.write(file, body, secrets) from src/workflow/attempt-result.ts: it masks the run's secrets before the file reaches disk, and a bare <name>( keeps any credential the body repeats.`

#### `teamai/configured-tool-paths` (`oxlint-plugin-teamai/rules/configured-tool-paths.js`)

- Scope: production source or `scripts/` (line 40), except `src/locate.ts` (line 40).
- Configured fields (`CONFIGURED`, line 7): `skills`, `rules`, `claudemd`, `settings`, `agents`, `hooks`, `mcp`, `mcpProject`.
- Pattern: `path.join` or `path.resolve` (also a host's `X.path.join`, or a bare `join` call, lines 27-35) whose arguments read one of those fields directly (MemberExpression visitor, lines 70-78, walks the ancestors) or hold one through a never-reassigned variable (`heldField`, lines 50-67). Each join is reported once (`reported` set, lines 41-47).
- Message (line 46): `A tool's configured <field> path joined by hand misses a tool home that moved, ... Resolve it with locate(), toolPathUnder() or hookSettingsFile() from src/locate.ts.`

#### `teamai/launch-env` (`oxlint-plugin-teamai/rules/launch-env.js`)

- Scope: production source, not test support (line 26).
- Owners (`OWNERS`, lines 14-20): `TEAMAI_MODE`, `TEAMAI_LAUNCHED_BY`, `TEAMAI_WORKFLOW_ATTEMPT` are owned by `src/launch-context.ts`; `TEAMAI_RUN_DIR` and `TEAMAI_WORKFLOW_DIR` by `packages/runtime-protocol/src/protocol.ts`.
- Runtime packages (`RUNTIME_SOURCE`, line 10: `packages/runtime-*/src/` except `runtime-protocol`): any string matching `^TEAMAI_[A-Z0-9_]+$` (`TEAMAI_VARIABLE`, line 11) is reported (line 34), with message `RUNTIME_PACKAGE` (line 7).
- Elsewhere: an owned name spelled in a file other than its owner is reported with the owner's message (lines 35-36).
- Visitors: string `Literal` (line 39-42), `TemplateLiteral` without expressions (lines 44-46), non-computed `MemberExpression` property names (lines 48-50), and object `Property` keys (lines 52-54). The last two catch `env.TEAMAI_MODE` and `{ TEAMAI_MODE: mode }`.

#### `teamai/attempt-marker-reads` (`oxlint-plugin-teamai/rules/attempt-marker-reads.js`)

- Readers allowed (`MARKER_READERS`, line 12): `src/workflow/attempt-marker.ts`, `src/launch-context.ts`, `src/hook-fast-path.ts`.
- Scope (`isAttemptMarkerReadChecked`, lines 20-22): a `.js`/`.ts`-family file, production source, not test support, not a reader.
- Pattern: reading `TEAMAI_WORKFLOW_ATTEMPT` (or `ATTEMPT_ENV`, or any local name imported as `ATTEMPT_ENV`, lines 37-41) from an object. Writes (`env.X = ...`, line 47) and `delete env.X` (line 49) are allowed. Destructuring `const { [ATTEMPT_ENV]: m } = env` is reported (lines 53-55).
- Message (line 4): `Read the attempt marker through markedAttempt in src/workflow/attempt-marker.ts ... Setting it stays allowed, and so does removing it ...`

#### `teamai/launch-through-workflows` (`oxlint-plugin-teamai/rules/launch-through-workflows.js`)

- Allowed folders (`ALLOWED`, line 7): `src/workflow/`, `packages/runtime-tools/`, `packages/runtime-sandbox/`. Files under `src/__tests__/` and `*.test.ts` are skipped (line 73).
- Launcher modules (`LAUNCHERS`, lines 14-19): `src/workflow/runtimes/tool-caller.ts` (all names), `src/workflow/confined-launch.ts` (only `runConfined` and `*`), `@teamai/runtime-tools` (all), `@teamai/tool-launch` (all). Import check at lines 76-84.
- Tool binaries (`TOOL_EXECUTABLES`, lines 37-40): 19 names, including `claude`, `codex`, `opencode`, `codebuddy`, `openclaw`, `hermes`, `agy`.
- Call check (lines 86-97): a call to `spawn`, `spawnSync`, `execFile`, `exec`, `execa`, `probeBinary`, `execute` and similar (`SPAWNERS`, line 47) whose first argument is a tool binary. Exempt: `--version`, and `NO_AI` (line 44): `claude plugin`, `opencode serve`, `opencode session`. `probeBinary` with no arguments counts as `--version` (lines 92-93).
- Messages: line 83 (`Only a workflow driver launches an AI tool. Run this AI work as a workflow step instead of importing the launcher (docs/designs/ai-through-workflows.md).`) and line 96 (`Only a workflow driver runs the AI tool <name>...`).
- The messages name `docs/designs/ai-through-workflows.md`, which exists.

#### `teamai/workflow-boundaries` (`oxlint-plugin-teamai/rules/workflow-boundaries.js`)

- Applies to any file whose absolute path contains `/src/` (`index` at line 169; the last `/src/` is used).
- Three tables: `SKILL_IMPORTS` (lines 19-89), which says what a file under `src/workflow/drivers/skill/` may import, with `names`, `values` and `typeOnly` per module; `ENTRIES` (lines 93-155), which says which importer may reach each entry module of a folder (`skill`, `place`, `local`, `steps`, `fleet`, `discovery`, `benchmark`); and the inline flat-level rules (lines 195-206).
- Violations (line 184 for skill imports, line 192 for entries):
  - A skill-driver module imports a module not in `SKILL_IMPORTS`, or a name not in its allow-list (lines 182-184).
  - A file outside a folder imports an entry-less module inside it (lines 187-192).
  - `transitions.ts` in the skill driver imports a value rather than a type (line 195).
  - Flat `src/workflow/` files import `drivers/`, `discovery/` or a non-entry `place/` module (lines 196-198), import `src/benchmark/` (line 201), or import `src/scorers/` other than `engine-hooks.ts` (lines 204).
  - `src/workflow/pr-delivery.ts` imports `src/workflow/engine.ts` (line 206).
- Message (line 208): `Workflow module boundary forbids <from> -> <to>. Use the declared entry module or an explained inline disable.`
- Transitive checks: `src/workflow/snapshot.ts` must not reach `src/providers/` or `pr-delivery.ts` (lines 210-218, message line 217); a skill-driver import must not reach `drivers/local/` (lines 220-224, message line 223). `reachesSource` is in `oxlint-plugin-teamai/imports.js`.

#### `teamai/windows-tests` (`oxlint-plugin-teamai/rules/windows-tests.js`)

- Load-time: parses `src/__tests__/helpers/windows-tests.ts` with `@babel/parser` (lines 7-12) to read the literal array `WINDOWS_TESTS`. Throws if an element is not a string literal (line 16) or the list is empty (line 21). These throws stop lint.
- Scope: a linted file whose path ends with one of the listed test paths (line 28).
- Pattern: calls to `chmod`, `symlink` (and `Sync` forms); `spawn`/`exec` family calls whose first argument starts with `sh`, `bash` or `zsh` (line 41-42); string literals containing a shebang `#!/bin/` or `#!/usr/bin/`, `sh -c`, or `bash -lc` (line 47, unless the file uses `vi.spyOn(process, 'platform')` or `commandWindows`, line 30); the same checks on template quasis (line 50).
- Message (line 29): `Windows-selected tests must not require POSIX shells, shebangs, chmod or symlinks. Use a portable fixture or remove the test from WINDOWS_TESTS.`

#### `teamai/rules-locate` (`oxlint-plugin-teamai/rules/rules-locate.js`)

- Scope: `src/resources/rules.ts` only (`SCOPE`, line 4; `scopedFiles` throws if missing).
- Pattern (line 15): a call `locate(x, 'mcp', ...)`, where the second argument is the literal `mcp`.
- Message (line 16): `Rules activation must locate rules, not MCP paths. Use locate(tool, 'rules', install, host).`

#### `teamai/workflow-failure-codes` (`oxlint-plugin-teamai/rules/workflow-failure-codes.js`)

- Scope: production source (line 11) whose path matches `/src/workflow/` or `/src/scorers/`, or whose text imports from `scorers/` or mentions `WorkflowEnvelope` (lines 13-14).
- Known codes come from `KNOWN_FAILURE_CODES` and `PROTOCOL_STRING_CONSTANTS` in `oxlint-plugin-teamai/failure-codes.js` (line 3; the list is read in that file, see 4.3).
- Pattern: (a) a `code:` property whose value is a protocol constant not in the known set (lines 28-36); (b) a string literal under a `code` key, through type-literal wrappers (lines 37-47); (c) a call to `error(...)` or `failure(...)` with a literal first argument not in the set (lines 48-55); (d) a call with a non-literal first argument, which is reported with an inline-disable hint (line 57).
- Message (line 14): `List this workflow failure code in FAILURE_CODES (src/workflow/failure-codes.ts) before emitting it, so the run record keeps it.`

#### `teamai/config-load-options` (`oxlint-plugin-teamai/rules/config-load-options.js`)

- Scope: production source except `src/config.ts` (line 40).
- Functions and the argument index that carries the options (`OPTIONS_INDEX`, line 6): `loadLocalConfig` (0), `autoDetectInit` (1), `loadLocalConfigForScope` (2).
- Pass: the options argument has a `dryRun` property or a spread (lines 9-14, 24); a conditional expression passes only if both branches do (line 27); an identifier other than `undefined` passes (line 29); a member or call expression passes (line 31).
- Message (line 48): `Pass explicit dryRun options to config loading so previews do not migrate files. ...`

#### `teamai/tool-facts` (`oxlint-plugin-teamai/rules/tool-facts.js`)

- Scope: production source (line 110), except the descriptor `src/tools.ts` (`DESCRIPTOR`, line 9, check at line 116).
- Reads the shipped tool ids from `oxlint-plugin-teamai/tool-ids.generated.json` (`TOOL_IDS_FILE`, line 33) through a zod array schema with min 1 (line 37). The file is parsed once per root (`toolIdsAt`, lines 47-55).
- Pattern: an array literal with two or more string elements that are all tool ids (lines 129-133); an object literal with two or more keys that are tool ids (lines 134-143). Object literals are allowed when the declared type is exhaustive (`Record<ToolId, ...>` style, `isExhaustive`, lines 90-92) or when the table is a family's contract table in `packages/tool-<family>/` or the family list in `packages/tool-definitions/src/` (`declaresFamily`, lines 101-105).
- Failure: if the generated file is missing, empty or malformed, the rule reports the `Program` node with the MISSING message (lines 119, 35), and it does not check anything else. A malformed JSON file throws at `JSON.parse` (line 50, unguarded).
- Message (line 29-30): `Per-tool facts live in a tool family's descriptors ...`.
- Generation: the file is written by `node scripts/check-docs.mjs --write` (message at line 35). The writer is `scripts/check-docs.ts:32`, which writes `TOOL_ORDER` to that file.


#### `teamai/mock-source` (`oxlint-plugin-teamai/rules/mock-source.js`)

- Scope: every file that calls `vi.mock(...)` or `vi.doMock(...)` with a relative string first argument (`mock-source.js:61-67`).
- Resolution: `sourceFile` tries `<base>.ts` then `<base>/index.ts` (`mock-source.js:15-19`). Undefined when neither exists, and the rule then does nothing (line 71).
- Pattern: the mocked file's top-level statements are only re-exports (`export * from`, or `export {...} from`) of a single module. `reexportedModule` parses the file with `@babel/parser` (`mock-source.js:33`) and returns that module only when exactly one source appears (lines 35-42). A file with its own code, or a barrel over two modules, is not reported.
- Message (`mock-source.js:77`): `Mock the module that defines these exports: '<specifier>' only re-exports '<target>', ... Use vi.mock('<suggestion>').`
- Failure: a file that fails to parse throws from `parse` (`mock-source.js:33`; no try/catch). Results are cached per file in `reexports` (`mock-source.js:22`, `:31`).

#### `teamai/untrusted-finish-git` (`oxlint-plugin-teamai/rules/untrusted-finish-git.js`)

- Scope: production source (`untrusted-finish-git.js:76`).
- Calls checked: `commitWork(...)`, under any local alias from `import { commitWork }` (`:88`, `:126`), or any `<x>.commitWork(...)` member call (`:147-148`).
- Pass: the fourth argument (`node.arguments[3]`, `:154`) is a call of `untrustedGit` (`UNTRUSTED`, `:7`), or of a local factory function whose every return is `untrustedGit(...)` (`factories`, `:86`, `:114`, `:133`). An identifier passes when every assignment to it is such a call (`:136`, `:142`, `:156`).
- A missing fourth argument reports, because `calledName(undefined)` is undefined (`:156`, `:114`).
- Message (`:161`): `Pass commitWork( the git of untrustedGit(env), or a name bound to it: ...`.

#### `teamai/git-exit-code` (`oxlint-plugin-teamai/rules/git-exit-code.js`)

- Scope: production source (`git-exit-code.js:117`).
- Exit-code-only questions (`EXIT_CODE_ANSWERS`, `:9-18`): `merge-base --is-ancestor`; `cat-file -e`; `diff`, `diff-index`, `diff-files`, `diff-tree` with `--quiet` or `--exit-code`; `show-ref` with `--quiet`, `-q` or `--exists`; `check-ignore` with `--quiet` or `-q`.
- Quiet questions that print on a yes (`QUIET_ANSWERS`, `:25-28`): `rev-parse` and `symbolic-ref` with `--quiet` or `-q`.
- Global options before the subcommand are skipped; `-c`, `-C`, `--git-dir`, `--work-tree`, `--namespace`, `--config-env` take a value (`:31`, `:60`).
- Pattern A, `.raw([...])` call (`:121-145`): a quiet question whose result is only settled (`readBySettling`, `:101-112`) is reported with the message at `:129-130`. Any other exit-code question on `.raw` is reported with the message at `:141`.
- Pattern B, any other call with an argument array that asks an exit-code question (`:147`): reported unless its result is read through `gitAnswer(...)` (`readAsAnswer`, `:85-94`). Message `:152-153`.
- The messages name `git()` and `gitAnswer()` in `src/workflow/worktree.ts`. Both exist: `gitAnswer` (`src/workflow/worktree.ts:109`) and `git` (`:157`).

#### `teamai/process-reads` (`oxlint-plugin-teamai/rules/process-reads.js`)

- Scope: production source (`process-reads.js:43`).
- Triggers: a string literal starting `/proc/` (`namesProcPath`, `:19`); the exact string `/proc` used as a call argument, the start of a `+` sum, or the head of a template (`opensFrom`, `:29-35`, `namesProcPath` line 21); a template literal whose head is `/proc/` or `/proc` followed by an expression (`:69`); an identifier that holds `/proc` (`procNames`, `:59`) and is used the same way (`:63`, `:78`).
- Exemption: any call to a function named `tellProcessRead` in the file (`:73`, `:76`). The rule checks only the name, not an import.
- Message (`:6`): names `tellProcessRead` from `@teamai/shared/process-group`.

#### `teamai/unspawned-child` (`oxlint-plugin-teamai/rules/unspawned-child.js`)

- Scope: every linted file. There is no path scope.
- Module: `child_process` or `node:child_process` (`unspawned-child.js:9`). `ChildProcess` is matched through `namesExport` from `oxlint-plugin-teamai/imports.js` (`:35`).
- Patterns: `new ChildProcess(...)` (`:51-53`); a class whose superclass is `ChildProcess` (`:45-47`, `:60-61`); `ChildProcess.call(...)` or `.apply(...)` (`calledOn`, `:19-27`, `:55-58`); `Reflect.apply(ChildProcess, ...)` and `Reflect.construct(ChildProcess, ...)` (`:12`, `:24`).
- Message (`:6`): `A ChildProcess built with new, through a class that extends it, or by calling it on an object, holds a native handle no process was spawned for, and its kill() signals pid 0 ... Spawn a real process, or build a fake with no handle: Object.create(ChildProcess.prototype).`

#### `teamai/signal-owner` (`oxlint-plugin-teamai/rules/signal-owner.js`)

- Owner, exempt from every check: `packages/shared/src/process-group.ts` (`OWNER`, `signal-owner.js:8`, check at `:207`).
- `RUN_AS_IS` (`:14`): `packages/runtime-sandbox/src/testing/fake-engine.mjs`. This file may call `process.kill`, with its own inline pid check (`mayCallKill`, `:209`, `:238-239`).
- `SCRIPT_TEXT` (`:21-29`): seven files whose string literals hold program source. They skip the text check for `process.kill(` (`isScriptText`, `:212`, `:225`).
- `NOT_A_CHILD` (`:35-38`): `packages/runtime-sandbox/src/providers/vercel.ts` (the name `command`), and `packages/runtime-paseo/src/testing/suite.ts` (the name `runtime`). A `.kill` on those names is not treated as a child kill (`:215-217`, `:241`).
- Patterns:
  - `process.kill` (or `.kill` on any object `isProcess` judges to be `process`): reported unless the file is in `RUN_AS_IS` (`:234-240`, message `MESSAGE` `:42`).
  - `.kill` on a non-process object in production source, not an assignment target: reported with `CHILD_MESSAGE` (`:241`, `:44`).
  - Destructuring `{ kill } = process` or `{ kill } = child`, in a declaration (`:244-249`), an assignment (`:251-256`), or a default parameter (`:258-261`).
  - `import { kill }` or `export { kill }` from a process module (`:263-273`).
  - A call that is given `process` and the string `kill` (`:281`), except `spyOn`. A `spawn`, `exec` or similar call whose first word is `kill`, `pkill` or `killall`, also through `env kill` (`:282-291`; sets at `:58`, `:61`, `:64`).
  - Text checks on string and template literals (`:220-229`): `process.kill(` (`TEXT_MESSAGE`, `:52`) and, in production source, a child `.kill(` that is not guarded by `if (x.pid !== undefined)` (`CHILD_TEXT_MESSAGE`, `:46`).
- `isProcess` follows variable assignments and default values, with a `judging` set to stop cycles (`:90-91`, `:122-131`). Unbound names count as `process` only when the name is `process` (`:105`).
- The owner is `packages/shared/src/process-group.ts`, which exports all three: `signalPid` (`:530`), `signalGroup` (`:554`) and `signalChild` (`:539`).

#### `teamai/readline-error` (`oxlint-plugin-teamai/rules/readline-error.js`)

- Scope: every linted file (no path scope).
- Interfaces checked: `readline.createInterface(...)` or `new Interface(...)`, under any import form from `readline`, `node:readline`, `readline/promises` or `node:readline/promises` (`READLINE`, `:35`; `makesInterface`, `:59-68`).
- Input: the `input` option of the options object, or the first argument itself (`inputOf`, `:17-24`). An interface whose input is `process.stdin` is exempt (`isProcessInput`, `:30-32`, check at `:169`). An absent input is exempt (`:169`).
- Handled: an `error` listener on the chain of calls the interface starts (`.on('error', …)`, `.once`, `.addListener` and similar; `LISTENS`, `:8`; `listensForErrors`, `:84-88`), `for await` over it (`:102`), or `[Symbol.asyncIterator]` (`:74-78`, `:106`). A variable-bound interface counts as handled when one of its later reads (before the next write) is handled (`isHandled`, `:153-162`).
- Message (`:10`): `Listen for errors on this interface: readline re-emits its input's errors on the interface, which throws them when nothing listens there ...`.
- The rule has no failure path of its own. It runs on each `CallExpression` and `NewExpression` (`:173`).

#### `teamai/attempt-abort` (`oxlint-plugin-teamai/rules/attempt-abort.js`)

- Scope: production source, with `/src/workflow/` in the path, except the owner `src/workflow/runtimes/attempt.ts` (`:7`, `:49`).
- Pattern: a `.addEventListener('abort', handler)` call whose handler function also contains a call to `.cancel()` or `.stop()` (`STOPS`, `:10`). The handler is the inline function, or a function the name is bound to (`handlerFunction`, `:28-41`). Enclosing functions of each stop call are collected (`:72`), and each abort listener whose handler is one of them is reported (`:75`).
- Message (`:12`): `Pass the step's signal to the attempt instead of listening for its abort here: AttemptRun.open(view, { signal }) and AttemptRun.setup(request, events, { signal }) ...`
- Gap: a handler that stops an attempt through a called helper, not directly, is not followed. `attempt-abort.test.ts` has no case that names a helper or an indirect call (grep finds none), so the gap is not tested.

#### `teamai/attempt-reattach` (`oxlint-plugin-teamai/rules/attempt-reattach.js`)

- Scope: production source, with `/src/workflow/` in the path, except `src/workflow/runtimes/composed.ts` (`:10`, `:38`).
- Pattern: any call to a method named `reattach` (`:45`). Allowed only in `src/workflow/runtimes/attempt.ts` (`OWNER`, `:7`) inside a function named `reattached` (`READER`, `:13`; `enclosingFunctionName`, `:22-30`; check `:47`).
- Message (`:15`): `Read a reattach through the attempt's reattached(recorded, handle): ...`

#### `teamai/spawn-command` (`oxlint-plugin-teamai/rules/spawn-command.js`)

- Owner `packages/shared/src/exec.ts` (`OWNER`, `:8`, scoped by `scopedFiles` at load). Scope: production source except the owner (`:50`).
- Pattern: any import, re-export, dynamic import or `require`/`createRequire` load of `cross-spawn` (`:53-66`). `isRequire` (`:30-42`) follows a name bound to `require` or to `createRequire(...)`. `createRequire` is identified through `namesExport` from `imports.js` (`:22`, module set `module` and `node:module`).
- Message (`:10`): `Start a process with spawnCommand or spawnCommandSync from @teamai/shared/exec, not cross-spawn: on Windows they run an npm .cmd shim under the system cmd.exe ...`

#### `teamai/regular-file-reads` (`oxlint-plugin-teamai/rules/regular-file-reads.js`)

- Scope (`isReadChecked`, `:28-30`): files under `src/` or `packages/<name>/src/`, of a script or module extension, except test files and `__tests__/` or `testing/` folders.
- Reads (`READS`, `:12-15`): `readFile`, `readFileSync`, `createReadStream`, `copyFile`, `copyFileSync`, `readJson`, `readJsonSync`, `readJSON`, `readJSONSync`, `copy`, `copySync`, `cp`, `cpSync`, `move`, `moveSync`.
- Opens (`OPENS`, `:18`): `open` and `openSync`, reported unless the flags argument says `write` (`openKindOf`, `:49`).
- Also reported: a read name passed on as a value, such as `.then(readFile)` (`:51-56`), and a re-export of the fs module (`:58-60`). Callee resolution uses `fsFunctionOf` and related helpers from `oxlint-plugin-teamai/fs-calls.js` (`:4`).
- Message (`:20`): `Read a file with readRegularFile or openRegularFile, and copy a file or a folder with copyRegularFile or copyRegularTree, and move one with moveRegularTree, from @teamai/shared/regular-file ...`
- Each helper the message names exists in `packages/shared/src/regular-file.ts`: `openRegularFile` (`:52`), `readRegularFile` (`:75`), `copyRegularFile` (`:253`), `copyRegularTree` (`:360`) and `moveRegularTree` (`:472`).
- `isReadChecked` is exported (`:28`) and reused by `oxlint-plugin-teamai/rules/step-path-writes.js:6`, which imports it.

#### `teamai/tool-home-env` (`oxlint-plugin-teamai/rules/tool-home-env.js`)

- Owner `src/launch-registry.ts` (`:7`, check `:87`). Scope: production source, not test support, not `packages/tool-testing/` (`testOnly`, `:84`), or any `scripts/` file (`:85`).
- Naming files exempt from the literal check (`NAMING_FILES`, `:30`): `packages/tool-*/src/definitions.ts` or `launch.ts`, and `src/tool-registry.ts`, `src/tool-home.ts`, `src/types.ts`.
- Home variables (`HOME_VARIABLES`, `:13-17`): 26 names, such as `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `CURSOR_CONFIG_DIR`, `HERMES_HOME`, `OPENCODE_CONFIG_DIR`, `XDG_CONFIG_HOME`. The header says `src/__tests__/tool-home-env-variables.test.ts` pins this list to `toolHomeVariableNames` in `src/tool-home.ts` (`:46`). The test uses `toolHomeVariableNames` (`src/__tests__/tool-home-env-variables.test.ts:5`, `:13`).
- Patterns:
  - A string literal equal to one of these names, in any place except a property key, a type literal or a computed member key (`:94-104`). Message: the name, then the message with `env.<NAME>` appended (`:103`).
  - An object property whose key is a home variable, or a computed key that resolves to one through `envVar`, `homeEnv`, `rootVariable` or `env` fields or a `homeVariableOf(...)` call (`:105-107`, `isHomeVariableKey` `:70-75`, `namesHomeVariable` `:47-62`).
  - An assignment whose left side is a member with a home-variable key (`:108-110`).
- Message (`:88`): `Take a tool's home variables from toolCommandEnv in src/launch-registry.ts, ...`

#### `teamai/recursive-readdir` (`oxlint-plugin-teamai/rules/recursive-readdir.js`)

- Calls checked: `readdir`, `readdirSync`, `opendir`, `opendirSync` (`LISTS`, `:8`), resolved through `fsFunctionOf` (`:126`).
- Pattern: options (second argument) that may list recursively (`recursionOf`, `:80-99`). A `recursive` key with any value other than `false` is `recursive` (`:95`). A spread, a computed key, or a non-object options value is `unread` (`:87-92`, `:129`). A string or `null`, `undefined`, or a callback in the options place is not recursive (`:81-85`).
- Aliased or `.call`/`.apply`/`.bind` uses of a listing function are reported as `unread` (`:133-142`).
- Allow-list `NOT_YET_MOVED` (`:20-69`): a map of 46 files to a count of permitted calls (counted by grep on the entry lines). `scopedFiles` throws at load if a listed file does not exist (`:71`).
- Behaviour: a file not in the map is reported for each recursive or unread listing (`found`, `:119-122`). A file in the map is reported at `Program:exit` (`:144-152`): when it has more such calls than its count, every call is reported with the count appended; when fewer, it is reported to lower the count, or remove the file at 0.
- Messages: `MESSAGE` (`:10`) names `entriesUnder` from `@teamai/shared/entries-under`; `UNREAD_MESSAGE` (`:12`).

#### `teamai/step-path-writes` (`oxlint-plugin-teamai/rules/step-path-writes.js`)

- Scope: `isWriteChecked`, which is the same function as the read rule's `isReadChecked` (`:37`, imported from `./regular-file-reads.js` at `:6`).
- Allow-list: `LEFT_WRITES` (`:31`) is the JSON file `oxlint-plugin-teamai/rules/step-path-writes.left.json` (import at `:7`, a JSON import with `with { type: 'json' }`). Per file it allows a count of plain writes, read as `LEFT_WRITES[relative]` (`:65`), default 0.
- Pattern: calls to `createWriteStream`, `appendFile`, `appendFileSync`, `copyFile`, `copyFileSync`, `outputFile`, `outputFileSync`, and the fs-extra JSON writers (`WRITES`, `:13-16`); whole-file writers `writeFile`, `writeFileSync` (`WHOLE_WRITES`, `:19`) unless their options object has a `flag` containing `x` (`replacesWith`, `:45-51`); `open`/`openSync` whose flags are not a read (`:22`, `:75`). Passing one of these as a value is reported (`:79-84`), and so are re-exports of the fs module (`:86-88`).
- Behaviour (`Program:exit`, `:89-95`): when the file has more writes than its allowed count, every write is reported with `MESSAGE` (`:24`), which names `writeRegularFile`, `appendRegularFile`, `openRegularFileForWrite` and `writeJsonAtomic`. When it has fewer, the file is reported to lower its count.
- The JSON file holds 68 entries (counted with a script).

#### `teamai/tool-family-shape` (`oxlint-plugin-teamai/rules/tool-family-shape.js`)

- Scope (`familySource`, `:12-21`): production source of a package whose folder matches `FAMILY` (`utils.js:10`), not `src/testing/`, not a test file. `index` is true when the file is `index.*` of the package's `src/`.
- Pattern 1: any import of a module in `PROCESS_STARTERS` (`utils.js:16-32`), type-only imports excluded (`:58-59`). The same check runs on re-exports through `importVisitors` (`:68`, `:71`, `:80`).
- Pattern 2: in the family's `index.*` file only, any named export other than `family` (`:70-77`), any `export *` (`:79-83`), and any default export (`:84-86`). Type-only named exports are allowed (`:73`).
- Message, process start (`:55`): `A tool family builds argv and reads output, and never starts a process: ...`.
- Message, extra export (`:64`): `A tool family's index.ts exports only \`family\` ...`.

#### `teamai/opencode-major` (`oxlint-plugin-teamai/rules/opencode-major.js`)

- Scope: production source (`:76`).
- Pattern: a numeric literal whose value flows into a name `opencodeMajor` (`MAJOR`, `:6`), traced by `receivingName` (`:15-68`). The walk passes through ternary branches, logical operators, `await`, casts, return statements and function bodies. A value used as a test, as a switch discriminant, or as a call argument is not traced.
- Message (`:83`): `An OpenCode major written as a number is a second answer to "which version does teamai assume". Ask the host's opencodeMajor, or use ASSUMED_OPENCODE_MAJOR from @teamai/tool-core/launch ...`
- Note: the rule name in its description (`:73`) refers to `ASSUMED_OPENCODE_MAJOR`, which is the constant the message points to.

#### `teamai/worktree-removal` (`oxlint-plugin-teamai/rules/worktree-removal.js`)

- Allow-list `ALLOWED` (`:10-19`): seven entries, each a file and its functions. `src/workflow/worktree.ts` (`removeWorktree`, `forgetGoneWorktrees`); `scripts/agent-wait-budget.ts` (`measureAgentWait`); `src/uninstall.ts` (`unregisterWorktreesIn`); `src/utils/branch-worktree.ts` (`openWorktree`, `removeOldCheckouts`, `retireWhileLockedImpl`); `src/utils/reports-branch.ts` (`withKnowledgeWorktree`); `src/workflow/place/data.ts` (`removeDataCheckout`); `src/workflow/place/team.ts` (`rejectedTeamFiles`). Each entry has a reason string.
- Scope (`inScope`, `:32-34`): every file except tests, `__tests__/`, test support and `oxlint-plugin-teamai/test/`.
- Pattern (`removesWorktree`, `:52-56`): an array or call argument list that contains the string `worktree` followed by `remove` or `prune`. This covers `git worktree remove` and `git worktree prune` in any argument array.
- Enclosing function (`enclosingFunction`, `:64-77`): the nearest named function, by declaration name, variable, property or method name. An allowed function is recorded as used (`:98`).
- Message (`:23-25`): names `removeWorktree` and `forgetGoneWorktrees` from `src/workflow/worktree.ts`, and explains that `git worktree remove --force` deletes nested worktrees.
- Program exit (`:109-112`): each allowed function that never removed a worktree is reported, so a stale entry fails lint.
- Failure: a listed file that is missing fails at load (`scopedFiles`, `:21`).

#### `teamai/tool-registry` (`oxlint-plugin-teamai/rules/tool-registry.js`)

- Raw tables (`TABLES`, `:8-12`): `TOOLS` in `src/tools.ts`, `LAUNCH_ADAPTERS` in `src/launch-registry.ts`, `ADAPTER_REGISTRY` in `src/session-flow/adapters/index.ts`. Family lists (`FAMILIES`, `:15`): `BUILT_IN_TOOLS` from `@teamai/tool-definitions`, and `BUILT_IN_FACTS` from `@teamai/tool-definitions/facts`.
- Scope (`:47`): a file under `src/` or `scripts/`, not a test file. Exempt: the registry and table files (`REGISTRY`, `:24`, `TABLES`), and `FAMILY_MERGES` (`:21`): `src/agent-version.ts`, `src/session-flow/adapters/platform-facts.ts`, `src/token-usage/index.ts`.
- Pattern: an import of a raw table, by name or `*`, from a file that is not exempt (`:54-63`). Message (`:62`): `Read tools through src/tool-registry.ts, not <table> from <owner>, so every reader sees the same tools ...`.
- Allow-list `NOT_YET_MOVED` (`:32-36`): `src/locate.ts` and `src/session-flow/index.ts`. A listed file that no longer reads a table is reported at `Program:exit` (`:65-69`) (message `:67`).
- Failure: the `scopedFiles` calls at lines 21, 24 and 26 throw at load if a path is missing.

#### `teamai/family-facts` (`oxlint-plugin-teamai/rules/family-facts.js`)

- Facts modules (`FACTS_FILES`, `:13-18`): `packages/tool-definitions/src/facts.ts`, `packages/tool-core/src/definition.ts`, `src/tools.ts`, `src/session-flow/adapters/platform-facts.ts`. A family's own `src/facts.ts`, `src/definitions.ts` or `src/detect.ts` also counts (`isFactsModule`, `:137-141`).
- Waited commands (`WAITED_COMMANDS`, `:24`): `hook-dispatch` and `pull`. `OTHER_MODES` (`:31`): `src/workflow/fleet/guardian-stop.ts`. `RUNTIME_EXECUTABLE` (`:37`): `packages/runtime-*/src/main.ts`.
- Startup computation (`startupsOf`, `:63-130`), cached per root (`startups`, `:43`):
  - Reads `package.json` `bin` through zod (`:40`, `:69`), and the `entry` map of `tsup.config.ts` by regex (`:71-72`).
  - Throws `teamai/family-facts: package.json bin <output> names no entry of tsup.config.ts ...` when a bin has no matching entry (`:80`).
  - Follows `new URL('./<bundle>.js'` references in executables to find bundles (`:87`), and, for a bundle that declares no `.command(` (`:88`), its dynamic imports, except `OTHER_MODES`.
  - For each waited command, finds `.command('<name>` in the bundles (`:98`). Throws when no bundle declares it (`:107`) or when the command's block loads no module with `import('./...')` (`:110`).
  - Each module such a command loads with `import()` is a startup entry and a waited module (`:112-115`), and what that module loads with `import()` is also an entry (`:118-122`).
- Rule behaviour:
  - For a facts module (`:219-231`): a non-type import of a module that is not itself a facts module is reported (message `:227-228`).
  - For a startup entry (`:235`): every non-type static import (and, in a waited module, dynamic import) that reaches a family behaviour module through `chainToBehaviour` (`:180-208`, breadth-first over `sourceModules`) is reported with the chain (message `:250`). `FIX` (`:210`) gives the fix text.
- Behaviour module (`isFamilyBehaviour`, `:149-153`): any non-facts, non-test module under a `tool-*` family package, or under `packages/tool-definitions/src/`.
- Failure: `ManifestSchema.parse` (`:69`) throws on a malformed `package.json` (not `safeParse`). The thrown errors at `:80`, `:107`, `:110` abort lint.

#### `teamai/shipped-tool-ids` (`oxlint-plugin-teamai/rules/shipped-tool-ids.js`)

- Definitions exempt (`DEFINITIONS`, `:10`): `src/tool-registry.ts`, `packages/tool-core/src/registry.ts`.
- Scope (`:231`): production source or `scripts/`.
- Predicates (`SHIPPED_ONLY_PREDICATES`, `:7`): `isToolId` and `isAgentToolId`. Any reference (not an import specifier) counts (`:241`).
- Allow-list `SHIPPED_ONLY` (`:16-42`): per file, a count. The rule reports when the file has more references than its count (`:276-280`) and when it has fewer (`:282-284`). Ten files listed (`shipped-tool-ids.js:16-42`).
- Base-id comparisons: a `===`, `!==`, `==` or `!=` comparison whose other side is `claude` or `codex` (or a name in `BASE_ID_NAMES`, `:52`) and which is not resolved (`:246-251`). Also `includes`, `startsWith` and `endsWith` calls with such an argument (`:253-259`), and `switch` cases (`:260-264`). A switch that is exhaustive (its default assigns the discriminant to `never`, `isExhaustive`, `:205-212`) is not counted.
- Resolved values (`isResolved`, `:150-175`): calls to `baseToolOf`, `agentFormatOf`, `hookFormatOf`, `mcpFormatOf`, `launchAdapterIdOf`, `familyOf` (`RESOLVERS`, `:131`); member fields `base`, `format`, `family`, `kind`, `launch`, `ecosystem` (`RESOLVED_FIELDS`, `:134`); a parameter typed as one of `RESOLVED_TYPES` (`:140`).
- Comparison allow-list `BASE_ID_COMPARISONS` (`:61-110`): per file, a count. Same above/below rule, at `:266-274`.
- Codex list: a use of `CODEX_TOOL_IDS` outside `src/utils/tool-names.ts` (`:47-48`, `:244`) counts as a comparison.
- Messages: `:268` (comparison), `:273` (count fewer), `:278` (reference), `:283` (reference count fewer). They point to `toolOf`, `baseToolOf`, `baseDescriptorOf`, `agentFormatOf`, `toolHomeOf` and `isCodexTool`.

#### `teamai/failure-codes` helper (`oxlint-plugin-teamai/failure-codes.js`)

- Reads at module load, through `@babel/parser` (`:3`), three literal arrays and one protocol file:
  - `FAILURE_CODES` in `src/workflow/failure-codes.ts` (`:41`, via `policyArray` `:8-22`); the array may spread `LIMIT_FAILURES` from `src/workflow/requirements.ts` (`:29`).
  - `JUDGE_FAILURES` in `src/scorers/label.ts` (`:41`).
  - Diagnostic codes written in this file (`diagnostics`, `:34-39`), such as `unknown_key`, `missing_needs`, `bad_template`, `judging_scored`.
- Exports (`:44`, `:47-51`): `KNOWN_FAILURE_CODES` (diagnostics plus answers) and `PROTOCOL_STRING_CONSTANTS`, a map of each exported string constant in `packages/runtime-protocol/src/protocol.ts` (for example `CANCEL_FAILED`).
- Failure: `policyArray` throws `Failure-code policy cannot read <name> in <file>` when the array is not a literal (`:19`). `literalStrings` throws on a non-literal entry (`:30`). Both run at module load, so a bad source file stops lint.
- Caller: `oxlint-plugin-teamai/rules/workflow-failure-codes.js:3`.

#### `teamai/launcher-conformance` (`oxlint-plugin-teamai/rules/launcher-conformance.js`)

- Load-time checks (`:10-32`): adapters `packages/runtime-tools/src/step.ts`, `packages/runtime-sandbox/src/step.ts` and `src/workflow/steps/runtime-steps.ts` are each mapped to the test that runs the conformance suite (`ADAPTERS`, `:10-14`). The port is `packages/tool-launch/src/run-step-launch.ts` (`:17`) and the mint is the name `toolLauncher` (`:19`). Each file is checked to exist (`scopedFiles`, `:21`). The module throws when an adapter test does not call `toolLauncherConformance(` on a line of its own (`:28`) or an adapter does not call `toolLauncher(` (`:29`). The throw stops lint (`:32`).
- Scope: production source (`:52`).
- Patterns:
  - A `toolLauncher(...)` call outside an adapter, or in the port file excluded (`:93-97`). Message `OUTSIDE` (`:34`).
  - A second `toolLauncher(...)` call in one adapter (`:98`). Message `SECOND` (`:36`).
  - A value bound to the mint under another name, not called (`:101-108`). Message `OUTSIDE`.
  - An import or export that renames `ToolLauncher` (`:73-82`), or a type heritage or alias under another name (`:81-83`, `:119`). Message `RENAMED` (`:40`).
  - A cast `as` or `<T>` to `ToolLauncher` (`:110-124`). Message `CAST` (`:38`).
  - A cast to `never` or `any` in a file that uses a launcher (`:65-66`, `:86-87`). Message `ERASED` (`:42`).
- Uses `fs.readFileSync` on the adapter and test files at load (`:23`).

#### `teamai/no-low-value-comments` (`oxlint-plugin-teamai/rules/no-low-value-comments.js`)

- Adapted from t3code's rule (`:1-2`). Scope: every linted file. The JSDoc-type check alone applies to TypeScript files, by extension (`TS_FILE`, `:6`; `isTypeScript`, `:39`, `:76`). Runs once per file on the program's comments (`:88-115`).
- Groups consecutive `//` comments at the same column into one comment (`:93-106`).
- Patterns and messages (`problem`, `:69-85`):
  - A group that is only a test step label such as `Arrange` or `Act` (`TEST_STEP`, `:8`, `:72`): `Drop the test step label.`
  - A `TODO`, `FIXME`, `XXX` or `HACK` marker with no issue number or URL (`TASK_MARKER`, `:9`; `TASK_LINK`, `:10`; `:74`): `Link the issue that tracks this, or drop the marker.`
  - A JSDoc `@param {`, `@returns {`, `@type {` or `@typedef {` in a TypeScript file (`JSDOC_TYPE`, `:11`; `:76`): `Drop the JSDoc type; TypeScript already has it.`
  - A `@param` or `@returns` tag with no description (`EMPTY_JSDOC_TAG`, `:12`; `:78`).
  - A line comment that is commented-out code (`COMMENTED_CODE`, `:13`; `:80`): `Delete commented-out code; git keeps the history.`
  - A comment of at most six words, all words in the declared name below it (`restatesNextName`, `:46-57`; `:82`): `Drop the comment; it only repeats the name below it. Say why, or say nothing.`
- Exempt: directives (`DIRECTIVE`, `:7`; `:69`), and any comment with CJK or other unspaced script text (`UNSPACED_SCRIPT`, `:17`; `:47`).
- Report range: the first comment's start to the last comment's end (`:113`).

#### `teamai/package-boundaries` (`oxlint-plugin-teamai/rules/package-boundaries.js`)

- Scope: any file in a workspace package folder (`packages/<name>/`) or under the root `src/` (`:114-125`). Test files and `src/testing/` are treated as test support (`:121-123`, `isTestSupportPath` from `utils.js:179`).
- Package names: `packagesByName` maps each package's `name` to its folder under `packages/` (`:17-34`).
- Named sets (`:37-70`): `tool-definitions` (`:37`), `tool-testing` (`:40`), `provider-definitions` (`:43`), provider regex (`:46`), `tool-launch` (`:49`), `runtime-protocol` (`:52`), `runtime-kit` (`:55`), `runtime-testing` (`:58`), `runtime-tools` as the one in-process runtime (`IN_PROCESS`, `:61`), `PROTOCOL_IMPORTS` (`:67`: `@teamai/shared`, `@teamai/shared/home`, `@teamai/tool-core/launch`, `@teamai/tool-core/stdout`), and `KIT_IMPORTS` (`:70`).
- `shipsWithTeamai` (`:89-98`): a specifier is allowed in `src/` when it is a Node built-in, a workspace package, or in root `package.json` `dependencies`.
- Patterns and messages (in `importVisitors`, `:133-216`):
  - `src/` imports a value from a package that does not ship with teamai (`:134-136`).
  - `@teamai/tool-launch` imports a process starter from `PROCESS_STARTERS` (`:138-140`).
  - A relative import reaches test support from production code (`:146-148`).
  - A relative import reaches another package's file, not its name (`:152-157`).
  - `src/` imports a runtime package other than `runtime-tools` (`:165-167`).
  - A family's `./testing` entry is imported outside a test (`:171-175`).
  - Only `tool-definitions` imports a tool family (`:177-179`); only `provider-definitions` imports a provider (`:181-183`); a provider imports only `provider-core` and `shared` (`:185-187`).
  - `tool-testing` or `runtime-testing` is imported outside a test or test support (`:189-195`).
  - A runtime imports another runtime, other than the protocol, the kit or testing (`:197-199`); the protocol imports anything outside `PROTOCOL_IMPORTS` (`:201-203`); `tool-launch` imports a runtime (`:205-207`) or `tool-definitions` outside test support (`:209-211`); the kit imports anything outside `KIT_IMPORTS` (`:213-215`).
  - A module whose name is computed (`:217-221`, message at `:219`).
- Package `private` (`:128-132`): a package that is not `"private": true` in its `package.json` is reported at program start (`:130`).

#### `teamai/runtime-serve` (`oxlint-plugin-teamai/rules/runtime-serve.js`)

- Scope: a runtime package's production source (`isRuntimeSource`, `:22-29`), except `runtime-protocol`, `runtime-kit` and `runtime-testing` (`PROTOCOL_PACKAGES`, `:7`), and files under `testing/` or test files.
- Patterns and messages:
  - Importing a line reader: `readline`, `node:readline`, `readline/promises` or `node:readline/promises` (`LINE_READERS`, `:13`), by import, dynamic import (`:80`) or `require` (`:99-103`). Message `readsLines` (`:60`): leave line reading to `serveRuntime` in `@teamai/runtime-kit/serve`.
  - Reading the process input: `process.stdin` by member (`:84`), import (`:70-74`) or destructuring (`:88-92`). Message `readsInput` (`:61`).
  - Parsing a request with `RuntimeRequestSchema.parse` or `safeParse` (`:105-107`): `Leave parsing requests to serveRuntime ...` (`:106`).
  - An object with `event` set to `exited`, `finished`, `cancelled` or `failed` (`ENDS`, `:10`) and an `op` key (`:114-116`): `End an operation through the runtime kit's ledger (ledger.end or ledger.settle ...)` (`:115`).

#### `teamai/test-seams` (`oxlint-plugin-teamai/rules/test-seams.js`)

- Scope: a test file under `packages/<name>/src/` whose name ends in `.test.ts` or `.test.js` (`:38`).
- Allowed targets for each relative import (`:47-56`): the module the test is named after (`sourceOf(own)`, `:44`, `:54`), anything under `src/testing/` (`:54`), or a path in the package's `exports` map (`exported`, `:16-21`, read from `package.json` at `:17`). Imports that climb out of the package (`..`) are left to `teamai/package-boundaries` (`:51-52`).
- Message (`:55`): `<from> reaches <target>, past its package's seams. Test it through <own>, src/testing/ or an entry of the package's exports, or give <target> a test of its own.`
- Failure: `JSON.parse` of the package's `package.json` throws, unguarded (`:17`).

#### `teamai/yaml-parse` (`oxlint-plugin-teamai/rules/yaml-parse.js`)

- Owner: `packages/shared/src/yaml.ts` (`:7`). Scope: production source except the owner (`:28`).
- Patterns (`:33-68`): a named import of `parse` from `yaml` (`:37-40`, reported on the specifier); a namespace or default import of `yaml` is tracked as a module name (`:42`); `const { parse } = await import('yaml')` (`:54-59`); `const Y = (await import('yaml')).default` (`:46-52`); a `.parse` member read off a tracked module name (`:64-68`).
- Message (`:9`): `Parse YAML with parseYaml() from @teamai/shared/yaml: it returns JSON values, where yaml's parse turns !!set, !!binary and !!timestamp into a Set, Buffer or Date.`

### 4.4 Shared rule helpers

#### `oxlint-plugin-teamai/imports.js`

- `importedName(specifier)` (`imports.js:12`): `default` for a default import, `*` for a namespace import, otherwise the imported name.
- `namesExport(sourceCode, node, { modules, name })` (`imports.js:28`): true when `node` is `name` of one of `modules`, read off any object or imported from one. Has a `mockedModule` helper (`:45`) for `vi.mock` specifiers.
- `importVisitors(visit, computed)` (`imports.js:93-137`): returns visitors for `ImportDeclaration`, `ExportNamedDeclaration` (only with `source`), `ExportAllDeclaration`, `TSImportEqualsDeclaration` (only `require`), `ImportExpression`, and `CallExpression` for `vi.mock` and `require`. Each call to `visit` gets `{ node, specifier, typeOnly, names }`. A dynamic import or `require` whose module name is not a literal goes to `computed` (`:121`, `:133`).
- `sourceImport(from, specifier)` (`imports.js:140-145`): resolves a relative specifier to `.ts`, `.tsx` or `index.ts` by `fs.existsSync`. Returns undefined for a bare specifier (`:141`).
- Read in pass 3 (`imports.js:1-86`, `:150-249`):
  - `moduleName` (`:60-64`) takes a string literal or a template with no placeholder. `destructuredNames` (`:72-86`) lists the names `const {a, b: c} = await import(...)` takes, or undefined for a rest element or a computed key.
  - `dynamicModule(node)` (`:151-160`) takes an `import()` of a string literal, or a `vi.mock` string.
  - `staticModule(statement, includeTypes)` (`:163-175`) takes the source of a top-level import, `import x = require`, or a re-export. Type-only ones are skipped unless `includeTypes` (`:164`, `:169`, `:174`).
  - `dynamicImports(file)` (`:182-192`) parses the file with `@babel/parser` and returns each `import()` of a string in it, anywhere in the file.
  - `sourceModules(file, includeTypes)` (`:199-223`) returns the top-level modules, plus the dynamic and `vi.mock` ones when `includeTypes`. The result is cached by file and source text (`:200-204`, `:220`).
  - `reachesSource(from, forbidden, includeTypes)` (`:226-249`) walks the graph depth-first with a `seen` set and returns the first file `forbidden` names, or undefined.
  - Not re-read in pass 3: `imports.js:87-149` (`importVisitors` and `sourceImport` bodies). The `mockedModule` helper at `:45-53` is in the range read.

#### `oxlint-plugin-teamai/fs-calls.js`

Read in full in pass 3 (`oxlint-plugin-teamai/fs-calls.js:1-226`):
- `FS` (`:6`): module names `fs`, `node:fs`, `fs/promises`, `node:fs/promises`, `fs-extra`.
- `importOf(variable)` (`:13-22`) and `memberName(member)` (`:29-36`): a computed key counts only when it is a string literal (`:35`). `loadsFsModule` (`:43-50`) takes an awaited or plain `import()` of a file module, or `require` of one.
- `isFsModule(sourceCode, node)` (`:69-84`): true for an import of a file module (default, namespace, or `promises`), a run-time load, `.promises` of one, or a variable initialised from one. A destructured `promises` key counts (`destructuredKey`, `:92-99`).
- `fsFunctionOf(sourceCode, callee)` (`:108-121`): the file-module function a callee names, through `fs.x`, `fs['x']`, `fs.promises.x`, a named import, or a destructured name. A name that is not a file module gives undefined.
- `constantNames` (`:132-141`) reads `|`-joined `fs.constants` names. `READ_FLAGS` (`:124`) lists the constants that only read. `openKindOf(flags)` (`:151-164`): a string with `+` is `readwrite`, a string with `w` or `a` is `write`, else `read`. Constants with `O_RDWR` are `readwrite`, and any other write constant is `write`. A flag that is not a literal or named constant is `unknown` (`:159`). Each rule counts `unknown` as what it guards.
- `refersToValue(node)` (`:172-187`), `isCalled` (`:194-196`), `passesOnFsModule` (`:206-214`) and `reExportsFsModule` (`:221-223`): whether a reference is a value, a call, a pass-on, or a re-export. A `fs.promises` access is followed as its own alias, not as a pass-on (`:210-211`). `PASSED_ON_MESSAGE` is at `:226`.

#### `oxlint-plugin-teamai/test/harness.ts`

- Test helper, not a rule. `ruleHarness(rule, { filename, options })` (`harness.ts:24`) writes fixtures into a temp directory from `os.tmpdir()` (`:25`), writes an `.oxlintrc.json` that loads `index.js` as a `jsPlugin` and enables only that rule at `error` (`:29-34`), then runs the repository's `node_modules/.bin/oxlint` (`:10`, `:52`) once in `beforeAll`.
- Returns `valid` (asserts no diagnostics) and `invalid` (asserts at least one diagnostic, plus an optional assertion on the output). Each diagnostic's `code` must equal `teamai(<name>)` (`:66`), severity `error` (`:67`).
- Failure: `expect(lint.error, ...)` fails when oxlint cannot start (`:55`). A status other than 0 or 1 fails (`:56`).
- `lintWithOptions(rule, options)` (`harness.ts:97-111`): runs oxlint on a one-file fixture and returns `{ status, output }`, so a test can check that a rule refuses a removed option.
- Callers: rule test files `oxlint-plugin-teamai/rules/*.test.*` and `oxlint-plugin-teamai/anti-slop/rules/*.test.ts`. 44 `*.test.ts` files import `test/harness.ts`, all of them rule tests under `oxlint-plugin-teamai/rules/`.

### 4.5 Anti-slop rules (`oxlint-plugin-teamai/anti-slop/`)

`anti-slop/index.ts` (`:21-40`) exports `antiSlopRules`, a map of 18 names to rule objects. `oxlint-plugin-teamai/index.js:103` spreads it into the plugin, so each is `teamai/<name>`. The anti-slop rules use `createOnce` and `messages` with `messageId` (for example `no-reflect-apply.ts:13-23`). Scope: none. Each rule applies to every linted TypeScript file unless its row says otherwise. The root config is `.oxlintrc.json`, which enables some of them (`.oxlintrc.json:160`, `:164`, `:167`, `:168`, `:172`, `:176`); the full list was not reconciled (see 4.1).

#### `teamai/no-reflect-apply` (`anti-slop/rules/no-reflect-apply.ts`)
- Pattern: a call that `isGlobalReflectMethodCall(..., "apply")` accepts (`no-reflect-apply.ts:22`, helper `anti-slop/shared/reflect-method.ts:13`). Calls on `super` or V8 intrinsics are skipped (`:21`).
- Message id `reflectApply` (`:14-15`): `Replace \`Reflect.apply\` with a typed function call. Model dynamic dispatch behind a named interface.`

#### `teamai/no-reflect-get` (`anti-slop/rules/no-reflect-get.ts`)
- Same shape as `no-reflect-apply`, checking the method `get` (`no-reflect-get.ts:22`). Message id `reflectGet` (`:14-15`).

#### `teamai/no-module-mocking` (`anti-slop/rules/no-module-mocking.ts`)
- Methods banned (`moduleMockMethods`, `:7`): `doMock`, `mock`, `unstable_mockModule`.
- Receiver (`isTestFrameworkObject`, `:14-38`): the global `vi` or `jest`, or an import of `vi` from `vitest`, or `jest` from `@jest/globals`. An unresolved name `vi` or `jest` also counts (`:27-28`).
- Pattern: a call of one of these methods on that receiver, computed string literal or identifier form (`:40-55`, `:72-76`).
- Message id `moduleMock` (`:66-67`): `Replace module mocking with dependency injection through a real interface, service layer, or faithful test implementation.`
- Note: this rule has no path scope, so it also reports in test files. The `teamai/mock-source` rule (4.3) is a separate `vi.mock` check.

#### `teamai/no-object-parameters` (`anti-slop/rules/no-object-parameters.ts`)
- Checks the parameters of arrow functions, function declarations and expressions, call and construct signatures, constructor, function, method and declared-function types (`:64-80`).
- Pattern: a parameter annotation whose type resolves to the `object` keyword (`TSObjectKeyword`), through type aliases, parentheses or a union member (`resolvesToObject`, `:39-49`). Alias resolution uses `anti-slop/shared/type-alias-resolution.ts` (`createTypeAliasEnvironment`, `resolvedTypeMatches`, `:9-13`, `:66`).
- Message id `objectParameter` (`:32-33`): `Parameter \`{{parameter}}\` uses the broad \`object\` type. Accept a named owner type; ...`.
- Failure: no annotation means no report (`:54`).

#### `teamai/no-conditional-empty-object-spread` (`anti-slop/rules/no-conditional-empty-object-spread.ts`)
- Pattern: a spread element inside an object literal whose argument is a conditional expression with a `{}` branch (`:16-23`, `:40-45`). Parentheses are unwrapped (`:4-10`).
- Message id `avoid` (`:34-35`): `This conditional spread hides property omission behind an empty object. Build the object in separate statements ...`


#### `teamai/no-chained-type-assertions` (`anti-slop/rules/no-chained-type-assertions.ts`)
- Pattern: a `TSAsExpression` or `TSTypeAssertion` (`<T>x`) that is the outermost of a chain of such assertions (parentheses skipped, `:27-37`) and whose chain has more than one assertion and at least one that is not `as const` (`:39-51`). A chain made only of `as const` is allowed (`isConstAssertion`, `:18-25`).
- Message id `chained` (`:62-63`): `This assertion chain discards type evidence. Keep the original precise type, or parse untrusted input at its boundary before narrowing it.`

#### `teamai/no-runtime-typeof` (`anti-slop/rules/no-runtime-typeof.ts`)
- Pattern: a `typeof` unary expression (`:60-72`). Exempt: comparison with the string `"undefined"` (`isExistenceProbe`, `:27-33`). Option `allowInTypeGuards` (schema `:47-56`, default `false`): when true, a `typeof` inside a function whose return type is a type predicate is allowed (`isInsideTypeGuard`, `:15-24`, `:62-70`).
- Message id `runtimeTypeof` (`:44-45`): `A \`typeof\` check narrows a representation without establishing its contract. ...`
- Failure: an option that is not an object, or has an extra key, fails the option schema, not the rule.

#### `teamai/no-unknown-returns` (`anti-slop/rules/no-unknown-returns.ts`)
- Pattern: a return annotation that resolves to `unknown`, a union containing it, or `Promise<unknown>` / `PromiseLike<unknown>` (`resolvesToUnknown`, `:36-54`). Checked on the same function kinds as `no-object-parameters` (`:70-79`). Type aliases are followed through `createTypeAliasEnvironment` (`:65`).
- Message id `unknownReturn` (`:29-30`): `This function exposes \`unknown\` to its caller. Parse the value at its boundary and return a named domain type.`

#### `teamai/no-unknown-type-aliases` (`anti-slop/rules/no-unknown-type-aliases.ts`)
- Pattern: a `type X = ...` declaration whose right side resolves to `unknown` (`:27-35`, `:44-51`). Union members are checked; `Promise<unknown>` is not.
- Message id `unknownAlias` (`:20-21`): ``Type alias `{{alias}}` hides `unknown`. Keep `unknown` explicit at the parsing boundary or on an allowed `cause` field ...``. Reported at the alias name (`:47`).

#### `teamai/no-unknown-parameters` (`anti-slop/rules/no-unknown-parameters.ts`)
- Pattern: a function parameter whose annotation contains `unknown` (`containsUnknownType`, `anti-slop/shared/function-parameters.ts`, `:45`).
- Exempt (`:47`): a parameter named `cause`, and a parameter that is the subject of a type predicate return type (`isTypePredicateSubject`, `:18-25`).
- Message id `unknownParameter` (`:36-37`): ``Parameter `{{parameter}}` leaves input unparsed. ...``.

#### `teamai/no-shape-in-symbol-names` (`anti-slop/rules/no-shape-in-symbol-names.ts`)
- Rule key `no-shape-in-symbol-names`; export name `noForbiddenTermInSymbolNamesRule` (`:18`, the naming mismatch noted in the index).
- Pattern: any `Identifier`, `PrivateIdentifier` or `JSXIdentifier` whose lower-cased name contains `shape` (`:4-8`, `:31-37`). Exempt: a non-computed member property (a name borrowed from another value, `:11-15`, `:32`).
- Message id `forbiddenSymbolName` (`:26-27`): `Rename symbol "{{name}}" for its domain role; "shape" describes structure rather than ownership.`


#### `teamai/no-array-filter-map` (`anti-slop/rules/no-array-filter-map.ts`)
- Pattern: a `.map(...)` call on the result of a `.filter(...)` call, or a `.filter(...)` on the result of a `.map(...)` call, where the inner receiver is a known array (`isKnownArrayExpression`, `:23`; helper `anti-slop/shared/array-method.ts:60`). Iterator pipelines are not known arrays (`array-method.ts:59` comment).
- Message id `arrayFilterMap` (`:11`): `Avoid consecutive array \`{{first}}\` and \`{{second}}\` passes. ...`.

#### `teamai/no-reduce-accumulator-copy` (`anti-slop/rules/no-reduce-accumulator-copy.ts`)
- Scope: a call inside the callback of `reduce` or `reduceRight` (the callback must be the first argument, with at most two arguments, `enclosingReducer`, `:12-35`).
- Pattern: the accumulator is copied on each step by (a) `Object.assign({...}, acc, ...)` with an object literal target (`:90-95`); (b) `Array.from(acc)` (`:96-98`); (c) `acc.concat`, `slice`, `toSpliced`, `toSorted`, `toReversed` or `with`, when the initial value is a known array (`:99-103`). `referencesAccumulator` follows `const` aliases of the accumulator (`:37-55`).
- Message id `accumulatorCopy` (`:73`).
- Header comment (`:67`) says to pair this with `oxc/no-accumulating-spread`. `oxc/no-accumulating-spread` is `error` in `.oxlintrc.json:157`.

#### `teamai/no-known-value-widening` (`anti-slop/rules/no-known-value-widening.ts`)
- Pattern: a value with known evidence (`hasKnownEvidence`, `:52`) flowing into an explicit broad target, which is one of: a broad annotated binding (`VariableDeclarator`, `:316-323`), class property or accessor (`:324-339`), assignment to an annotated binding (`:340-351`), a call argument whose parameter is a type predicate subject typed with `unknown` (`:352-381`, message target `unknown`), a return value of a function with a broad return type (`:382-398`), or an `as` or angle-bracket assertion to a broad type (`:399-414`). Targets are classified by `classifyWideningTarget` in `anti-slop/shared/dictionary-types.ts:320`.
- Exempt: an empty object literal into a dictionary accumulator target (`:292-297`, `isDictionaryAccumulatorTarget`, `:262`).
- Message id `widening` (`:278-280`): `The explicit {{target}} type on {{subject}} discards known type evidence. Keep inference, validate with \`satisfies\`, or use a named owner contract.`
- Helpers read in pass 3 (`anti-slop/rules/no-known-value-widening.ts:1-264`):
  - `unwrapExpression` (`:22-34`) strips parentheses, `as`, `satisfies`, angle assertions and `!`.
  - `hasKnownEvidence(sourceCode, expression)` (`:52-72`): true for a literal-like expression, or for a stable `const` identifier whose initialiser has known evidence. A `visitedVariables` set stops cycles.
  - `knownCallArgumentType` (`:142-179`) returns `exact` for a known expression, the informative type of an `as` or annotation, the return type of a local function, or the annotation of a stable `const` or parameter. A type that the dictionary classifier calls uninformative gives null (`informativeOrNull`, `:181-183`).
  - `guardsKnownType` (`:190-199`): a type guard's call is no new evidence when the argument is `exact` or already of the guarded type. `typePredicateSubjectIndex` (`:201-215`) finds the parameter a type predicate names.
  - `annotationTarget` (`:217-224`) classifies a broad annotation through `classifyWideningTarget`. `enclosingFunction` (`:226-239`) stops at the program. `sourceKeyName` (`:241-245`) and `functionName` (`:247-255`) name the owner for a message. `isEmptyObjectExpression` (`:257-260`) and `isDictionaryAccumulatorTarget` (`:262-264`) are the exemption tests.
  - Not read in pass 3: the rule's visitors and `create` body (`:265` onward), which the bullets above cite by line.

#### `teamai/no-widen-then-assert` (`anti-slop/rules/no-widen-then-assert.ts`)
- Pattern: an `as` or angle-bracket assertion whose operand is an identifier bound to an immutable local that was first widened to a broad type (`unknown`, `any`, `object`, or a broad record; `widenedBinding`, `:263`), in the same function, after the binding's declaration, and whose asserted type is narrower than the widened kind (`assertionIsNarrower`, `:301`; helpers `:122`, `:143`).
- Message id `widenThenAssert` (`:323-324`): `Binding "{{name}}" discards type evidence and later recreates it with an assertion. ...`
- No option. Scope: every linted TypeScript file.

#### `teamai/require-readable-spacing` (`anti-slop/rules/require-readable-spacing.ts`)
- A wrapper around the vendored padding rule (`requireReadableSpacingRule`, `:71-80`, spreads `paddingRule`). Its description: `Require readable spacing between declarations and logical statement groups.` Schema is empty (`:79`).
- Blank-line rules (`:31-53`): a blank line after imports, before and after top-level statements that are not imports, before and after `function`, `class`, `interface` and `type` declarations, before `return`, `if`, `switch`, `try`, `for`, `while` and `do`, and after block-like statements. Consecutive imports may be adjacent (`blankLine: "any"`, `:48`). Single-line bindings are grouped (`singleline-binding` and `undocumented-singleline-binding` custom padding types, `:51-55`, `:60-64`).
- The rule is auto-fixable: its header describes whitespace-only fixes (`:70`).

#### `teamai/require-safety-comment-for-type-assertion` (`anti-slop/rules/require-safety-comment-for-type-assertion.ts`)
- Pattern: every `as` or angle-bracket type assertion except `as const` (`:113`).
- Justification: a comment before the assertion, or before its containing statement, whose text matches `<marker>:` followed by non-space (`:37-45`, `:47-58`, `:60-79`). The containing statement is one of the kinds in `commentOwnerKinds` (`:9-15`): `ExpressionStatement`, `PropertyDefinition`, `ReturnStatement`, `ThrowStatement`, `VariableDeclaration`. An exported declaration's leading comment also counts (`:69-74`).
- Option `markers` (schema `:93-106`, default `["SAFETY"]`, `:107`). The first marker names the message (`:122`).
- Message id `missingSafetyComment` (`:90-91`): `This type assertion has no \`{{marker}}:\` justification. ...`

#### `teamai/no-unsafe-dictionary-type` (`anti-slop/rules/no-unsafe-dictionary-type.ts`)
- Pattern: a `TSTypeReference`, `TSTypeLiteral`, `TSMappedType` or `TSIndexSignature` whose dictionary value type classifies as unsafe (`classifyUnsafeDictionary`, `classifyUnsafeDictionaryValue`, from `anti-slop/shared/dictionary-types.ts:296-304`). Unsafe means the direct value is `unknown`, `any`, `object`, `{}`, or a union or alias containing one of these (per the description at `:109-110`).
- Skipped (`shouldReportType`, `:91-102`): a type inside a type parameter constraint (`:80-89`); a plain reference to an alias (`:70-78`) that is not inside an alias declaration; a type whose ancestor is also an unsafe dictionary (reported once, at the outer node).
- Message id `unsafeDictionary` (`:113-114`): `This dictionary's {{value}} value type gives callers no concrete value contract. ...`

#### `teamai/no-object-parameters`, `no-unknown-*` and the type-alias environment
- `anti-slop/shared/type-alias-resolution.ts` builds a per-program alias environment (`createTypeAliasEnvironment`, `:117`) and matches resolved types (`resolvedTypeMatches`). It is used by `no-object-parameters`, `no-unknown-returns` and `no-unknown-type-aliases`. Read in full in pass 3 (`anti-slop/shared/type-alias-resolution.ts:1-250`):
  - `collectTypeBindings` (`:85-114`) walks the AST by visitor keys and records each alias, interface, enum, class, and import binding, with its enclosing scope (`enclosingTypeScope`, `:43-58`). Aliases are cached per program in a `WeakMap` (`:32`, `:121-127`).
  - `nearestTypeBindings` (`:142-161`) keeps the bindings nearest to the use by ancestor distance (`:131-140`). `visibleTypeAlias` (`:164-172`) returns the alias only when exactly one nearest binding exists, and a lexical type parameter with the same name shadows it (`:169`). `hasVisibleTypeBinding` (`:175-184`) answers whether any local declaration shadows a built-in type name.
  - `resolvedTypeMatches(type, environment, matcher)` (`:212-250`) substitutes type parameters (`aliasSubstitutions`, `:190-209`) and follows aliases, refusing an alias that is already being resolved (`resolvingAliases`, `:234`). A type with no alias is handed to the matcher with a recursive `matches` callback (`:244-246`).
- `anti-slop/shared/dictionary-types.ts` (515 lines) classifies dictionary and widening targets (`classifyWideningTarget`, `:320`; `isKnownEvidenceExpression`, `:493`). Read in pass 3, lines `:50-318`:
  - `createTypeEnvironment(program, visitorKeys)` (`:57-75`) collects the top-level interfaces by name and the alias environment (`createTypeAliasEnvironment`).
  - `isBuiltIn` (`:81-90`) is true for a built-in name with no local type binding shadowing it. `isUnappliedReferenceTo` (`:92-101`) and `unwrapTransparentType` (`:103-112`, which strips parentheses and `readonly`) are the helpers for the value checks.
  - `isEffectivelyEmptyMember`, `isEffectivelyEmptyTypeLiteral` and `isEffectivelyEmptyInterface` (`:118-142`): a member whose optional property is `never` does not count as a value.
  - `resolvedSubstitutionArgument` (`:144-158`) and `aliasSubstitution` (`:160-174`) resolve type arguments through the substitution map.
  - `unsafeDirectValue` (`:176-230`) classifies a value type as `unknown`, `any`, `object`, `empty-object`, `union` (a union with any unsafe member), or an intersection, through transparent wrappers (`TRANSPARENT_WRAPPERS`), type parameters, empty interfaces and aliases. Recursion on an alias is refused (`resolvingAliases`, `:224`).
  - `dictionaryValueTypes` (`:232-294`) returns the value types of an index signature, a mapped type, `Record<K, V>`, `Pick` and `Omit` of a built-in, transparent wrappers, and an alias.
  - `classifyUnsafeDictionaryValue` (`:296-302`) and `classifyUnsafeDictionary` (`:304-318`): the first finds an unsafe direct value, and the second scans each dictionary value type.
  - Not read in pass 3: `:1-49`, `:319-372`, `:373-480` and `:481-515` (this range includes `isKnownEvidenceExpression` at `:493`). Only the lines cited above were read.

### 4.6 Vendored padding rule (`anti-slop/vendor/eslint-stylistic/`)

- `padding-line-between-statements.ts` (929 lines): an adaptation of ESLint Stylistic's `padding-line-between-statements`, its default export is `createPaddingLineRule` (`:612`). Read in pass 3 for lines 1-60 only: the header says it is a replica kept close to upstream, and it defines the `NodeTest`, `NodeTestObject` and `PolicyOptions` types (`:40-60`). Lines 61-929, including the matcher and `createPaddingLineRule` body, were not read.
- `padding-line-ast.ts` (51 lines): read in full in pass 3. It exports `LINEBREAKS` (`:7`), `isClosingBraceToken` (`:10`), `isSemicolonToken` (`:14`), `isNotSemicolonToken` (`:18`), `isTokenOnSameLine` (`:21`), `isFunction` (`:25`), `isSingleLine` (`:31`), `skipChainExpression` (`:35`), `isTopLevelExpressionStatement` (`:39`) and `isParenthesized` (`:47`, a single wrapping pair before and after the node's tokens).
- `padding-line-options.d.ts` (87 lines): generated type declarations (per its header). Not read in full.
- The vendored code is summarised from exports and headers only. Its licence is `anti-slop/vendor/eslint-stylistic/LICENSE` (not in scope, not read).

## 5. Gaps: bodies not read and files only partly covered

Each item below names what this document does not describe from the code. The index's own "Not verified" list still applies.

- **Read in full (coverage pass 2 adds):** `scripts/verify/observer.ts`, `scripts/verify/ledger.ts`, `scripts/verify/leftovers.ts`, `scripts/verify/world.ts`, `scripts/verify/leftovers/sbx.ts`, `scripts/verify/leftovers/remote.ts`, `scripts/doc-checks/workflow-docs-examples.ts`, `scripts/mock-teamai-server.mjs` (already listed below), and `website/styles.css` lines 41-103.
- **Read in full:** `tsup.config.ts`, the three vitest configs, `website/build.mjs`, `website/package.json`, `website/index.html`, `scripts/check-docs.ts`, `scripts/check-docs.mjs`, `scripts/doc-check.ts`, `scripts/doc-checks/read-markdown.ts`, `scripts/doc-checks/driver-can.ts`, `scripts/doc-checks/glossary-terms.ts`, `scripts/doc-checks/lint-rules-readme.ts`, `scripts/doc-checks/double-encoded-utf8.ts`, `scripts/doc-checks/team-wiki-codebase-skill.ts`, `scripts/typescript-loader.mjs`, `scripts/verify.mjs`, `scripts/verify/verify.ts`, `scripts/verify/reap.ts`, `scripts/verify/secrets.ts`, `scripts/verify/shipped-homes.ts`, `scripts/verify/leftovers/remote.ts`, `scripts/agent-context-budget.ts`, `scripts/agent-wait-preload.cjs`, `scripts/agent-wait-budget.mjs`, `scripts/update-model-prices.ts`, `scripts/update-model-prices.mjs`, `scripts/backfill-contributors.ts`, `scripts/ci-recipe.ts`, `scripts/command-table.ts`, `scripts/commands-reference.ts`, `scripts/glossary-avoid.ts`, `scripts/model-prices.ts`, `scripts/mock-teamai-server.mjs`, `oxlint-plugin-teamai/index.js`, `oxlint-plugin-teamai/utils.js`, `oxlint-plugin-teamai/failure-codes.js`, `oxlint-plugin-teamai/test/harness.ts`, `oxlint-plugin-teamai/tsconfig.json`, all 44 `oxlint-plugin-teamai/rules/*.js` rule files, and 18 anti-slop rule files (most in full, a few in part).
- **Read in pass 3 (this revision):** `scripts/verify/doctor.ts`, `instances.ts`, `members.ts`, `help.ts`, `target.ts` (whole file), `leftovers/containers.ts`, `leftovers/places.ts`, `leftovers/processes.ts`, `scripts/agent-wait-budget.ts` (`measure`, `waitForBackground`, `gitProcesses`, `subcommand`, `fileSystemCalls`, `otherProcesses`, `compareAgentWait`, and `measureAgentWait` through line 600), `scripts/doc-checks/anchors.ts`, `readme-matrix.ts`, `skill-content.ts`, `skill-commands-exist.ts`, `oxlint-plugin-teamai/fs-calls.js` (whole file), `imports.js` (lines 1-86 and 150-249), `anti-slop/shared/type-alias-resolution.ts` (whole file), `anti-slop/shared/dictionary-types.ts` (lines 50-318), `anti-slop/vendor/eslint-stylistic/padding-line-ast.ts` (whole file), `padding-line-between-statements.ts` (lines 1-60), and `anti-slop/rules/no-known-value-widening.ts` (lines 1-264).
- **Still not read:** `scripts/tool-support.ts` beyond its first 60 lines; `scripts/model-routes-e2e.mjs` beyond its first 60 lines; `scripts/codemods/1304-move-drivers.mjs` beyond the ranges cited; `scripts/agent-wait-budget.ts` `measureAgentWait` from line 600 to the end of the function (`:600-695`), and `cleanupWorld`, `checkInvariants` bodies (`:696-787`); `oxlint-plugin-teamai/imports.js` lines 87-149 (`importVisitors`, `sourceImport` bodies, read in an earlier pass only by their cited lines); `oxlint-plugin-teamai/anti-slop/shared/dictionary-types.ts` lines 1-49 and 319-515; `oxlint-plugin-teamai/anti-slop/vendor/eslint-stylistic/padding-line-between-statements.ts` lines 61-929 (the matcher and `createPaddingLineRule`); `padding-line-options.d.ts` (87 lines, not read); `oxlint-plugin-teamai/anti-slop/rules/no-known-value-widening.ts` lines 265-417 (visitors, cited by line in the section above).
- **Website:** `website/styles.css` lines 41-103 are read (coverage pass 2). The media queries at lines 104-123 were read earlier. `website/use-cases/` does not exist in the tree; `website/build.mjs:7` creates it empty.
- **Excluded by scope:** test files (`*.test.ts`, `*.test.mjs`, `website/test.mjs`), `oxlint-plugin-teamai/README.md`, `website/README*.md`, the JSON data files (`oxlint-plugin-teamai/rules/step-path-writes.left.json`, 68 entries counted by script; `oxlint-plugin-teamai/tool-ids.generated.json`, 25 ids counted by script), and the vendored `UPSTREAM.md` and `LICENSE` files.
- **Not checked:** whether every rule in `rules/` is registered (44 files, 44 entries in `index.js`; the counts match but the names were not diffed); whether `vitest.e2e.config.ts` includes a `validation/` directory (it does not exist at the root, `validation/*.test.ts` matches nothing); whether `.github/workflows/website.yml` runs `build` (only `npm test` at `website.yml:25-26` was read).

