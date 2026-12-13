# Unverified-marker log: module indexes 21 to 31

Scope: `[not verified]` markers in `21_` to `31_` module index documents. Files 14 and 15 were not touched.
Source: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f, read only. The repository was not modified, and no command wrote to `~/.teamai` or the team repo.

## Counts

- Markers before: 15 (21: 2, 22: 1, 23: 3, 24: 1, 26: 3, 28: 3, 29: 1, 30: 1). Documents 25 and 27 and 31 had none; the "0" counts in 25, 27 and 31 are unchanged.
- Notes that cited the markers and were updated: 6 (21 line 103, 23 line 104, 24 line 112, 28 lines 23 and 230, 29 line 406).
- Resolved: 15.
- Still open: 0.
- Citations fixed: 20 (in 26, 29 and 31).

## Resolved markers

Each row keeps its existing citation, which is the line of the first listed main export.

| Doc | File | Settled by (read in source) |
|---|---|---|
| 21 | `src/deep-enrich.ts` | `DeepEnrich` at line 1337 is the verb set of the default deep-enrich workflow (doc comment line 1336). Plan output at line 1137. Progress file at lines 15 and 178. |
| 21 | `src/enrich-with-ai.ts` | `groupFactsByModule` (line 123), `moduleBrief` (line 61), `buildFallbackManifest` (line 154), `writeEnrichResult` (line 305, writes the manifest and `_domains.json`). |
| 22 | `src/local-agent.ts` | No file-level comment (first comment is line 157). Roles from exports: `loadLocalAgentConfig` (1032), `localAgentCopyFiles` (1296), `tokenForAgent` (1451), `runOpenClawA2aControl` (3288), `runHermesA2aControl` (3292), `runPluginReconcileWorker` (1984). File is 9,361 lines. |
| 23 | `src/recall-provenance.ts` | `IndexProvenance` (line 10), `RECALL_TRACE_ENV` = `TEAMAI_BENCHMARK_RECALL_TRACE` (line 26), `recordRecallIndexes` (line 33, writes only when that env is `1`). |
| 23 | `src/session-trends.ts` | `aggregateDailySessions` (line 63, doc comment line 62). Callers: `src/stats.ts:187` and `src/dashboard.ts:572`. |
| 23 | `src/tool-instances.ts` | Header at lines 21 to 27 exists, so the row's "no header comment" was wrong. Resolvers `teamToolInstances` (line 311) and `personalToolInstances` (line 348). The row's "hooks" wording is not a resolution role and was removed. |
| 24 | `src/workflow/reads.ts` | `readDiagnostics` (line 133) with its doc comment at lines 129 to 132. The `conditionDiagnostics` doc comment (line 18) agrees. |
| 26 | `src/wiki-engine/adapters/templates.ts` | `routerTemplate` (line 21, emits `# Team Wiki Router`), `indexTemplate` (line 110, emits `# Team Wiki Index`), `graphReadmeTemplate` (line 188). |
| 26 | `src/wiki-engine/code-knowledge/code-incremental.ts` | `detectCodeIncrementalChanges` (line 16, with comments at lines 29 to 38), `loadFactsCache` (line 127), `saveFactsCache` (line 142), `mergeInterfaceInventories` (line 188). |
| 26 | `src/models/switch.ts` | `switchModelProfile` (line 1515), `restoreModelProfiles` (line 1725), `liveModelSwitches` (line 1851, doc comment lines 1843 to 1850). |
| 28 | `src/scorers/evidence.ts` | `EVIDENCE_GAPS` (line 10), `EVIDENCE_MAX_CHARS` (line 18), `evidenceDirOf` (line 30). |
| 28 | `src/utils/hook-source.ts` | `hookSourceMatches` (line 9, doc comment line 8). Row role corrected: it compares whole handler sources with launcher paths masked, not one launcher path. |
| 28 | `src/pkg/commands.ts` | `pkgInstall` (line 216), registered for the `packages` and `install` commands in `src/pkg/register-command.ts:41` and `:50`. `pkgDoctorReport` (line 328), called by `src/doctor.ts:1254`. |
| 29 | `packages/tool-core/src/stdout.ts` | `ToolReport` doc comment (line 23) and `toolStdout` (line 491, doc comment line 490), which dispatches per adapter. `stoppedOnUsageLimit` at line 47. |
| 30 | `packages/runtime-tools/src/confined.ts` | `runConfined` (line 494, doc comment lines 489 to 493). Failure code `confined_reply_invalid` (line 82, produced at line 483). `ConfinedDeps` header at lines 16 to 19. |

