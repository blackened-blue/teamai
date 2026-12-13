# Completion log: partial-coverage notes in docs 37-43

Source commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (checked with `git rev-parse HEAD`). Read and grep only; the repository, `~/.teamai` and the team repo were not written. Every citation added in this pass was checked with the Read tool unless the entry says "grep" for a count.

Status terms: **completed** means the file's bodies are read end to end, apart from trivial helper tails named in the entry. **partial** means ranges remain unread; they are listed.

## Summary

- Completed: 10 files (7 in doc 37, 3 in doc 41).
- Partial: 40 files, with the ranges still unread listed below.
- Caller gaps closed without body reads: 8 tool-core modules in doc 42.

## Doc 37 (WikiEngine, Benchmark, CI)

Completed:
- `wiki-engine/code-knowledge/extractors/go.ts`: read `:1-151`. Added facts for components, interfaces, config, errors and relations, with the block rule.
- `extractors/java.ts`: read `:1-140`. Added facts, including the Spring annotation and property rules.
- `extractors/python.ts`: read `:9-133`. Added facts for components, interfaces, config, errors and relations. Unread: the `makeFact` tail (`:134-146`, an object constructor).
- `extractors/rust.ts`: read `:9-158`. Added facts. Unread: the last three lines of `makeFact`.
- `extractors/typescript.ts`: read `:9-116`. Added facts. Unread: `makeFact` tail (`:117-122`).
- `extractors/config.ts`: read `:1-76`. Added TOML and SQL facts. Every fact is EXTRACTED.
- `extractors/swift.ts`: read `:9-98` and `MODIFIER_PATTERN` `:89-95`. Added facts. Unread: `makeFact` tail (`:99-106`).

Partial:
- `extractors/scala.ts`: read `:36-66`, `:205-252`, `:320-360`. Added the resolution rules and the `resolveSymbolPath` failure behaviour. Unread: `:1-35`, `:67-204`, `:253-319`, `:361-469`.
- `ast/walk.ts`: read `:43-219` (`walkFile`). Added the behaviour and failure paths. Unread: `:1-42`, `:220-519` (Swift shadowing and member-name helpers).
- `ast/index.ts`, `ast/import-resolver.ts`, `ast/merge-edges.ts`, `ast/adapt-code-facts.ts`, `ast/call-resolver.ts`, `ast/import-bindings.ts`, `ast/module-scope.ts`, `ast/parser-registry.ts`: not re-read in this pass. The header of doc 37 lists the open `[not verified]` items.
- Benchmark items (`BenchmarkRunRecordSchema` reader in `src/dashboard/benchmarks.ts`, `workflow-commands.ts` call sites, `suite-cache.ts:202`): not traced in this pass.

Header: a "Coverage revision" paragraph was added to the Method section.

## Doc 38 (Providers, Dashboard, Maintenance)

Partial:
- `src/token-usage/model-prices.json`: header, first entries and the keys used by the pricing code. Added units, optional keys, the lookup and rate-choice rules (`pricing.ts:6`, `:9-15`, `:22`, `:30-34`, `:46-59`). Grep counts: about 1282 model entries. Unread: the rest of the 1288-line catalogue. Rates were not compared with upstream.
- `src/token-usage/pricing.ts`: read `:1-60`. Unread: `:61` to the end.
- `src/dashboard/styles.ts`: read `:2-3` and `:8`. Added the dark and light token lines and the breakpoints (1500, 1100, 760 px). Unread: `:4-7` and `:9-211`.
- `src/dashboard/locales.ts`: read `:2-3`. Added the message shape, the injection (`dashboard-html.ts:13`) and the `t()` use (`client.ts:20`, `:532`). Unread: the translations, not reviewed.
- `readTokenUsage` dispatch (`token-usage/index.ts:32-34`): read. The format readers in the tool-definitions package remain `[not verified]`.

## Doc 39 (Session Flow, Pkg)

