# Verification log: K1 architecture map (`k1-architecture-map.md`)

Code baseline: commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. Read only: `git ls-files`, grep, and line reads. The check follows the method of `verify-group-a.md`.

## Method

1. Extracted every `path:line` and `path:start-end` citation in the map: 169 citations, all resolved to tracked files.
2. For each citation, took the nearest backticked identifier before it and checked that the identifier appears on the cited line or range. 27 citations matched this way (SUPPORTED).
3. 107 citations have no backticked name next to them (NO-NAME). A random sample of 25 was read by hand; each cited line is the line the claim describes.
4. 35 citations were flagged by the name check (UNSUPPORTED or WRONG-LINE). Each was read by hand against its claim. Most flags came from a name that belonged to a different claim in the same row, so those citations are supported. The flags that were real are the corrections below.
5. Headline numbers were recounted with the command in each row.

## Headline counts

| Claim in the map | Found in code | Result |
|---|---|---|
| 164 `.command(` calls in `src/index.ts` | 164 (176 with 12 in other modules) | SUPPORTED |
| 179 root `src/*.ts` modules | 216 (`find src -maxdepth 1 -name '*.ts'`) | WRONG, corrected to 216 |
| 24 API endpoints | 24 HTTP endpoints: 17 exact paths, plus 4 `/api/distribution` sub-routes and 3 `/api/workflows` sub-routes, on 19 `/api/` route branches in `src/dashboard.ts:512-1002` | CONFIRMED (the first pass wrongly changed it to 22; reverted) |
| 21 `tool-*` packages | 21 | SUPPORTED |
| 21 workflows under `workflows/` | 15 `.yaml` files and 6 folders | SUPPORTED |
| 5 shipped hook folders | 5 | SUPPORTED |
| 0 imports from `packages/` into `src/` | 0 | SUPPORTED |
| 32 `fetch()` call sites in providers (the doc said 12) | 32 | SUPPORTED |
| 2 `https.request` sites | 2 | SUPPORTED |
| 39 root-level import lines from 24 files in `src/utils` | 39 lines in 24 files | SUPPORTED |
| 59 non-test files with CJK characters | 59 | SUPPORTED |
| default port 3721 | `src/index.ts:1453` | SUPPORTED (citation was :1452, corrected) |

## Corrections made to the map

1. C1 row and section 0: "about 179 root `src/*.ts` modules" to "216 root `src/*.ts` modules".
2. Section 0, C4 row, the HTTP row and section 4 and the correction table: kept at 24 HTTP endpoints. The first pass changed it to "22 route branches", which counted branches and missed the sub-routes. Reverted.
3. HTTP row: route range `src/dashboard.ts:512-983` to `:512-1002` (the 404 fallback is at `:1004`). Kept.
4. C4 row and the dashboard command note: default port citation `src/index.ts:1452` to `:1453`.
5. RPC row and section 4 (protocol): citation `packages/runtime-protocol/src/step-runtime.ts:136` (an interface declaration, not evidence of JSON lines) to `packages/runtime-protocol/src/protocol.ts:576` (`RuntimeRequestSchema`). The C10 row keeps `step-runtime.ts:136`, which is the correct citation for `StepRuntime`.
6. Init section (points 3 and 4) and the correction table: the clone callee is `provider.cloneRepo` (`src/init.ts:2466`), not `shallowClone` (which `src/import-repo.ts:327` uses); hook installation from init is `reconcileHooksForInit` (`src/init.ts:1162`, step 5). Both were previously marked not verified.
7. Team repo `http` mode: `assertHttpEndpoint` (`src/local-agent.ts:588-598`, called from `src/source.ts:765`) accepts only `http:` and `https:` URLs. Previously marked not verified.
8. Status: added a verification line at the top of the map. The status line ("waiting for confirmation") is unchanged.

## Still not verified (kept as [not verified])

