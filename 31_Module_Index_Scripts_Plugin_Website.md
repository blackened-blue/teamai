# 31. Module Index: scripts, oxlint plugin, website, root configs
<!-- search-anchor: Module Index: scripts, oxlint plugin, website, root configs, package.json, oxlint-plugin-teamai/tsconfig.json, scripts/agent-wait-budget.ts, scripts/agent-wait-preload.cjs, scripts/backfill-contributors.ts, scripts/codemods/1304-move-drivers.mjs, scripts/mock-teamai-server.mjs, scripts/tool-support.ts, scripts/doc-checks/readme-matrix.ts, scripts/doc-checks/workflow-docs-examples.ts, defineConfig, noForbiddenTermInSymbolNamesRule, NOT_YET_MOVED, SHIPPED_ONLY, node_modules, WINDOWS_TESTS, readMarkdown, runOn, definePlugin, ruleHarness, LEFT_WRITES, SKILL_IMPORTS -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md) (chapter 4, components C1 to C13)

## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Files in scripts, oxlint-plugin-teamai, website and root configs. |
| **Architecture layer** | As assigned per file in the table |
| **Upstream components** | Callers are listed per module where the code shows them; see the component documents |
| **Downstream components** | See each file's role and export in the table |
| **Code entry** | The main export cited per row |
| **Core mechanisms** | Not applicable as a summary; see the file rows |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | See the component documents for each file's data |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



**Scope:** `scripts/` (all `.ts`, `.mjs`, `.js`, `.cjs` files, including `scripts/verify/` and `scripts/doc-checks/`), `oxlint-plugin-teamai/` (non-test source and rule files), `website/` (build and source files, not assets), and the root `tsup.config.ts`, `vitest*.config.ts`, and the `scripts` section of the root `package.json`.
**Commit:** `56fabd9e8e7493efc140133ed095131e6ef26f8f` (branch `main`).
**Files covered:** 140 (138 source and config files, plus `oxlint-plugin-teamai/tsconfig.json` and the root `package.json`). Test files, `node_modules`, `dist`, docs, and data files are excluded (see Not verified).
**Path base:** citations are relative to the repository root `/Users/blackened-blue/Desktop/codespaces/teamai-cli/`.
**Component key:** C13 = Dev and verification (scripts, lint plugin, root configs). Website = the standalone public site, separate from the CLI components.

## Root configuration

| File | Role | Main exports or entry | Component | Citation |
|---|---|---|---|---|
| `tsup.config.ts` | Builds the CLI bundle: one entry per executable, plus an ASCII-only output plugin that keeps startup fast. | default `defineConfig` | C13 | `tsup.config.ts:48` |
| `vitest.config.ts` | Default unit-test config: include globs, setup files, env scrub, one retry on CI, coverage. | default `defineConfig` | C13 | `vitest.config.ts:3` |
| `vitest.e2e.config.ts` | E2E test config: e2e globs, OpenCode preparation and retried-test reporting in global setup. | default `defineConfig` | C13 | `vitest.e2e.config.ts:3` |
| `vitest.windows.config.ts` | Windows CI config that reuses the base config and limits it to the `WINDOWS_TESTS` list. | default `defineConfig` | C13 | `vitest.windows.config.ts:5` |
| `package.json` (scripts section only) | npm script entry points: build, verify, verify:world, test, test:e2e, typecheck, lint (oxlint plus `check-docs`), release. | `scripts` | C13 | `package.json:40` |

## website/

| File | Role | Main exports or entry | Component | Citation |
|---|---|---|---|---|
| `website/build.mjs` | Clears `dist/`, then copies `index.html`, `styles.css`, `assets` and `use-cases` into it. | top-level script | Website (separate) | `website/build.mjs:13` |
| `website/index.html` | Static one-page landing site: hero, section navigation, links to the GitHub documentation. | HTML document | Website (separate) | `website/index.html:1` |
| `website/package.json` | Private ESM manifest; `build` runs `node build.mjs`, `test` runs `node --test test.mjs`. | `scripts` | Website (separate) | `website/package.json:6` |
| `website/styles.css` | Stylesheet: dark colour tokens on `:root`, header, hero and wrapping layout. | `:root` tokens | Website (separate) | `website/styles.css:1` |

## scripts/ (top level)