Partial:
- `src/session-flow/sync.ts`: added `:284-290`, `:804-882`, `:884-967`, `:1064-1090`, `:1112-1116`, `:1188-1196`, `:1525-1730`. Facts added: the `%XX` move, the fold, delete, index rebuild and `rebuildAllIndexesLocked`. Unread: `:1323-1361`, `:1374-1437`, `:1442-1524`, `:1731-1769`, `:1775-1796`, `:1823-1853`, `:1858-1899`, `:1931-1965`, `:1972-1988`.
- `src/session-flow/session-cmd.ts`: added `:75-86`, `:261-310`, `:430-530`, `:778-858`, `:877-938`, `:515-530` (`archiveInto` start). Unread: `:531-547`, `:557-676` (archive loop body and commit path).
- `src/session-flow/session-migrate-cmd.ts`: added `:35-36`, `:40-482`, `:674-720`. Facts added: options, JSON refusals, selection, copy loop, return value, envelope. Unread: `:1-32`, `:37-39`, `:483-673` (the `--push` path).
- `src/session-flow/session-work.ts`: added `:80-130` and `:340-440`. Facts added: `judgedTranscript`, the team-skill capture lookup, `firstPrompt`, pinning and namespace helpers. Unread: `:1-79`, `:131-174`, `:189-222`, `:245-302`, `:326-339`.
- Cross-references resolved: `packages/shared/src/exec.ts:102-115` (`probeBinary`), `src/workflow/fleet/member.ts:56` and `:1001`, `src/workflow/drivers/local/local-driver.ts:1028`.

## Doc 40 (Scorers, Resources, Utils)

Partial:
- `src/resources/agents.ts`: added the writes (`:888-891`, `:1031-1045`), removal guard (`:1220-1240`), holds (`:1722-1737`, `:1784-1788`), `findTeamAgentFiles` and `listTeamAgentDirs` (`:1982-2112`), `copyRootField` (`:2118-2141`), ownership and origin (`:2381-2566`), and `updateJoycodeAgentIndex` (`:1881-1976`). Unread: `:201-887`, `:892-1030`, `:1047-1219`, `:1241-1629`, `:1641-1721`, `:1738-1783`, `:1789-1880`, `:1990-2095`, `:2142-2380`, `:2570-2707`.
- `src/resources/rules.ts`: added `readTeamRules` (`:1691-1743`), writes and throws (`:294-304`, `:484-509`, `:559`, `:600-603`, `:627-630`, `:1316-1319`), `reclaimReservedRuleCopies` (`:802-852`), `rulesReceivingTools` (`:1762-1768`), ownership and origin (`:1919-1956`) and `teamRulesContext` (`:2114-2120`). Unread: `:1-290`, `:305-483`, `:509-601`, `:603-628`, `:630-805`, `:853-1690`, `:1769-1918`, `:1968-2113`, `:2121-2176`.
- `src/resources/skills.ts`: added `:316-334`, `:428-523`, `:1080-1103`, `:1408-1426`. Unread: `:1-315`, `:334-427`, `:483-490`, `:524-552`, `:554-627`, `:656-1079`, `:1104-1407`, `:1427-1687`.
- `src/utils/git.ts`: added `:48`, `:188-190`, `:237`, `:327`, `:1821-1877`, `:2031-2060`. Unread: most of `:1-1820`, `:1878-2030`, `:2061-2456`.
- `src/utils/search-index.ts`: added `:50-107`, `:1047-1083`, `:1157-1158`, `:1294-1302`. Unread: `:108-138`, `:140-280`, `:281-1046`, `:1098-1156`, `:1159-1293`, `:1303-1356`, `:1358-1394`, `:1396-1589`.
- `src/utils/branch-worktree.ts`: added `:236-256`, `:480-571`, `:838-850`, `:1595-1614`. The refusal attribution was corrected. Unread: `:1-235`, `:257-479`, `:572-837`, `:851-1594`, `:1615` to the end.
- `src/scorers/cache.ts`: added `:36-59`, `:77-125`, `:340-391`. Unread: `:1-25`, `:27-35`, `:128-133`, `:135-142`, `:144-154`, `:156-229`, `:231-260`, `:262-290`, `:292-339`, `:392-414`.
- `src/utils/partition.ts`: added `:60-100`, `:170-178`. Unread: `:1-59`, `:101-169`, `:179` to the end.
- `src/scorers/run-judging.ts`, `src/scorers/score-subjects.ts`: not read in this pass; still not traced in full.

## Doc 41 (Packages, Core)

Completed:
- `packages/runtime-sandbox/src/this-machine.ts`: read `:1-15` in full.
- `packages/runtime-sandbox/src/provider-commands.ts`: read `:1-17` in full.
- `packages/runtime-sandbox/src/host-commands.ts`: read `:1-4` in full.

