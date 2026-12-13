# Behaviour log 20: dashboard, contribute and recall, import, codebase and deep-enrich, review, ci

- Source document: `../20_CLI_Behaviour_Knowledge_and_Dashboard.md` (49.7 KB)
- Code: teamai-cli at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f` (read-only; no teamai command run, no git write)
- Commands covered in full: 15 (dashboard, dashboard-report, contribute, recall, recall enable, recall disable, recall status, recall feedback, recall maintenance, recall promote, import, codebase, deep-enrich, review, ci extract-mr). Step verbs summarised: 35 (import 16, codebase 8, recall maintenance 4, recall promote 4, ci 3).
- Citations: 347 `path:line` references, all checked to exist and to fall inside the file; the lines were also printed and compared with the claims. 267 shorthand `:N` references (relative to the preceding path): 231 checked by script for range, the rest by hand; the script's 8 flags were `src/index.ts` option lines misread against `review-cmd.ts` and were checked by hand.
- [not verified] markers: 31.
- Dashboard route table: every served route and its response codes are listed. The refused-write status is 403 (`src/dashboard.ts:506`).
- Gaps: step verb bodies beyond the cited lines; workflow step contents; recall search and index internals; dashboard HTML, distribution, resources and workflow-run helpers; contribute publish internals; codebase reconcile; review check functions; see the "Not verified" section of the document.
- Notable observations: uncaught dashboard exception exits 0; contribute usage, unreadable and empty file exit 0; `codebase --lint` with no teamwiki exits 0; `ci write` logs "Learning written" in preview; `import --depth` is not an option (depth is always 1).