| File | Role | Main exports or entry | Component | Citation |
|---|---|---|---|---|
| `scripts/agent-context-budget.mjs` | Wrapper: registers the TypeScript loader and runs `agent-context-budget.ts`. | top-level import | C13 | `scripts/agent-context-budget.mjs:5` |
| `scripts/agent-context-budget.ts` | Reports how much text teamai's defaults put in agent context (always, progressive disclosure, hook events), with `--compare`. | `measureAgentContext`, `compareAgentContext` | C13 | `scripts/agent-context-budget.ts:84` |
| `scripts/agent-wait-budget.mjs` | Wrapper: calls `main()` from `agent-wait-budget.ts` with argv and sets the exit code. | top-level call | C13 | `scripts/agent-wait-budget.mjs:7` |
| `scripts/agent-wait-budget.ts` | Measures the processes and file writes a hook or pull makes an agent wait on, first and second run, compared with main. | `main`, `measureAgentWait`, `compareAgentWait` | C13 | `scripts/agent-wait-budget.ts:853` |
| `scripts/agent-wait-preload.cjs` | Node `--require` preload that logs process starts, spawns and fs calls to a JSONL file for the wait budget. | top-level guard | C13 | `scripts/agent-wait-preload.cjs:8` |
| `scripts/backfill-contributors.ts` | One-time script: writes `CONTRIBUTORS` files for team skills from git log authors. | top-level loop | C13 | `scripts/backfill-contributors.ts:36` |
| `scripts/check-docs.mjs` | Wrapper that runs `check-docs.ts`. | top-level import | C13 | `scripts/check-docs.mjs:5` |
| `scripts/check-docs.ts` | Documentation check runner: regenerates the command reference and tool-support pages (`--write`), then runs the doc-checks. | top-level check loop | C13 | `scripts/check-docs.ts:52` |
| `scripts/ci-recipe.ts` | Parses GitHub Actions yaml fences on docs pages and returns their `run:` commands. | `ciRecipesOf`, `runCommandsOf` | C13 | `scripts/ci-recipe.ts:18` |
| `scripts/codemods/1304-move-drivers.mjs` | One-time codemod: moves the local driver and place helpers, rewrites relative imports, checks every specifier still resolves. | top-level script | C13 | `scripts/codemods/1304-move-drivers.mjs:11` |
| `scripts/command-table.ts` | Loads the real CLI Commander table without running command actions. | `loadCommandTable` | C13 | `scripts/command-table.ts:2` |
| `scripts/commands-reference.ts` | Renders the generated command reference (`skill-data/core/references/commands.md`) from the command table. | `COMMANDS_REFERENCE_PATH`, `renderCommandsReference` | C13 | `scripts/commands-reference.ts:17` |
| `scripts/doc-check.ts` | `check(name, run)` helper: runs one doc check, prints its name on failure, sets the exit code. | `check` | C13 | `scripts/doc-check.ts:2` |
| `scripts/glossary-avoid.ts` | Finds quoted glossary "Avoid" spellings in prose docs and resources. | `GLOSSARY_PATH`, `avoidSpellings`, `findAvoidSpellings` | C13 | `scripts/glossary-avoid.ts:4` |
| `scripts/mock-teamai-server.mjs` | Standalone local mock of the teamai HTTP backend (report, sync, ack, zip download) for dev-box testing. | top-level `server.listen` | C13 | `scripts/mock-teamai-server.mjs:119` |
| `scripts/model-prices.ts` | Converts LiteLLM price data to teamai's model price catalog (USD per million tokens) and describes changes. | `catalogFromLiteLlm`, `parseCatalog`, `formatCatalog` | C13 | `scripts/model-prices.ts:125` |
| `scripts/model-routes-e2e.mjs` | End-to-end check of `teamai models` routes for the git, gitlab and github providers against `dist/index.js`. | top-level provider loop | C13 | `scripts/model-routes-e2e.mjs:32` |
| `scripts/tool-support.ts` | Renders the generated tool support pages (en and zh-CN) from the `TOOLS` descriptor. | `TOOL_SUPPORT_PAGES`, `renderToolSupportPage` | C13 | `scripts/tool-support.ts:17` |
| `scripts/typescript-loader.mjs` | Node module hooks: maps `.js` imports to `.ts` and transpiles `.ts` with esbuild for the scripts. | `resolve`, `load` | C13 | `scripts/typescript-loader.mjs:5` |
| `scripts/update-model-prices.mjs` | Wrapper that runs `update-model-prices.ts`. | top-level import | C13 | `scripts/update-model-prices.mjs:5` |
| `scripts/update-model-prices.ts` | Refreshes `src/token-usage/model-prices.json` from the latest LiteLLM commit; writes only when a price changed. | top-level fetch | C13 | `scripts/update-model-prices.ts:33` |
| `scripts/verify.mjs` | Wrapper for the verify harness: registers the TypeScript loader, imports `verify/verify.ts`. | top-level import | C13 | `scripts/verify.mjs:5` |

## scripts/doc-checks/