Partial:
- `packages/runtime-sandbox/src/judge.ts`: added `:28`, `:88-187` (`JUDGE_TOOLS`), `:223-264` (`judgeOf` and the refusals), `:299-350` (`FILTER_SCRIPT`). Unread: `:1-27`, `:29-87`, `:188-222`, `:265-298`.
- `packages/runtime-sandbox/src/providers/native.ts` and `vercel-copy.ts`, `planWarm`, `cliOf` and the paseo client: not re-read in this pass.

Header: a "Later revision" paragraph was added.

## Doc 42 (Tool Packages)

Caller gaps closed (each importer checked with Read; file bodies not re-read):
- `tool-core` `launch.ts`: consumers are `tool-definitions/src/registry.ts:2` and `runtime-tools/src/confined.ts:9`. The runtime that calls a family's `launch` function is still not traced.
- `tool-core` `instance.ts`: importers listed with line numbers (`tool-core/src/registry.ts:1`, `src/launch-registry.ts:4`, `src/tool-home.ts:8`, `src/tool-instances.ts:7`, `src/tool-registry.ts:1`).
- `tool-core` `registry.ts`: `src/tool-registry.ts:3`. The `providers/registry.ts` grep match was excluded as a different module.
- `tool-core` `reply.ts`: six importers (`runtime-tools`, `runtime-paseo`, `runtime-sandbox`, and root files).
- `tool-core` `step-usage.ts`: six importers (`runtime-paseo`, `runtime-t3`, `tool-launch`, `src/workflow/steps/prompt.ts`).
- `src/fake-cli.ts`: `tool-testing/src/conformance.ts:14`.
- `src/replay-transcript.ts`: `tool-testing/src/conformance.ts:15` and `:20`. Call sites inside `conformance.ts` not traced line by line.
- `src/conformance.ts`: 18 test files import `@teamai/tool-testing/conformance`; the examples were checked.
- Facts loader: `tool-definitions/src/facts.ts:2-5` and `tool-definitions/src/registry.ts:20`.

Partial: `fake-agent.ts` callers (grep found only comments); `fakeAgent` importers.

Header: the Method paragraph records the revision.

## Doc 43 (Scripts, Plugin, Website)

Partial:
- `scripts/doc-checks/workflow-docs-examples.ts`: added `:39-57`, `:103-124`, `:177-195`, `:197`, `:230-246`, `:250`, `:279-317`, `:372-376`, `:745-771`, `:876-897`. Unread: `:40-41`, `:58-102`, `:124-176`, `:203-229`, `:238-242`, `:247-249`, `:251-278`, `:317-372`, `:377-744`, `:787-875` beyond the header, `:897-972` except `:940`.
- `scripts/verify/ledger.ts`: added `:441`, `:244`, `:320`, `:490-519`, `:785-830`. Unread: `:1-243`, `:245-319`, `:321-489`, `:520-784`.
- `scripts/verify/leftovers.ts`: added `:365-428`, `:370-377`. Unread: `:83-364`, and the bodies of `attributeLeftover` (`:57`) and `worldTier` (`:82`).
- `scripts/verify/observer.ts`: added `:55-93`, `:168-186`, `:236-247`, `:356-377`. Unread: `:1-54`, `:94-167`, `:187-235`, `:248-355`, `:378-438`.
- `scripts/verify/world.ts`: not re-read in this pass.
- `scripts/mock-teamai-server.mjs`: added `:58-101` (routes and auth). Unread: `:1-57`, `:102-123`.
- `website/styles.css`: added `:104-123` (media queries). Unread: `:41-103`.
- Not re-read in this pass: `scripts/doc-checks/anchors.ts`, `readme-matrix.ts`, `skill-content.ts`, `skill-commands-exist.ts`, `scripts/tool-support.ts`, `scripts/model-routes-e2e.mjs`, `scripts/codemods/1304-move-drivers.mjs`, `scripts/verify/instances.ts`, `members.ts`, `doctor.ts`, `oxlint-plugin-teamai/imports.js`, `fs-calls.js`, `anti-slop/shared/dictionary-types.ts`, `padding-line-between-statements.ts` (929 lines).

Gaps section (`## 5`) was updated to match.

## Notes

- Doc 39 and doc 40 header notes now state the revision and the remaining ranges.
- Doc 37 and doc 42 headers state the revision.
- Doc 41's header note states its revision.
- Doc 38's header bullet was updated.
- Doc 43's Gaps section was updated.
