# Completion log: docs 37 and 38

Source commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read and grep only: the repository, `~/.teamai` and the team repo were not written. Code citations were checked with the Read tool. Counts over whole data files came from a read-only script, and the entries below say so.

Scope: the unread ranges listed for these two documents in `_review/completion-log-37-43.md`.

## Doc 37 (WikiEngine, Benchmark, CI): completed for the listed ranges

Ranges read in this pass and added to the document:

- `src/wiki-engine/code-knowledge/extractors/scala.ts`: `:1-35`, `:67-204`, `:253-319`, `:361-469`. The file is now read in full. Added the component, interface, config and error rules, the import and selector parsing, package membership, and the declared-name rules.
- `src/wiki-engine/code-knowledge/ast/walk.ts`: `:1-42`, `:220-519`. The file is now read in full. Added the Swift visibility, member-name, binding and shadowing rules. Corrected a wrong claim: shadowed names are built once per file, not once per call.
- `ast/index.ts`: full file. Added the parse-skip rules, the edge rules, the stats and the fact form. The `TEAMAI_SKIP_AST` check runs before the cache.
- `ast/import-resolver.ts`: full file. Added the resolution order, candidate rules, existence check, and tsconfig walk and cache. Resolved the open call sites: `resolveImportSpecifier` is called from `ast/index.ts:119`, and `loadTsconfigPaths` only from `resolveImportSpecifier` (`:128`).
- `ast/merge-edges.ts`: full file. Added the dedupe and drop rules.
- `ast/adapt-code-facts.ts`: full file. Added the edge-to-fact mapping and the gap rules. Recorded that scoped `@scope/pkg` imports are reported as `UNRESOLVED_IMPORT`.
- `ast/call-resolver.ts`: full file. Added the binding map, bare and dotted callee rules, and weights.
- `ast/import-bindings.ts`: full file. Added the per-language binding parsing, specifier normalisation, type-only and export tests.
- `ast/module-scope.ts`: full file. Added the Swift module scope rule, index, member test and symbol lookup.
- `ast/parser-registry.ts`: full file. Added the failure rule: `initPromise` caches a rejected init, which is never retried in the process.
- Benchmark items: `src/dashboard/benchmarks.ts:25-109` (`readRecord` at `:49-62`, `readFiles` at `:68-93`); `src/workflow-commands.ts:1990-2020`, `:2044-2060` and `:2125-2140` (the three call sites at `:1999`, `:2049`, `:2139`); `src/benchmark/suite-cache.ts:186-216` (the `report` branch at `:202`); `src/resources/resolver.ts:50-60` (`ResourceDiagnostic.kind` is `'invalid' | 'note'`). Corrected a wrong claim: a schema failure at the dashboard reader is dropped silently, not reported.

Still `[not verified]` in doc 37, outside the listed ranges: `isDecidedByCheck` (`verdicts.ts:251`), `commitCacheOf` (`src/workflow/place/place.ts`), whether `withTeamRevision` catches the `teamai.yaml` throw (`team-without.ts:325-327`), the callers of `coveredSkillName` and `armSources`, and the wiki-engine callers found by grep only (`buildIndexHubOverlay`, `isManifestV2`, `buildConfidence`, `collectMultiRepo`, `supportedLanguages`).

## Doc 38 (Providers, Dashboard, Maintenance): partial

Completed in this pass:

- `src/token-usage/pricing.ts`: `:1-70` read in full. Added the `PricedTokens` shapes, the speed and tier rule, the one-hour cache-write rule, the cap on one-hour writes, and the no-discount note.
- `src/dashboard/styles.ts`: `:1-211` read in full. Added the cascade (later `:root` blocks at `:7`, `:68-69`, `:124-125`, `:136-137` override earlier tokens), the runtime theme source (`client.ts:541`), the breakpoints across the whole file with grep counts, and the `@supports` block.
- Corrected in the doc: the `<` escape in the locale injection is `<` (`dashboard-html.ts:13`), not a literal `<`.

Still partial:

- `src/token-usage/model-prices.json`: not read line by line (1288 lines). A read-only script over the whole file gives 1282 entries, all with numeric, non-negative base rates, and the optional-key counts. Rates were not compared with upstream.
- `src/dashboard/locales.ts`: not read line by line. A read-only script gives 1208 key-value pairs, no duplicate keys, no empty values, and 12 values with no CJK character. The translation wording was not reviewed.
- `readTokenUsage` format readers in `@teamai/tool-definitions` (the `FORMATS` targets): still `[not verified]`, as the doc notes.

## Files still partial after this pass

- Doc 38: `model-prices.json`, `locales.ts` (wording), and the tool-definitions format readers.
- Doc 37: no partial file among the listed ranges. Its out-of-range `[not verified]` tags are listed above.