| File | Role | Main exports or entry | Component | Citation |
|---|---|---|---|---|
| `scripts/doc-checks/anchors.ts` | Checks that markdown links to headings and explicit anchors in docs and skill-data resolve. | top-level loop over files | C13 | `scripts/doc-checks/anchors.ts:108` |
| `scripts/doc-checks/double-encoded-utf8.ts` | Fails on UTF-8 that was encoded twice (mojibake) under `docs/` and `skill-data/`. | `check` | C13 | `scripts/doc-checks/double-encoded-utf8.ts:26` |
| `scripts/doc-checks/driver-can.ts` | Checks that `docs/dev/workflow-engine.md` names every engine-only `DriverCan` key the source adds. | `check` | C13 | `scripts/doc-checks/driver-can.ts:24` |
| `scripts/doc-checks/glossary-terms.ts` | Fails when prose uses a quoted glossary "Avoid" spelling. | `check` | C13 | `scripts/doc-checks/glossary-terms.ts:4` |
| `scripts/doc-checks/lint-rules-readme.ts` | Checks `oxlint-plugin-teamai/README.md` has one row per registered rule and none for unknown rules. | `check` | C13 | `scripts/doc-checks/lint-rules-readme.ts:31` |
| `scripts/doc-checks/read-markdown.ts` | `readMarkdown` helper: reads a file and normalises CRLF line endings. | `readMarkdown` | C13 | `scripts/doc-checks/read-markdown.ts:4` |
| `scripts/doc-checks/readme-matrix.ts` | Checks the README tool matrix lists every shipped tool and column. | `check` | C13 | `scripts/doc-checks/readme-matrix.ts:97` |
| `scripts/doc-checks/skill-commands-exist.ts` | Checks every `teamai` command written in `skill-data/` exists in the CLI command table. | `check` | C13 | `scripts/doc-checks/skill-commands-exist.ts:149` |
| `scripts/doc-checks/skill-content.ts` | Checks served skill content: frontmatter names, stub `allowed-tools`, quoting of `{SKILL_DIR}`, no Chinese text, transition table. | `check` | C13 | `scripts/doc-checks/skill-content.ts:13` |
| `scripts/doc-checks/team-wiki-codebase-skill.ts` | Checks the packaged team-wiki codebase skill files and the commands they require. | `check` | C13 | `scripts/doc-checks/team-wiki-codebase-skill.ts:28` |
| `scripts/doc-checks/workflow-docs-examples.ts` | Checks workflow, scorer and benchmark guide examples against the shipped definitions and the CLI's id formats. | `check` | C13 | `scripts/doc-checks/workflow-docs-examples.ts:319` |

## scripts/verify/

| File | Role | Main exports or entry | Component | Citation |
|---|---|---|---|---|
| `scripts/verify/doctor.ts` | Doctor probes: host command versions, sandbox provider readiness, each tool's cheapest model, key presence (`doctor --drivers`). | `probeHostCommand`, `doctorDrivers` | C13 | `scripts/verify/doctor.ts:20` |
| `scripts/verify/help.ts` | Help text for the verify harness: the basic page and one page per topic. | `helpFor` | C13 | `scripts/verify/help.ts:137` |
| `scripts/verify/instances.ts` | Lists the tool instances an install under a world's HOME declares, and records them for the ledger. | `toolInstancesIn`, `installInstances` | C13 | `scripts/verify/instances.ts:26` |
| `scripts/verify/ledger.ts` | Writes a world's `LEDGER-<n>.md`: what its runs left, with LEAK and NOT OBSERVED verdicts. | `runLedger`, `ledgerRules` | C13 | `scripts/verify/ledger.ts:798` |
| `scripts/verify/leftovers.ts` | Attributes leftover processes, containers and sandboxes to a world (own, other, unrelated) and plans cleanup. | `attributeLeftover`, `planCleanup` | C13 | `scripts/verify/leftovers.ts:57` |
| `scripts/verify/members.ts` | Member setup in a world: own HOME, project clone, TMPDIR, host or container machine. | `addMember`, `ensureOrigin`, `removeMachines` | C13 | `scripts/verify/members.ts:171` |
| `scripts/verify/observer.ts` | Watches the sandboxes a world's commands create and judges their environment without recording values. | `startObserver`, `attemptsObserved` | C13 | `scripts/verify/observer.ts:236` |
| `scripts/verify/reap.ts` | The `reap` verb: lists Vercel sandboxes teamai made, deletes world-owned or named ones on `--delete`. | `reap`, `judgeRemote` | C13 | `scripts/verify/reap.ts:67` |
| `scripts/verify/secrets.ts` | Keys passed with `--pass`, and redaction of secrets in world output and the ledger. | `worldRedactor`, `passedKeys`, `ledgerRedactor` | C13 | `scripts/verify/secrets.ts:28` |
| `scripts/verify/shipped-homes.ts` | Finds homes under a world's HOME where a shipped tool moved, and records them for the ledger. | `movedShippedHomes`, `recordShippedHomes` | C13 | `scripts/verify/shipped-homes.ts:37` |
| `scripts/verify/target.ts` | `runOn`: runs a command as the world or a member with an environment built from nothing, logging its output. | `runOn`, `parseTarget`, `captureOn` | C13 | `scripts/verify/target.ts:114` |
| `scripts/verify/verify.ts` | CLI entry of the verify harness: dispatches the verbs listed in its help (world, doctor, teamai, sh, ledger, cleanup, dir). | top-level `try` running `main` (`main` at line 89) | C13 | `scripts/verify/verify.ts:194` |
| `scripts/verify/world.ts` | A world: an isolated run directory with a project, a bare team repo, the packed install, its own HOME and TMPDIR. | `createWorld`, `runInWorld` | C13 | `scripts/verify/world.ts:361` |

