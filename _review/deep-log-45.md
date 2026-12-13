# Deep-log 45: counts for 45_Deep_Branches_Config_Stores_Ledger.md

Commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read and grep only.

| Measure | Count |
|---|---|
| Items (sections) | 7 |
| Full `file:line` citations | 169 (43 distinct files) |
| `[not verified]` tags | 14 |

Checks run:

- Every cited file exists in the repo, and every cited line number is within its file's length.
- No CJK characters in the document.
- Items 2 and 3 corrected against the brief: no `EVIDENCE_DIR` constant exists, and the agy-transcript and opencode-db readers live in `packages/tool-agy` and `packages/tool-opencode`, not `tool-core`.
- Item 5 corrected: the only "piped git" text is the lint rule `teamai/piped-git`.

Notable finding: item 7. The LEDGER number is the count of existing ledger files plus one, not the highest plus one, and nothing checks for an existing file. A gap such as `LEDGER-1.md` plus `LEDGER-3.md` makes the next run write `LEDGER-3.md` and overwrite it (`scripts/verify/ledger.ts:823-826`).