- Evidence figures from the import (13,807 facts, 1,244 files, 40 call chains). The teamwiki evidence output is not in this checkout, so they cannot be re-derived here.
- Whether each of the 17 tool families needs its own check. Not checked one by one.
- Whether all 59 CJK files contain only comments. Many CJK lines are trailing comments after code (`src/codebase-extract.ts:119`, `:969`); a line-by-line split was not done.
- Whether a team `agents/` folder replaces teamai-recall; whether GitHub's credential-helper write is undone on uninstall; hook uninstall ordering; the `startDriven` to `withPassScoring` link; the CLI group counts at runtime.

## Result

- Citations: 169. Supported by name match: 27. No-name citations: 107, of which 25 were read and all pointed at the claim they support.
- Flagged by the name check: 35. Read by hand. The flags were mostly false positives, where the name belonged to another claim in the same row. The check did not catch the RPC citation (`step-runtime.ts:136` cited as evidence of JSON lines), which was found when the claim was read.
- Items corrected: 7 (the counts and citations listed above). One of the first-pass corrections (the endpoint count) was wrong and was reverted in the second pass. Items still not verified: 4 groups, listed above.

## Second pass: the rest of the map (sections 3 to 9 and the K2 corrections)

Checked against the code at the same commit:

- Section 3 and 4: the 24 HTTP endpoints. 17 exact `/api/` paths, 4 `/api/distribution` sub-routes (GET, POST `/preview`, `/roles`, `/projects`) and 3 `/api/workflows` sub-routes (GET, GET `/run`, POST `/respond`), on 19 `/api/` route branches. Non-API routes: `/`, `/events`, `/kb-report`. The first pass wrongly reduced this to 22 (see the first-pass corrections above, now reverted).
- Section 5: C6 imports root-level modules 39 times in 27 files (35 from `src/types.ts`, 3 from `src/mr-threads.ts`, 1 from `src/package-info.ts`). The map said 10 edges and then K2 said 20; both were wrong. Corrected in sections 5 and 8 and in the K2 corrections list.
- Section 6 (chains 1 to 7): every hop's citation was read and matches its claim (for example `src/index.ts:269` `.command('pull')`, `src/bin.ts:13` `runHookFastPath`, `src/workflow-commands.ts:676` and `:685` `startDriven`, `src/workflow/steps/prompt.ts:114` `launchToolFor`, `src/dashboard.ts:306` `handleWorkflows`, `src/index.ts:1453` port option). The chains are as described.
- Section 7 (glossary): a sample of the glossary line numbers was read; each names the term it cites.
- K2 corrections: `src/resources/base.ts:172` is a team-repo tombstone write (confirmed); the root module count of 216 (confirmed); the dashboard port option at `src/index.ts:1453` (confirmed); the 32 `fetch()` call sites and 2 `https.request` sites (confirmed); `writeSession` at `packages/tool-core/src/formats/claude-code.ts:911` and `codex.ts:882` contain the cited write lines (confirmed); `--dir` publishes by direct push at `src/import-from-repo.ts:501` (confirmed); the evidence write at `src/import-codebase.ts:464` (confirmed); 20 session platforms in `SESSION_PLATFORM_FACTS` (confirmed); the stale `SUBAGENT_STOP_TOOLS` comment at `src/hook-handlers.ts:1411` (confirmed); the fast-path events are `post-tool-use` and `prompt-submit` (confirmed, `src/hook-fast-path.ts:72`).

Still open (left as [A] or [I] or [not verified] in the map, by design):

- Section 8: the `startDriven` to `withPassScoring` link (each function is at its cited line, the call between them was not traced end to end); whether the shared utilities' 39 root-level imports are an intended exception; the codebase knowledge layer (L2 or L3); the CLI command count at runtime; the dashboard routes at runtime; the workflow engine's reads of default resources; `packages/tool-core/src/sessions/fs.ts` write-matching calls; the external tool process in chain 4 and the container provider in chain 5.
- Evidence figures from the import (13,807 facts, 1,244 files, 40 call chains): the teamwiki evidence is not in this checkout.
- Per-family checks for the 17 tool families, and the CJK comment split (see the first pass).

Result of the second pass: the citations and counts in sections 3 to 7 hold after the endpoint and C6 corrections. The remaining open items are the ones listed above.