## scripts/verify/leftovers/

| File | Role | Main exports or entry | Component | Citation |
|---|---|---|---|---|
| `scripts/verify/leftovers/containers.ts` | Leftover kind for teamai-labelled containers, networks and images on each container engine. | `containers` | C13 | `scripts/verify/leftovers/containers.ts:111` |
| `scripts/verify/leftovers/places.ts` | Leftover kind for attempt places teamai's records show as open, and sandboxed attempts no observer read. | `places` | C13 | `scripts/verify/leftovers/places.ts:39` |
| `scripts/verify/leftovers/processes.ts` | Leftover kind for processes whose cwd or arguments name a world path (ps and lsof on macOS, /proc on Linux). | `processes` | C13 | `scripts/verify/leftovers/processes.ts:89` |
| `scripts/verify/leftovers/remote.ts` | Leftover kind for Vercel sandboxes; reports NOT OBSERVED because only `reap` queries the remote service. | `remoteSandboxes` | C13 | `scripts/verify/leftovers/remote.ts:4` |
| `scripts/verify/leftovers/sbx.ts` | Leftover kind for sbx sandboxes and warm templates tied to a world's HOME. | `sbxLeftovers` | C13 | `scripts/verify/leftovers/sbx.ts:112` |

## oxlint-plugin-teamai/ (top level)

| File | Role | Main exports or entry | Component | Citation |
|---|---|---|---|---|
| `oxlint-plugin-teamai/index.js` | Plugin entry: `definePlugin` registers every `teamai/*` rule and the vendored anti-slop rules. | default `definePlugin` | C13 | `oxlint-plugin-teamai/index.js:56` |
| `oxlint-plugin-teamai/utils.js` | Shared rule helpers: path scoping, workspace and manifest lookup, the tool-family pattern and the process-starter list. | `FAMILY`, `PROCESS_STARTERS`, `lintedPath` | C13 | `oxlint-plugin-teamai/utils.js:10` |
| `oxlint-plugin-teamai/failure-codes.js` | Reads the known workflow failure codes from TypeScript source arrays and the protocol string constants. | `KNOWN_FAILURE_CODES`, `PROTOCOL_STRING_CONSTANTS` | C13 | `oxlint-plugin-teamai/failure-codes.js:44` |
| `oxlint-plugin-teamai/fs-calls.js` | Recognises fs module calls (imports, require, dynamic import, member access) for the read and write rules. | `FS`, `fsFunctionOf` | C13 | `oxlint-plugin-teamai/fs-calls.js:6` |
| `oxlint-plugin-teamai/imports.js` | Import-analysis helpers used by many rules. | `importVisitors`, `namesExport`, `reachesSource` | C13 | `oxlint-plugin-teamai/imports.js:93` |
| `oxlint-plugin-teamai/test/harness.ts` | Test helper: `ruleHarness` runs one teamai rule through real oxlint on fixtures. (Test support, included because it is not a `*.test` file.) | `ruleHarness`, `lintWithOptions` | C13 | `oxlint-plugin-teamai/test/harness.ts:24` |
| `oxlint-plugin-teamai/tsconfig.json` | Type-check config for the plugin: `checkJs` over `.js` and `.ts`, extends the root config. | JSON config | C13 | `oxlint-plugin-teamai/tsconfig.json:2` |

## oxlint-plugin-teamai/anti-slop/ (vendored generic rules)

