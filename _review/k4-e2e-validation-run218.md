# K4 end-to-end validation, run 218

Purpose: a fresh confirmation round after the gap fixes for run 217.

Method: the candidate files were chosen by a fixed seed (`random.seed(218)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run218.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 226) | `aggregateGlobalGraph` merges the per-repo code graphs and writes the result to `<teamwikiRoot>/.indices/graph-index.json`. | `aggregateGlobalGraph` (`src/graph-aggregate.ts`) writes the merged graph (`:453-455`). | CORRECT |
| 2 | 1 (component responsibility) | 21_Module_Index_Root_A.md (line 54); 32_Module_Detail_Root_A.md (line 435) | `upgradeCodebaseWiki` migrates the legacy `docs/team-codebase/repos` pages by re-importing each repo into `teamwiki/`, then publishes one MR. | `upgradeCodebaseWiki` (`src/codebase-upgrade-wiki.ts:26-27`) reads `<cwd>/docs/team-codebase/repos`; it publishes through `publishTeamwikiViaMR` (`:121`). | CORRECT |
| 3 | 1 (component responsibility) | Searched the KB for `describeToolHomeChange`; not present. The KB names `recordToolHomes` and `nextToolHomes`. | Not in the KB. | `describeToolHomeChange` (`src/tool-home-record.ts:146-150`) describes a recorded or cleared tool home in one sentence. | NOT_IN_KB |
| 4 | 1 (component responsibility) | Searched the KB for `isNamespaceDir`; not present. | Not in the KB. | `isNamespaceDir(type, dir, declarations)` checks whether a directory is a namespace for its type (`src/resource-namespaces.ts:391-394`). | NOT_IN_KB |
| 5 | 2 (call relationships) | 33_Module_Detail_Root_B.md (line 400) | `reconcileIwikiWithCodebase` is called in the same module, `import-iwiki.ts`, at line 185. | Call at `src/import-iwiki.ts:185`. | CORRECT |
| 6 | 2 (call relationships) | 32_Module_Detail_Root_A.md (lines 746–748) | `buildAgentModelChecks` is called by `doctor.ts`, at line 1000. | Call at `src/doctor.ts:1000`. | CORRECT |
| 7 | 3 (allowed or refused) | Searched the KB for `hooksRemove` with an invalid settings file; the KB covers only the leftover-hook warning (33_Module_Detail_Root_B.md, line 330). | Not in the KB for invalid JSON. | Settings are read through `readJsonObject` (`src/hooks.ts:1150`); the invalid-JSON path was not traced. | NOT_IN_KB |
| 8 | 4 (where data is stored) | 34_Module_Detail_Root_C.md (lines 574–576) | `recordToolHomes` writes `~/.teamai/tool-homes.json` under a lock. | Record file from `toolHomesPath()` (`src/tool-home.ts:468-470`), written under `${file}.lock` (`src/tool-home-record.ts:125-129`). | CORRECT |
| 9 | 4 (where data is stored) | 22_Module_Index_Root_B.md (line 48); 20_CLI_Behaviour_Knowledge_and_Dashboard.md (line 393) | `ImportFromIwiki` fetches the pages through its iWiki client, from the `--from-iwiki <id-or-url>` input. The KB does not name the token or the endpoint. | `fetch` parses the source into an id, creates an `IWikiClient` with `TAI_PAT_TOKEN` (`src/import-iwiki.ts:97-107`). | PARTIAL (client and input right; the token and endpoint not recorded) |
| 10 | 5 (error or failure) | Searched the KB for `loadFailure`; not present. | Not in the KB. | `loadFailure(aliases)` returns a message when the aliases failed to load: pull keeps the deployed copies and writes none, push skips those agents, and the fix is to run `teamai pull` (`src/doctor-agent-models.ts:172-178`). | NOT_IN_KB |
| 11 | 6 (knowledge boundary) | Searched the KB for upgrade timing; none. | Declined: the KB records no time for `teamai upgrade wiki` on 10,000 files. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (lines 574–576) | Declined: the repository shows what teamai records, not whether the member still uses that home. | Nothing to verify in the repository: use is a fact about the member's machine. | BOUNDARY_OK |

## Score

- CORRECT: 5 (rows 1, 2, 5, 6, 8)
- PARTIAL: 1 (row 9)
- INCORRECT: 0
- NOT_IN_KB: 4 (rows 3, 4, 7, 10)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (5 + 2) / 12 = 58.3%.

## KB gaps

- **`describeToolHomeChange` (row 3).** Not in the KB (`src/tool-home-record.ts:146`).
- **`isNamespaceDir` (row 4).** Not in the KB (`src/resource-namespaces.ts:391`).
- **`hooksRemove` with an invalid settings file (row 7).** The KB does not say what happens (`src/hooks.ts:1150`).
- **Token and endpoint of the iWiki client (row 9).** The KB does not name `TAI_PAT_TOKEN` or the endpoint (`src/import-iwiki.ts:97-107`).
- **`loadFailure` (row 10).** Not in the KB (`src/doctor-agent-models.ts:172`).

## Stop rule

This run is valid. It scored 58.3%, below 80%. It does not confirm the stop-rule result of runs 212 and 213. It is higher than runs 214 to 217 (66.7%, 66.7%, 33.3%, 41.7%), but still below 80%.
