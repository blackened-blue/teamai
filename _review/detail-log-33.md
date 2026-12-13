# Detail log 33: Module detail, top-level src f to p

- Document: `33_Module_Detail_Root_B.md`
- Commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (working tree clean at start; no repo writes)
- File count: 73 sections, one per top-level `src/` file from f to p, excluding tests. Matches `22_Module_Index_Root_B.md`.
- Citation count: 722 occurrences, 696 unique `src/...:line` references.
- Citation verification:
  - Each cited line or range was checked with Read, in merged windows covering every cited line. The last windows were read after the final edits.
  - A mechanical check confirmed that all 722 citations name an existing file and a line within its length.
  - Citations that point at files outside the 73 (callers) are included in the count.
- not verified count: 0 claim-level markers. The string `[not verified` appears once, in the method note, not as a claim.
- Partial-coverage notes: 11. These sections state that part of the file was not traced. The files are `index.ts`, `init.ts`, `local-agent.ts`, `pull.ts`, `push.ts`, `migrate.ts`, `mcp-reconcile.ts`, `mcp-cmd.ts`, `hooks.ts`, `openclaw-home.ts` and `runMigration` in `migrate.ts`, plus `opencode-version.ts`. Lines in these files that are not cited are not covered.
- Files skipped: none.
- Source-language notes (not a doc breach): `graph-aggregate.ts:442-445`, `import-iwiki.ts:391` and `iwiki-dual.ts:21-25` hold Chinese text in code, against the English-only rule in AGENTS.md. The doc records them.