| File | Role | Main exports or entry | Component | Citation |
|---|---|---|---|---|
| `anti-slop/index.ts` | Maps the generic anti-slop rule names to their definitions, for the plugin to register. | `antiSlopRules` | C13 | `oxlint-plugin-teamai/anti-slop/index.ts:21` |
| `anti-slop/rules/no-array-filter-map.ts` | Reports adjacent eager `filter` and `map` passes on known arrays; prefers iterator helpers or one pass. | `noArrayFilterMapRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-array-filter-map.ts:6` |
| `anti-slop/rules/no-chained-type-assertions.ts` | Bans chained `as` or angle-bracket assertions unless every link is a `const` assertion. | `noChainedTypeAssertionsRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-chained-type-assertions.ts:54` |
| `anti-slop/rules/no-conditional-empty-object-spread.ts` | Bans spreading a conditional empty object to omit fields. | `noConditionalEmptyObjectSpreadRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-conditional-empty-object-spread.ts:26` |
| `anti-slop/rules/no-known-value-widening.ts` | Reports a value with known evidence widened to a broad type (object, record, unknown). | `noKnownValueWideningRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-known-value-widening.ts:271` |
| `anti-slop/rules/no-module-mocking.ts` | Bans `vi`/`jest` module mocking (`doMock`, `mock`, `unstable_mockModule`). | `noModuleMockingRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-module-mocking.ts:58` |
| `anti-slop/rules/no-object-parameters.ts` | Bans the broad `object` type in function parameters, including local aliases to it. | `noObjectParametersRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-object-parameters.ts:24` |
| `anti-slop/rules/no-reduce-accumulator-copy.ts` | Reports a `reduce` or `reduceRight` accumulator copied into a new value at each step. | `noReduceAccumulatorCopyRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-reduce-accumulator-copy.ts:68` |
| `anti-slop/rules/no-reflect-apply.ts` | Bans `Reflect.apply`. | `noReflectApplyRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-reflect-apply.ts:6` |
| `anti-slop/rules/no-reflect-get.ts` | Bans `Reflect.get`. | `noReflectGetRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-reflect-get.ts:6` |
| `anti-slop/rules/no-runtime-typeof.ts` | Bans runtime `typeof` checks that narrow undecoded input; option `allowInTypeGuards`. | `noRuntimeTypeofRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-runtime-typeof.ts:36` |
| `anti-slop/rules/no-shape-in-symbol-names.ts` | Bans the substring "shape" in symbol names (rule `no-shape-in-symbol-names`, export `noForbiddenTermInSymbolNamesRule`). | `noForbiddenTermInSymbolNamesRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-shape-in-symbol-names.ts:18` |
| `anti-slop/rules/no-unknown-parameters.ts` | Bans `unknown`-typed parameters, except `cause` and type-predicate subjects. | `noUnknownParametersRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-unknown-parameters.ts:28` |
| `anti-slop/rules/no-unknown-returns.ts` | Bans explicit `unknown` or `Promise<unknown>` return types. | `noUnknownReturnsRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-unknown-returns.ts:21` |
| `anti-slop/rules/no-unknown-type-aliases.ts` | Bans type aliases that resolve to `unknown`. | `noUnknownTypeAliasesRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-unknown-type-aliases.ts:12` |
| `anti-slop/rules/no-unsafe-dictionary-type.ts` | Reports open dictionary types with broad keys or unsafe values. | `noUnsafeDictionaryTypeRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-unsafe-dictionary-type.ts:105` |
| `anti-slop/rules/no-widen-then-assert.ts` | Reports a value widened to a broad type and then asserted back to a narrow one. | `noWidenThenAssertRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/no-widen-then-assert.ts:315` |
| `anti-slop/rules/require-readable-spacing.ts` | Requires blank-line padding around declarations and control blocks, through the vendored padding rule. | `requireReadableSpacingRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/require-readable-spacing.ts:71` |
| `anti-slop/rules/require-safety-comment-for-type-assertion.ts` | Requires a `SAFETY:` comment before a type assertion. | `requireSafetyCommentForTypeAssertionRule` | C13 | `oxlint-plugin-teamai/anti-slop/rules/require-safety-comment-for-type-assertion.ts:82` |
| `anti-slop/shared/array-method.ts` | AST helpers that recognise array receivers and method names by scope. | `unwrapArrayExpression`, `arrayMethodTarget`, `isKnownArrayExpression` | C13 | `oxlint-plugin-teamai/anti-slop/shared/array-method.ts:4` |
| `anti-slop/shared/dictionary-types.ts` | Builds the type environment and classifies dictionary and widening targets for two rules. | `createTypeEnvironment`, `classifyUnsafeDictionary` | C13 | `oxlint-plugin-teamai/anti-slop/shared/dictionary-types.ts:57` |
| `anti-slop/shared/function-parameters.ts` | Helpers for parameter annotations, binding names and unknown content. | `containsUnknownType`, `functionParameterBindingName` | C13 | `oxlint-plugin-teamai/anti-slop/shared/function-parameters.ts:6` |
| `anti-slop/shared/lexical-type-parameters.ts` | Collects type parameter names in lexical scope that can shadow module aliases. | `lexicalTypeParameterNames` | C13 | `oxlint-plugin-teamai/anti-slop/shared/lexical-type-parameters.ts:35` |
| `anti-slop/shared/reflect-method.ts` | Tests whether a call is one method on the global `Reflect` object. | `isGlobalReflectMethodCall` | C13 | `oxlint-plugin-teamai/anti-slop/shared/reflect-method.ts:13` |
| `anti-slop/shared/scope.ts` | Resolves an identifier to its variable by walking scopes upward. | `resolveVariable` | C13 | `oxlint-plugin-teamai/anti-slop/shared/scope.ts:4` |
| `anti-slop/shared/type-alias-resolution.ts` | Builds the per-program type-alias environment and resolves aliases for the type rules. | `createTypeAliasEnvironment`, `resolvedTypeMatches` | C13 | `oxlint-plugin-teamai/anti-slop/shared/type-alias-resolution.ts:117` |
| `anti-slop/vendor/eslint-stylistic/padding-line-ast.ts` | Local replacements for the ESLint Stylistic AST helpers the vendored padding rule uses. | `LINEBREAKS`, `isFunction` | C13 | `oxlint-plugin-teamai/anti-slop/vendor/eslint-stylistic/padding-line-ast.ts:7` |
| `anti-slop/vendor/eslint-stylistic/padding-line-between-statements.ts` | Vendored ESLint Stylistic `padding-line-between-statements`, adapted to TypeScript. | default `createPaddingLineRule` | C13 | `oxlint-plugin-teamai/anti-slop/vendor/eslint-stylistic/padding-line-between-statements.ts:612` |
| `anti-slop/vendor/eslint-stylistic/padding-line-options.d.ts` | Generated type declarations for the padding rule options (header says do not edit). | `PaddingType`, `StatementMatcher` | C13 | `oxlint-plugin-teamai/anti-slop/vendor/eslint-stylistic/padding-line-options.d.ts:5` |

