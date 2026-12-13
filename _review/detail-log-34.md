# Detail log 34: Root files q-z (teamai-cli/src)

Output: `/Users/blackened-blue/Desktop/codespaces/knowledge/34_Module_Detail_Root_C.md`
Commit baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`

## Counts

- Files covered: 73 of 73 (the list in `23_Module_Index_Root_C.md`, excluding `*.test.ts`).
- Files skipped: none.
- Citations: 790 occurrences, 769 distinct `src/<file>:<line>`.
- [not verified] marks: 7. All seven are callers the search did not locate: `review-cmd.ts`, `skill-command.ts`, `skill-recommend.ts`, `source.ts` (index entry), `stats.ts` (index entry), `todowrite-hint.ts` (hook dispatch) and `webhook.ts`. Each mark states what was searched.

## Method

- Callers came from a scan of `from '…/<name>.js'` imports across `src/` (non-test), then a check of each cited call site.
- About 150 citation points were checked with Read windows.
- Every distinct citation was printed from its source line by a read-only script, and each printed line was compared with its claim. Corrections from that comparison: the `webhook.ts` caller cited `webhook-formatters.ts:6`, which is a type line, and now cites `webhook.ts:6`. Two caller descriptions that the code did not show (`stats.ts`, `skill-recommend.ts`) were reworded and marked where unverified.
- No repository, `~/.teamai`, or team repo file was written. No git command or CLI command was run.

## Observations recorded in the output

- `rebuild-wiki-index.ts` writes Chinese text into the generated `router.md` (lines 186, 196 to 199). AGENTS.md requires English in production code.
- Chinese comments appear in `read-only.ts:4`, `review-cmd.ts:196`, `review-store.ts:216` and `section-patcher.ts:303-304`.
