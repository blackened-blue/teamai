# Dev and Verification Internal Design
<!-- search-anchor: dev, verification, verify world, verify.mjs, oxlint, teamai lint rules, oxlint-plugin-teamai, vitest, test:e2e, check-docs, CI workflow, createWorld, packCheckout -->
> Project: teamai-cli | Version: 0.22.0 (package.json) | Code size: scripts/verify/*.ts 6,299 lines, 1,319 test files (src, packages, scripts, oxlint plugin) | Repository: https://github.com/Tencent/teamai-cli | Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f
> Architecture layer: Dev (C13) | Criticality: P2
> Position in the overall architecture: [📘 teamai-cli Technical Architecture - 4.13 Dev and Verification](./teamai-cli-Technical-Architecture.md#413-dev-and-verification)

## 🤖 AI Quick Reference
| Dimension | Key information |
|------|---------|
| **Core responsibility** | Enforces the repo's quality gates: oxlint with the `teamai` plugin, type checks, unit and E2E suites, the documentation checks, and the verify world that runs the real CLI in an isolated home. |
| **Architecture layer** | Dev layer. Outside the shipped bundle: tsup builds only `src/bin.ts`, `src/cli.ts` and three `packages/runtime-*/src/main.ts` (`tsup.config.ts:52-61`). |
| **Upstream components** | Developers and AI agents through pull requests (`AGENTS.md`); GitHub Actions workflows in `.github/workflows/` (8 workflow files, see Monitoring). The code it inspects: C1-C12 source trees. |
| **Downstream components** | C1 CLI core (CALL: `scripts/command-table.ts:7` imports `src/index.js`; `scripts/verify/instances.ts:11` imports `src/tool-home.js`), C2 Resource sync (CALL: scripts import `src/pull.js`), C8 Sessions and scoring (CALL: `scripts/verify/doctor.ts:12` imports `src/token-usage/pricing.js`), C9 Tool adapters (CALL: `scripts/verify/instances.ts:13` imports `TOOL_IDS` from `src/tools.js`), C10 Runtimes (CALL: `scripts/verify/doctor.ts`, `target.ts`, `reap.ts`, `leftovers.ts`, `observer.ts` import `packages/runtime-sandbox/src/*`), C11 Default resources (CALL: scripts import `src/default-workflows.js` and `src/builtin-rules.js`) |
| **Code entry** | `scripts/verify.mjs:5` → `scripts/verify/verify.ts` `switch (verb)` (`:90`) → `createWorld()` (`scripts/verify/world.ts:361`) for `world`. Lint: `oxlint-plugin-teamai/index.js:56` `definePlugin({...})`. Docs: `scripts/check-docs.mjs:5` → `scripts/check-docs.ts` `CHECKS` (`:11`). |
| **Core mechanisms** | (1) Verify world: a per-run home and temp tree, a packed copy of the checkout (`scripts/verify/world.ts:382` `packCheckout`), fake tool binaries, and a ledger of spawned processes (`scripts/verify/ledger.ts:419`); (2) custom oxlint JS plugin with 62 `teamai/*` rules plus 18 vendored anti-slop rules (`oxlint-plugin-teamai/index.js`, `oxlint-plugin-teamai/anti-slop/index.ts:21`); (3) Vitest setup files that isolate HOME and scrub tool-home variables (`vitest.config.ts:24-30`) |
| **Mutual exclusion** | `rewriteLocked()` serializes writes to a world's `world.json` and rejects a live holder after 30 s (`scripts/verify/world.ts:514`); `updateWorld()` uses it (`:501-502`). |
| **Data flow** | Source tree → tsc / oxlint / vitest / check-docs → pass or fail. Verify world: checkout → `npm pack` into the world → commands with an empty environment → `world.json`, `observed.jsonl` and ledgers under `$TMPDIR/teamai-verify/<run>` (`scripts/verify/world.ts:18`). |
| **Tech stack** | Node 20+ (`npm run lint` needs ^20.19 or >=22.12, `AGENTS.md`); TypeScript (`tsc --noEmit`); oxlint with `--type-aware` and `@oxlint/plugins`; Vitest; tsup; GitHub Actions |
| **Scheduled tasks** | 1: `model-prices.yml` runs weekly (`cron: '23 3 * * 1'`, `.github/workflows/model-prices.yml:17`). |

## 📋 Project Overview
1. Runs the gates a change must pass: `npm run lint` (oxlint plus `check-docs`), `npm run typecheck`, `npx vitest run`, `npm run test:e2e` (`package.json:41-53`).
2. Holds the custom lint rules that encode repo-specific invariants (import boundaries, banned APIs, required helper calls), documented in `oxlint-plugin-teamai/README.md`.
3. Provides the verify world: a sandboxed, reproducible run of the real CLI that never touches the developer's own HOME (`scripts/verify/world.ts`).
4. Generates and checks documentation: the command reference, tool support pages and README matrices (`scripts/check-docs.ts:11`; the 10 checks in `CHECKS`).
5. Measures the agent wait budget and the agent context budget in a world and reports the change against main (`scripts/agent-wait-budget.ts`, `scripts/agent-context-budget.ts`; workflows `agent-wait-budget.yml`, `agent-context-budget.yml`).

Position in the architecture: no shipped code depends on it. It depends on the CLI source and packages in order to run and check them.

```
 PR / local change ──▶ npm run lint ─┬─ oxlint --type-aware (teamai plugin, anti-slop)
                                     └─ check-docs.mjs (10 checks; --write regenerates)
                     ──▶ npm run typecheck (tsc --noEmit; tsc -p oxlint-plugin-teamai)
                     ──▶ npx vitest run (1,319 *.test.ts in src/, packages/, scripts/, oxlint-plugin-teamai/)
                     ──▶ npm run verify:world ──▶ createWorld → packCheckout → member homes → commands
                     ──▶ CI (.github/workflows/ci.yml): lint-and-test, macos, coverage, build, E2E shards, windows
```

## 🏗️ Architecture Design

### Sub-components
| Path | Role | Anchor |
|---|---|---|
| `scripts/verify.mjs` | Entry for `npm run verify` / `verify:world`; loads the TypeScript loader and `verify/verify.ts` | `scripts/verify.mjs:5` |
| `scripts/verify/verify.ts` | Verb dispatcher: `world`, `doctor`, `origin`, `member`, `teamai`, `sh`, `ledger`, `cleanup`, `reap`, `dir`, `help` | `:11` (argv), `:90` (switch), `:91` world, `:99` doctor, `:112` origin, `:119` member, `:129-130` teamai/sh, `:144` ledger, `:146` cleanup, `:157` reap, `:163` dir, `:182-183` help |
| `scripts/verify/world.ts` | Creates and updates worlds: paths, env, packing, member homes | `REPO_ROOT` `:17`, `WORLDS_ROOT` `:18`, `TOOL_COMMANDS` `:204`, `worldEnv` `:319`, `createWorld` `:361`, `packCheckout` `:382`, `updateWorld` `:501`, `rewriteLocked` `:514` |
| `scripts/verify/ledger.ts` | Records processes and files a run touched; reports any reach to the real HOME or checkout | `:419` (spawn site) |
| `scripts/verify/doctor.ts`, `reap.ts`, `leftovers.ts`, `members.ts`, `instances.ts`, `target.ts`, `observer.ts`, `secrets.ts`, `shipped-homes.ts` | Diagnostics, cleanup, member layout, tool instances, observation, secret pass-through | one `*.test.ts` per module |
| `oxlint-plugin-teamai/index.js` | Plugin registry: 44 explicit `teamai/*` rules plus 18 anti-slop rules = 62 | `:56` `definePlugin`, `:52` loads `scripts/typescript-loader.mjs` |
| `oxlint-plugin-teamai/anti-slop/` | Vendored generic rules (type safety, reflection, spacing) | `anti-slop/index.ts:21` `antiSlopRules` |
| `scripts/check-docs.mjs` / `check-docs.ts` | Docs checks: `readme-matrix`, `skill-commands-exist`, `team-wiki-codebase-skill`, `skill-content`, `workflow-docs-examples`, `glossary-terms`, `driver-can`, `lint-rules-readme`, `double-encoded-utf8`, `anchors` | `check-docs.ts:11`, `:20` (`--write`), `:39-44` (stale output) |
| `scripts/doc-checks/` | One module per check (11 files) | directory listing |
| `scripts/command-table.ts` | Imports `program` from `src/index.js` with `TEAMAI_COMMAND_TABLE_ONLY` set to read the command table | `:7` |
| `vitest.config.ts` | Unit config: include globs, setup files, env scrub, timeouts, CI retry | `:7` include, `:12` LC_ALL, `:18` env scrub, `:24` setupFiles array, `:30` sequence, `:33` testTimeout, `:36` retry, `:39` coverage include |
| `vitest.e2e.config.ts`, `vitest.windows.config.ts` | E2E include (`src/__tests__/e2e/**`) and the Windows subset from `WINDOWS_TESTS` | `vitest.windows.config.ts:3-7` |
| `.oxlintrc.json` | Enables the plugin (`jsPlugins`, `:5`), categories, and the `teamai/*` keys | all 62 plugin rule names are referenced |
| `.github/workflows/` | CI and scheduled jobs | see Monitoring |

### Business rules
- **BR-01** `npm run lint` must pass `oxlint --type-aware --deny-warnings --report-unused-disable-directives` and then `check-docs` (`package.json:51`).
- **BR-02** Every `teamai/*` rule is registered in the plugin and referenced in `.oxlintrc.json`; the sets are equal (62 = 62, checked by script against `oxlint-plugin-teamai/index.js` and `anti-slop/index.ts`).
- **BR-03** A PR that changes runtime behaviour must include a real-CLI record from one world run (`AGENTS.md`, "Testing before a PR"). Docs-only, tests-only and lint-rule-only changes do not.
- **BR-04** `npm run verify:world` refuses on Windows (`scripts/verify/world.ts:362`).
- **BR-05** A world freezes the build it was made from; `doctor <run>` warns when the checkout has moved on (`scripts/verify/verify.ts:32`).
- **BR-06** `world.json` writes are serialized: a live holder older than 30 s is an error (`scripts/verify/world.ts:514`).
- **BR-07** Unit tests retry once in CI and never locally (`vitest.config.ts:36`).
- **BR-08** `pretest:e2e` builds before the E2E suite runs (`package.json:46`).
- **BR-09** Windows CI runs only the `WINDOWS_TESTS` list (`.github/workflows/ci.yml:302`, `vitest.windows.config.ts:3-7`); a path change not in that list has not run on Windows.
- **BR-10** The docs check with `--write` regenerates generated pages from source; without it, a stale page fails the lint (`scripts/check-docs.ts:39-44`).

## 📊 Data Model
No database. State is files:

```
$TMPDIR/teamai-verify/<runId>/      world directory (WORLDS_ROOT, world.ts:18; runId at world.ts:363)
  world.json                         build commit, sha256, members, cleanedAt; written under rewriteLocked (world.ts:502)
  observed.jsonl                     process observations (kept by cleanup, verify.ts:146)
  logs/                              run logs (kept by cleanup)
  home, pkg, install, project and logs are made under the world directory (`scripts/verify/world.ts:410`); the tmp dir is `/tmp/teamai-verify-<runId>`, named by `worldTmpDir()` (`world.ts:240`, `:366`), outside the world directory
```
The world schema is the zod object `WorldSchema` (`scripts/verify/world.ts:44`), with type `World` at `:75`. Ledger files are kept by `cleanup` (`scripts/verify/verify.ts:76`); their path is `<world dir>/LEDGER-<n>.md` (`scripts/verify/ledger.ts:824`).

## 🔌 Interface Design

### Verify verbs (`scripts/verify/verify.ts`, 11 verb labels)
| ID | Verb | Purpose | Anchor |
|---|---|---|---|
| IF-01 | `world` | Create a world; prints its directory and the run id on stdout | `verify.ts:91` |
| IF-02 | `doctor [run]` | Probe host tool versions; with a run id, check the world is at the current checkout | `verify.ts:99` |
| IF-03 | `origin` | Ensure the origin repo of a world's team | `verify.ts:112` |
| IF-04 | `member` | Add or remove a member machine in a world | `verify.ts:119` |
| IF-05 | `teamai <args>` | Run the built `teamai` inside a world with an empty environment | `verify.ts:129` |
| IF-06 | `sh <run> <cmd>` | Run a command inside a world | `verify.ts:130`, `:137` |
| IF-07 | `ledger` | Print the ledger of a world's runs | `verify.ts:144` |
| IF-08 | `cleanup` | Remove a world's leftovers, keeping `world.json`, `logs/`, `observed.jsonl` and ledgers | `verify.ts:146` |
| IF-09 | `reap` | Stop processes a world left behind | `verify.ts:157` |
| IF-10 | `dir` | Print a world's directory | `verify.ts:163` |
| IF-11 | `help [topic]` / `--help` | Print help; `help drivers` lists driver entry points | `verify.ts:182-183`, `help.ts` |

### npm scripts (`package.json:41-53`)
| ID | Script | Command | Anchor |
|---|---|---|---|
| IF-12 | `build` | `tsup` | `package.json:41` |
| IF-13 | `verify` | `node scripts/verify.mjs` | `package.json:42` |
| IF-14 | `verify:world` | `node scripts/verify.mjs world` | `package.json:43` |
| IF-15 | `test` | `vitest run` | `package.json:45` |
| IF-16 | `test:e2e` | `vitest run --config vitest.e2e.config.ts` (after `pretest:e2e` builds) | `package.json:46-47` |
| IF-17 | `typecheck` | `tsc --noEmit && tsc -p oxlint-plugin-teamai` | `package.json:50` |
| IF-18 | `lint` | `oxlint --type-aware --deny-warnings ... && node scripts/check-docs.mjs` | `package.json:51` |

### Docs check flags (`scripts/check-docs.ts`)
| ID | Flag | Effect | Anchor |
|---|---|---|---|
| IF-19 | `--write` | Regenerates the generated pages from their source | `check-docs.ts:14`, `:20` |
| IF-20 | `--only=<check>` | Runs one of the 10 checks | `check-docs.ts:12` (USAGE) |

### Lint rule interface
| ID | Item | Count | Anchor |
|---|---|---:|---|
| IF-21 | `teamai/*` rules registered by the plugin | 62 (44 explicit, 18 anti-slop) | `oxlint-plugin-teamai/index.js:56`, `anti-slop/index.ts:21` |

### Error codes
None. The verify world reports failures by exit code and one-line messages (`verify.ts:188`, "Unknown verb").

## ⚙️ Core Flows

### Flow A: verifying a runtime change end to end
1. Developer runs `npm run build` (`package.json:41`); tsup writes `dist/` (`tsup.config.ts:52-61`).
2. `npm run verify:world` calls `scripts/verify.mjs` → `verify/verify.ts` `world` case (`:91`).
3. `createWorld()` (`scripts/verify/world.ts:361`) refuses on Windows (`:362`), creates a run id, and builds into a short temp root (`shortTmpRoot`, `:245`).
4. `packCheckout()` (`:382`) runs `npm pack --dry-run --json`, copies the files npm would ship, builds into a staging folder and packs it.
5. The world's environment is built by `worldEnv()` (`:319`) from empty values, with fake tool binaries on PATH (`fakes`, `:319-337`).
6. `teamai <args>` or `sh <run> <cmd>` runs inside the world (`verify.ts:129-137`); every spawned process is recorded (`ledger.ts:419`).
7. `doctor <run>` warns if the world's build commit differs from `HEAD` (`verify.ts:32`).
8. `cleanup` removes leftovers except `world.json`, `logs/`, `observed.jsonl`, and ledgers (`verify.ts:146`).

### Flow B: lint
1. oxlint loads `.oxlintrc.json` with `jsPlugins: ["./oxlint-plugin-teamai/index.js"]` (`.oxlintrc.json:5`).
2. The plugin's `register('../scripts/typescript-loader.mjs')` (`oxlint-plugin-teamai/index.js:52`) lets the vendored anti-slop rules load as TypeScript.
3. Rules run with `--type-aware`; `--deny-warnings` turns warnings into failures (`package.json:51`).
4. `check-docs.mjs` runs its 10 checks; with `--write` it regenerates pages (`check-docs.ts:14`, `:39-41`), otherwise it fails on stale output (`:44`).

### Flow C: unit tests
1. `vitest run` loads `vitest.config.ts` (`:7` include).
2. Setup files run in list order: teardown writers, isolate HOME, clear agent session env (`vitest.config.ts:24-30`, `sequence.setupFiles: 'list'` at `:30`).
3. Each test runs with `testTimeout` 15000 ms (`:33`); on CI a failing test is retried once (`:36`).

### Flow D: CI
1. `lint-and-test` (job at `ci.yml:26`): `npm run lint`, `npm run typecheck`, `npx vitest run` on Node matrix.
2. `macos` (`:72`) runs unit shards; `coverage` (`:101`) runs with coverage.
3. `prepare-build` (`:126`) builds `dist` and runs two E2E files; `fork-e2e-shard` (`:171`) and `fork-e2e` (`:221`) run E2E.
4. `windows` (`:279`) runs `vitest.windows.config.ts` (`:302`) and the hook-shell E2E (`:307`).
5. `build` (`:160`) is a gate: it passes when the unit matrix passed.
6. Agent budgets run in separate workflows (`agent-wait-budget.yml`, `agent-context-budget.yml`).

## 🔧 Configuration
| ID | Item | Value | Effect | Impact scope | Anchor |
|---|---|---|---|---|---|
| CF-01 | `testTimeout` / `hookTimeout` | 15000 ms | Per-test and per-hook timeout | unit tests | `vitest.config.ts:33-34` |
| CF-02 | `retry` | `process.env.CI ? 1 : 0` | One retry on CI only | unit tests in CI | `vitest.config.ts:36` |
| CF-03 | Test env scrub | `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `CURSOR_DATA_DIR`, `CURSOR_CONFIG_DIR` set to `seeded-by-vitest-config`; `TEAMAI_WORKFLOW_ATTEMPT`, `TEAMAI_LAUNCHED_BY` likewise | Forces the scrub to remove them | unit and E2E tests | `vitest.config.ts:15`, `:18` |
| CF-04 | `LC_ALL` | `C.UTF-8` | Git messages in English for matching | tests that match git output | `vitest.config.ts:12` |
| CF-05 | Coverage include | `src/**/*.ts`, `packages/*/src/**/*.ts` | Coverage scope | `npm run test:coverage` | `vitest.config.ts:39` |
| CF-06 | World lock wait | 30000 ms | A live `world.json` holder older than this is an error | verify world | `scripts/verify/world.ts:514` |
| CF-07 | World root | `os.tmpdir()/teamai-verify` | Where worlds are created | verify world | `scripts/verify/world.ts:18` |
| CF-08 | Lint categories | `suspicious: warn`, `perf: warn` (`--deny-warnings` makes them fail) | Severity of built-in categories | `npm run lint` | `.oxlintrc.json` (`categories`) |
| CF-09 | Windows test list | `WINDOWS_TESTS` | Which tests run on Windows CI | Windows CI | `src/__tests__/helpers/windows-tests.ts:6` |
| CF-10 | Scheduled model price update | `23 3 * * 1` | Weekly refresh of model prices | `model-prices.yml` | `.github/workflows/model-prices.yml:17` |

Changing a value here takes effect on the next run; no process reads it at product runtime.

## 📈 Monitoring and Alerting
- **CI jobs**: `ci.yml` (lint-and-test, macos, coverage, prepare-build, build, fork-e2e-shard, fork-e2e, GitHub provider E2E at `:233`, windows at `:279`).
- **Other workflows** (7 files in `.github/workflows/`): `agent-context-budget.yml` (always-loaded text against main), `agent-wait-budget.yml` (processes a hook or pull makes the agent wait on, first and second run, counts not time), `code-erosion.yml`, `codex-review-on-assign.yml`, `model-prices.yml` (weekly), `release.yml`, `website.yml`.
- **Agent wait budget**: counts processes and files in a world; it is the source of the first-run and second-run numbers in PRs (`scripts/agent-wait-budget.ts`, header comment lines 2-5).
- **Ledger**: the verify ledger reports any run that reached the real HOME or the checkout (`scripts/verify/ledger.ts:419`, `AGENTS.md` "Ways to hurt yourself").
- No runtime alerting.

## 🐛 Common Issues and Troubleshooting
1. **"make a new world" warning from `doctor`.** The checkout moved after the world was built. Create a new world; the old one tests an old build (`scripts/verify/verify.ts:32`).
2. **World creation fails on Windows.** `createWorld` refuses on Windows (`scripts/verify/world.ts:362`). Say so in the PR; Windows is covered by the subset in CI only (`ci.yml:302`).
3. **E2E runs against a stale `dist/`.** `pretest:e2e` rebuilds before `test:e2e` (`package.json:46`); running the E2E config directly does not.
4. **Lint passes locally, fails in CI on docs.** `check-docs` runs as part of `npm run lint` (`package.json:51`); a generated page must be regenerated with `node scripts/check-docs.mjs --write`.
5. **A new `teamai/*` rule has no proof it fires.** Each rule has a test beside it, for example `oxlint-plugin-teamai/rules/remove-delivered.js` with `remove-delivered.test.ts` (`oxlint-plugin-teamai/rules/`). Add a fixture case there, not a per-command E2E file.
6. **Tests pass once and fail in CI.** CI retries a failing test once (`vitest.config.ts:36`). Check the log for the retry before assuming flakiness.
7. **`world.json` lock error after 30 s.** A live holder of the lock is still writing; `rewriteLocked` names it (`scripts/verify/world.ts:514`).
8. **Docs check `anchors` fails.** A Markdown `#fragment` link to a `.md` file must match a heading or an explicit id in that file; `scripts/doc-checks/anchors.ts:141-146` reports the rest (listed in `CHECKS`, `scripts/check-docs.ts:11`).

## 📝 Document Change Log
### v1.0 (2026-11-28)
- ✅ **Added**: initial version, component C13 (Dev and Verification), generated from code at the baseline below.

> Code baseline: 56fabd9e8e7493efc140133ed095131e6ef26f8f (main)