## oxlint-plugin-teamai/rules/

| File | Role | Main exports or entry | Component | Citation |
|---|---|---|---|---|
| `rules/attempt-abort.js` | Forbids a caller under `src/workflow` from listening for an attempt's abort, since `AttemptRun` owns the signal. | default rule | C13 | `oxlint-plugin-teamai/rules/attempt-abort.js:43` |
| `rules/attempt-marker-reads.js` | Only the marker modules may read `TEAMAI_WORKFLOW_ATTEMPT` from an env; others use `markedAttempt`. | `MARKER_READERS`, `isAttemptMarkerReadChecked` | C13 | `oxlint-plugin-teamai/rules/attempt-marker-reads.js:12` |
| `rules/attempt-reattach.js` | Under `src/workflow`, a runtime reattach must go through the attempt's `reattached()`. | default rule | C13 | `oxlint-plugin-teamai/rules/attempt-reattach.js:32` |
| `rules/attempt-result-writes.js` | An attempt's result file is written only through `AttemptResult.write`, which masks secrets first. | default rule | C13 | `oxlint-plugin-teamai/rules/attempt-result-writes.js:33` |
| `rules/config-load-options.js` | Config-loading calls must pass an explicit `dryRun` policy so previews do not migrate files. | default rule | C13 | `oxlint-plugin-teamai/rules/config-load-options.js:34` |
| `rules/configured-tool-paths.js` | A tool's configured path fields must be resolved with `locate()`, not joined by hand. | default rule | C13 | `oxlint-plugin-teamai/rules/configured-tool-paths.js:37` |
| `rules/family-facts.js` | Keeps tool-family packages and facts modules to data and readers; computes the startup entries. | `FACTS_FILES`, `startupEntries`, `isFactsModule` | C13 | `oxlint-plugin-teamai/rules/family-facts.js:13` |
| `rules/git-exit-code.js` | Flags a raw git call whose answer is only its exit code (`diff --quiet`, `merge-base --is-ancestor` and similar); the header says such calls need `gitAnswer`. | default rule | C13 | `oxlint-plugin-teamai/rules/git-exit-code.js:114` |
| `rules/home-env.js` | Bans reading `process.env.HOME` directly; use `getUserHome` from `@teamai/shared/home`. | default rule | C13 | `oxlint-plugin-teamai/rules/home-env.js:9` |
| `rules/launch-env.js` | Keeps each `TEAMAI_` launch variable spelled only in its owning module, and out of runtime packages. | default rule | C13 | `oxlint-plugin-teamai/rules/launch-env.js:22` |
| `rules/launch-through-workflows.js` | Restricts tool-launching imports to `src/workflow` and the runtime packages that launch tools. | `ALLOWED`, `LAUNCHERS`, `TOOL_EXECUTABLES` | C13 | `oxlint-plugin-teamai/rules/launch-through-workflows.js:7` |
| `rules/launcher-conformance.js` | Keeps every `ToolLauncher` made only in an adapter the conformance suite runs on; bans casts that forge the brand. | default rule | C13 | `oxlint-plugin-teamai/rules/launcher-conformance.js:49` |
| `rules/learnings-root.js` | Bans rebuilding a learnings root path by hand; use `learningsRoots(localConfig)`. | default rule | C13 | `oxlint-plugin-teamai/rules/learnings-root.js:5` |
| `rules/mock-source.js` | Requires a test to mock a module where it is defined, not through a module that only re-exports it. | default rule | C13 | `oxlint-plugin-teamai/rules/mock-source.js:49` |
| `rules/no-low-value-comments.js` | Rejects comments that restate the code, keep commented-out code, or narrate tests (adapted from t3code). | default rule | C13 | `oxlint-plugin-teamai/rules/no-low-value-comments.js:32` |
| `rules/no-provider-merge.js` | Providers and workflow delivery may find or create pull requests, never merge, accept or auto-merge them. | default rule | C13 | `oxlint-plugin-teamai/rules/no-provider-merge.js:8` |
| `rules/opencode-major.js` | Bans a number literal for the OpenCode major version outside the one place that decides it (`ASSUMED_OPENCODE_MAJOR`). | default rule | C13 | `oxlint-plugin-teamai/rules/opencode-major.js:70` |
| `rules/package-boundaries.js` | Enforces which workspace packages may import which (tool families, providers, runtimes, launch library, protocol). | default rule | C13 | `oxlint-plugin-teamai/rules/package-boundaries.js:108` |
| `rules/piped-git.js` | Flags a script that pipes a git command into another, since a failing git then reads as an empty answer. | default rule | C13 | `oxlint-plugin-teamai/rules/piped-git.js:36` |
| `rules/process-reads.js` | A module that reads `/proc` must call `tellProcessRead`, so the agent wait budget counts it on Linux. | default rule | C13 | `oxlint-plugin-teamai/rules/process-reads.js:37` |
| `rules/readline-error.js` | Requires an `error` listener on each readline interface or its input stream. | default rule | C13 | `oxlint-plugin-teamai/rules/readline-error.js:140` |
| `rules/recursive-readdir.js` | Bans recursive `readdir`/`opendir`; use `entriesUnder`. `NOT_YET_MOVED` holds per-file counts that only fall. | `NOT_YET_MOVED`, default rule | C13 | `oxlint-plugin-teamai/rules/recursive-readdir.js:20` |
| `rules/regular-file-reads.js` | Reads in production source must go through helpers that refuse FIFOs and devices. | `isReadChecked`, default rule | C13 | `oxlint-plugin-teamai/rules/regular-file-reads.js:28` |
| `rules/remove-delivered.js` | Delivered copies in `src/pull.ts` and `src/resources/` are deleted with `removeDelivered`, not a bare remove. | default rule | C13 | `oxlint-plugin-teamai/rules/remove-delivered.js:28` |
| `rules/rules-locate.js` | Rules activation in `src/resources/rules.ts` must locate rules, not MCP paths. | default rule | C13 | `oxlint-plugin-teamai/rules/rules-locate.js:6` |
| `rules/runtime-serve.js` | Runtimes serve protocol 1 only through the runtime kit: no runtime reads its own input lines. | default rule | C13 | `oxlint-plugin-teamai/rules/runtime-serve.js:48` |
| `rules/shipped-tool-ids.js` | Limits the shipped-only predicates `isToolId` and `isAgentToolId` to the files listed, with counts, in `SHIPPED_ONLY`. | `SHIPPED_ONLY`, `BASE_ID_COMPARISONS`, default rule | C13 | `oxlint-plugin-teamai/rules/shipped-tool-ids.js:16` |
| `rules/signal-owner.js` | Bans `process.kill` outside the owner; signals go through `signalPid`, `signalGroup` or `signalChild`. | `OWNER`, `NOT_A_CHILD`, default rule | C13 | `oxlint-plugin-teamai/rules/signal-owner.js:8` |
| `rules/spawn-command.js` | Bans importing `cross-spawn`; processes start through `spawnCommand` from `@teamai/shared/exec`. | default rule | C13 | `oxlint-plugin-teamai/rules/spawn-command.js:44` |
| `rules/step-path-writes.js` | Writes in production source must go through the regular-file helpers; per-file counts come from `step-path-writes.left.json`. | `LEFT_WRITES`, `isWriteChecked`, default rule | C13 | `oxlint-plugin-teamai/rules/step-path-writes.js:31` |
| `rules/suppression-reason.js` | Requires every lint or TypeScript suppression comment to give a reason (adapted from t3code). | default rule | C13 | `oxlint-plugin-teamai/rules/suppression-reason.js:11` |
| `rules/test-seams.js` | A package test reaches code only through the module it is named after, `src/testing/`, or the package exports. | default rule | C13 | `oxlint-plugin-teamai/rules/test-seams.js:31` |
| `rules/tool-facts.js` | Per-tool facts live in tool-family descriptors; a table of tools must be keyed by every tool, or derive from a descriptor field. | default rule | C13 | `oxlint-plugin-teamai/rules/tool-facts.js:107` |
| `rules/tool-family-shape.js` | A tool family builds argv and reads output, never starts a process; its `index.ts` exports only `family`. | `familySource`, default rule | C13 | `oxlint-plugin-teamai/rules/tool-family-shape.js:12` |
| `rules/tool-home-env.js` | Restricts setting a tool's home variable (`CLAUDE_CONFIG_DIR`, `CODEX_HOME` and others) to `launch-registry.ts`. | `HOME_VARIABLES`, default rule | C13 | `oxlint-plugin-teamai/rules/tool-home-env.js:13` |
| `rules/tool-registry.js` | Reads the raw tool tables (`TOOLS`, `LAUNCH_ADAPTERS`, `ADAPTER_REGISTRY`, the built-in family lists) only through the registry. | default rule | C13 | `oxlint-plugin-teamai/rules/tool-registry.js:38` |
| `rules/uncached-entry.js` | What loads before the CLI compile cache may import only `node:` modules and files in `UNCACHED`. | `UNCACHED`, default rule | C13 | `oxlint-plugin-teamai/rules/uncached-entry.js:11` |
| `rules/unspawned-child.js` | Bans constructing, extending or calling `ChildProcess` on an object, since its `kill()` signals pid 0. | default rule | C13 | `oxlint-plugin-teamai/rules/unspawned-child.js:38` |
| `rules/untrusted-finish-git.js` | `commitWork` must be given an `untrustedGit`, so config a step planted in its checkout does not run on the host. | default rule | C13 | `oxlint-plugin-teamai/rules/untrusted-finish-git.js:70` |
| `rules/windows-tests.js` | Tests listed in `WINDOWS_TESTS` must avoid POSIX-only shells, shebangs, `chmod` and symlinks. | default rule | C13 | `oxlint-plugin-teamai/rules/windows-tests.js:23` |
| `rules/workflow-boundaries.js` | Import rules between `src/workflow` folders (drivers, place, fleet, steps, discovery) per `SKILL_IMPORTS`. | `SKILL_IMPORTS`, default rule | C13 | `oxlint-plugin-teamai/rules/workflow-boundaries.js:19` |
| `rules/workflow-failure-codes.js` | Each workflow failure code must be listed in `FAILURE_CODES` before a record emits it. | default rule | C13 | `oxlint-plugin-teamai/rules/workflow-failure-codes.js:6` |
| `rules/worktree-removal.js` | `git worktree remove` and `prune` may be called only by `removeWorktree` and the listed upstream calls. | `ALLOWED`, default rule | C13 | `oxlint-plugin-teamai/rules/worktree-removal.js:10` |
| `rules/yaml-parse.js` | YAML must be parsed with `parseYaml` from `@teamai/shared/yaml`, which returns JSON values. | default rule | C13 | `oxlint-plugin-teamai/rules/yaml-parse.js:22` |

