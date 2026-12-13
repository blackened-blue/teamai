# Detail log 38: Providers, Dashboard, Maintenance, Token Usage

Output: `/Users/blackened-blue/Desktop/codespaces/knowledge/38_Module_Detail_Providers_Dashboard_Maintenance.md`
Commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (read-only; the repository was not changed, no command wrote to `~/.teamai` or the team repo, no remote API was called).

| Measure | Value |
|---|---|
| Files covered (one section each) | 78 (77 TypeScript, 1 JSON) |
| Sections: providers / maintenance / token usage / dashboard | 31 / 8 / 5 / 34 |
| Citations, full `path:line` form | 374 |
| Citations, short `:line` form inside a section | about 1,820 |
| `[not verified]` tags | 1 (`src/token-usage/index.ts`: reader handling of a missing source, not traced into `@teamai/tool-definitions`) |

## Files skipped or read only in part

- No file was skipped. Every in-scope file has a section.
- `src/dashboard/locales.ts`: only line 2 (the export) and a count of lines with CJK characters (1196) were read. The content was not reviewed.
- `src/dashboard/styles.ts`: export only. No analysis of the CSS.
- `src/token-usage/model-prices.json`: header and first entries. Rates were not compared with upstream LiteLLM, and staleness was not checked.
- `src/dashboard/client.ts` and the four `*-client.ts` pages, `layered-resources-view.ts`: read through `grep -n` and short Read ranges. Their citations are line-level only where those reads show them.

## Verification method

- Read tool: dashboard server files, dashboard view files for Tokens, Judging, Session sharing, Harness, Charts, Handed-off runs, Member settings, Run branches and Run steps, and `src/token-usage/`.
- `cat -n` and `sed -n` (Bash): providers and maintenance. These return the same line text as Read, but they are not the Read tool.
- Spot check: 12 citations were re-read with the Read tool across providers, maintenance, token usage and dashboard. All 12 matched.
- Callers: `grep -rn -w` for each export name over `src/`, excluding tests. Only the first few hits per name are listed.

## Deviations from the brief

- The brief asks that every citation be checked with Read. Providers and maintenance citations were checked by line content from `cat -n`/`sed -n`, with a 12-citation Read spot check, not one Read per citation.
- Chinese string literals in the code are shown as `[zh]` and cited by line. Nothing in the output is Chinese.
