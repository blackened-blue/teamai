# k4 fix log 3

Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Every citation below was read back with `sed -n` at that commit.

- `14_Uncovered_Modules_Design.md`: added row 8 "Delivered-file removal" to the summary table, citing `src/resources/delivered-copies.ts`:827. Citation verified.
- `14_Uncovered_Modules_Design.md`: changed the quick-reference row and the scope line from "seven" to "eight" modules. Citation verified (the count now matches the 8 sections).
- `14_Uncovered_Modules_Design.md`: appended section "8. Delivered-file removal (removeDelivered)" with purpose, entry points, what it removes, ledger, steps, refusal cases, uninstall note, files and Not verified list. Each citation verified by reading the line. Five [not verified] markers added.
- `14_Uncovered_Modules_Design.md`: finding recorded in section 8, not fixed: `teamai uninstall` does not call `removeDelivered` (no match in `src/uninstall.ts`). It deletes with bare `remove` (`src/uninstall.ts`:3199) and edits the record directly (`src/uninstall.ts`:2838-2839). Citations verified.
- `02_Default_Resources_Design.md`: added rows for `min_upvoted` (5, range 1-1000) and `min_age_days` (14, range 0-3650) to the promotion parameter table, citing `workflows/teamai-promote-learning/params.yaml`:2 and :4, `src/default-folders.ts`:92, and filter lines `src/maintenance/promote.ts`:68 and :89-93. Citations verified. The code has four thresholds, not two.
- `README.md`: line 181, added "delivered-file removal (`removeDelivered`)" to the description of 14, because 14 now covers it. Line 183, the description of 15, was checked and left unchanged: 15 still has seven sections, matching its description.