## Not verified

- **No runtime checks.** Nothing was built, linted, tested or run. Rule behaviour comes from each file's header, `meta.docs.description`, messages and export names, not from running oxlint.
- **Partial reads of large files.** Only the first 60 lines (or the cited region) were read for: `scripts/verify/ledger.ts` (830 lines), `scripts/verify/world.ts` (755), `scripts/agent-wait-budget.ts` (890), `scripts/doc-checks/workflow-docs-examples.ts` (972), `scripts/doc-checks/readme-matrix.ts`, `scripts/tool-support.ts` (293), `scripts/verify/leftovers.ts` (428), the anti-slop shared files and the vendored padding rule (929 lines). Export names listed in the table come from `export` lines in the grep of the whole file, not from full reads.
- **Header-only reads.** `scripts/verify/leftovers/{containers,places,processes,remote,sbx}.ts`, `scripts/verify/members.ts` (only `addMember` is cited), `scripts/mock-teamai-server.mjs` (lines 60 to 100 unread), `website/index.html` (lines 30 onward) and `website/styles.css` (lines 15 onward) were read only to the header or the cited line.
- **Purposes taken from headers.** One-time scripts (`scripts/backfill-contributors.ts`, `scripts/codemods/1304-move-drivers.mjs`) are described as one-time from their headers. Whether anything still calls them was not checked.
- **Wiring not checked.** That `oxlint-plugin-teamai/index.js` registers each rule file in `rules/` (the list in its header was read, not diffed against the directory), that the `lint` script runs in CI, and that the vendored anti-slop rules are enabled in the root oxlint config.
- **Rule counts.** The `NOT_YET_MOVED`, `SHIPPED_ONLY`, `LEFT_WRITES` and `ALLOWED` lists are described as shrink-only allow-lists from their comments. Their current counts were not compared with the source files.
- **Excluded, by the scope rule.** `*.test.ts`, `*.test.mjs`, `website/test.mjs`; `website/README*.md`; `oxlint-plugin-teamai/README.md`; `oxlint-plugin-teamai/anti-slop/UPSTREAM.md` and `vendor/eslint-stylistic/UPSTREAM.md`; the data files `oxlint-plugin-teamai/rules/step-path-writes.left.json` and `oxlint-plugin-teamai/tool-ids.generated.json`; website assets; `node_modules` and `dist`. `scripts/agent-wait-preload.cjs` is included although its extension is not in the stated list. `oxlint-plugin-teamai/test/harness.ts` is included because it is a helper, not a `*.test` file.
- **Vendored code.** The anti-slop rules and the eslint-stylistic copy are summarised from their headers and exports; their upstream behaviour was not compared with the vendored text.
- **Naming mismatch.** `oxlint-plugin-teamai/anti-slop/rules/no-shape-in-symbol-names.ts` exports `noForbiddenTermInSymbolNamesRule`, which differs from its rule name; recorded in the table.
- **Purpose flagged unclear:** none. Every row has a stated role; where a body was not read, the role relies on the header and is listed above.