## Still open

None. Every marker was settled from source. No row keeps a "best reading" wording.

## Citations fixed (20)

Each fix moves the citation to the first listed main export, as the document convention states.

| Doc | File | Was | Now | First export |
|---|---|---|---|---|
| 26 | `wiki-engine/code-knowledge/ast/index.ts` | :45 | :19 | `astAvailable` |
| 29 | `packages/runtime-paseo/src/conversation.ts` | :36 | :292 | `conversations` |
| 29 | `packages/runtime-sandbox/src/testing/this-machine.ts` | :8 | :6 | `SYSTEM_BIN` |
| 31 | `scripts/commands-reference.ts` | :78 | :17 | `COMMANDS_REFERENCE_PATH` |
| 31 | `scripts/glossary-avoid.ts` | :58 | :4 | `GLOSSARY_PATH` |
| 31 | `scripts/tool-support.ts` | :241 | :17 | `TOOL_SUPPORT_PAGES` |
| 31 | `oxlint-plugin-teamai/fs-calls.js` | :108 | :6 | `FS` |
| 31 | `oxlint-plugin-teamai/rules/attempt-marker-reads.js` | :24 | :12 | `MARKER_READERS` |
| 31 | `oxlint-plugin-teamai/rules/family-facts.js` | :212 | :13 | `FACTS_FILES` |
| 31 | `oxlint-plugin-teamai/rules/launch-through-workflows.js` | :65 | :7 | `ALLOWED` |
| 31 | `oxlint-plugin-teamai/rules/recursive-readdir.js` | :101 | :20 | `NOT_YET_MOVED` |
| 31 | `oxlint-plugin-teamai/rules/regular-file-reads.js` | :32 | :28 | `isReadChecked` |
| 31 | `oxlint-plugin-teamai/rules/shipped-tool-ids.js` | :223 | :16 | `SHIPPED_ONLY` |
| 31 | `oxlint-plugin-teamai/rules/signal-owner.js` | :201 | :8 | `OWNER` |
| 31 | `oxlint-plugin-teamai/rules/step-path-writes.js` | :53 | :31 | `LEFT_WRITES` |
| 31 | `oxlint-plugin-teamai/rules/tool-family-shape.js` | :42 | :12 | `familySource` |
| 31 | `oxlint-plugin-teamai/rules/tool-home-env.js` | :77 | :13 | `HOME_VARIABLES` |
| 31 | `oxlint-plugin-teamai/rules/uncached-entry.js` | :19 | :11 | `UNCACHED` |
| 31 | `oxlint-plugin-teamai/rules/workflow-boundaries.js` | :165 | :19 | `SKILL_IMPORTS` |
| 31 | `oxlint-plugin-teamai/rules/worktree-removal.js` | :79 | :10 | `ALLOWED` |

## Citation check (all rows in 21 to 31)

- Rows checked: 1068 table rows (five-column rows with a citation).
- Every citation resolves to an existing file and an in-range line: yes, checked by script against the repository at the pinned commit.
- Named first export: on the cited line, preceded by a definition keyword (`export`, `function`, `const`, `class`, `interface`, `type`, `enum`) for every row that names one, after the fixes above. 1005 rows pass.
- Rows with no named export (62): module-level entries, `export default` rule and config files, JSON and config files, and index re-export files. Their cited lines are in range. The `export default` rule and config lines were checked by hand. The `package.json` row cites the `"scripts"` key, which is correct.
- Limits: only the first listed export of each row was matched to its line. The other names in each Main exports column were not checked for existence. Function bodies were read only for the 15 markers. The method sentences (for example, 21 line 101, "Function bodies were not read") were left as written, because they describe the general method.
