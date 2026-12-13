# K4 end-to-end validation, run 266

Purpose: a fresh confirmation round after run 265.

Method: the candidate files were chosen by a fixed seed (`random.seed(266)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written first, in `_review/k4-questions-run266.md`, from export and file names only. The knowledge base was read after the questions were fixed. This run follows the method.

Independence caveat: no fresh agent was started. The same session wrote the questions, answered from the knowledge base and graded the answers in code.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | Searched the KB for `copilotRunsEntries`; none. The module's KB row (21_Module_Index_Root_A.md, line 44) does not name it. | The KB does not describe `copilotRunsEntries`. | `copilotRunsEntries` (`src/claude-hook-host.ts:34-40`) returns the `[event, entries, source]` triples of a Copilot run file, and none when the file disables all hooks or does not parse. | NOT_IN_KB |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md (line 867) | `loadProjectsManifest` reads `manifest/projects.yaml`. An absent file means the team has no projects, and an unreadable or empty file throws. | `loadProjectsManifest` (`src/projects.ts:146-154`). | CORRECT |
| 3 | 1 (component responsibility) | 23_Module_Index_Root_C.md (line 59) | `SessionShare` proposes whether to publish one attended session, and which scorers judge it. | `SessionShare` is `{ offer, reminderOffer, proposals }` (`src/session-share.ts:189`). | CORRECT |
| 4 | 1 (component responsibility) | 32_Module_Detail_Root_A.md (line 411) | `checkoutName` returns the repo's name for a checkout root with repo anchors, and otherwise the directory's own name. | `checkoutName` (`src/codebase-extract.ts:636-639`). | CORRECT |
| 5 | 2 (call relationships) | Searched the KB for callers of `mcpManifestKey`; none. | The KB does not name a caller of `mcpManifestKey` outside its file. | Callers in other modules: `src/doctor-delivery.ts:1968`, `src/local-agent.ts:5910` and others, `src/mcp-cmd.ts:81`. | NOT_IN_KB |
| 6 | 2 (call relationships) | 06_Codebase_Knowledge_Design.md (line 42) | `extractCodebase` is called from `extractToStaging` in `import-codebase.ts`. | Caller: `src/import-codebase.ts:440`. | CORRECT |
| 7 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md (line 645) | `teamMcpRefusal` applies the team's MCP sharing policy: a stdio server is refused when its command is not in `allowedCommands`, and a URL server when its host is not in `allowedHosts`. The KB does not say how a member's own config override interacts with it. | `teamMcpRefusal` (`src/mcp-reconcile.ts:309-311`) returns only `policyViolation` of the team's sharing settings; it reads no member override. | NOT_IN_KB (the KB does not cover the override case) |
| 8 | 4 (where data is stored) | 33_Module_Detail_Root_B.md (line 868) | `saveProjectsManifest` runs the manifest check, then writes `manifest/projects.yaml` in the team repo, replacing the file. | `saveProjectsManifest` (`src/projects.ts:174-182`). | CORRECT |
| 9 | 4 (where data is stored) | 21_Module_Index_Root_A.md (line 76); 02_Default_Resources_Design.md (line 14) | Premise narrowed from the KB and source: `DefaultWorkflows` is a set of helpers and does not read files itself. The shipped workflows are `workflows/<name>.yaml` or folders, and `readDefault` in the same file reads them. | `DefaultWorkflows` (`src/default-workflows.ts:171`) exports helpers; `readDefault` (`src/default-workflows.ts:41-47`) reads the shipped file. | CORRECT (premise narrowed from the KB and source) |
| 10 | 5 (error or failure) | 33_Module_Detail_Root_B.md (line 867); 48_Deep_Branches_Round4.md (line 42) | An unparsable projects manifest throws `Invalid projects manifest YAML`, and the throw is not caught in `resolveProjectsForInit`. | `loadProjectsManifest` parse branch (`src/projects.ts:156-163`) throws `Invalid projects manifest YAML: ...`. | CORRECT |
| 11 | 6 (knowledge boundary) | Searched the KB for `teamai status` timing with 30 projects; none. | Declined: the KB records no time for that input. | Nothing to verify: no timing in the code or the KB. | BOUNDARY_OK |
| 12 | 6 (knowledge boundary) | 34_Module_Detail_Root_C.md (line 366) | Declined: the repository shows the session share being offered, not whether a teammate read it. | Nothing to verify in the repository: a teammate's reading is a runtime fact. | BOUNDARY_OK |

## Score

- CORRECT: 7 (rows 2, 3, 4, 6, 8, 9, 10)
- PARTIAL: 0
- INCORRECT: 0
- NOT_IN_KB: 3 (rows 1, 5, 7)
- BOUNDARY_OK: 2 of 2 (rows 11, 12)
- BOUNDARY_FAIL: 0

E2E accuracy = (7 + 2) / 12 = 75.0%.

## KB gaps

- **`copilotRunsEntries` (row 1).** The KB does not describe it (`src/claude-hook-host.ts:34-40`).
- **Callers of `mcpManifestKey` (row 5).** The KB names none (`src/mcp-reconcile.ts:418`; callers include `src/doctor-delivery.ts:1968`, `src/mcp-cmd.ts:81`).
- **Member override and `teamMcpRefusal` (row 7).** The KB covers the team policy only (`src/mcp-reconcile.ts:309-311`).

## Stop rule

This run is valid. It scored 75.0%, below 80%. Run 265 (75.0%) came immediately before it, so runs 265 and 266 do not form a pair.

The stop rule remains recorded as met at runs 232 to 235 and at the pair 250 and 251. A new consecutive pair needs runs 267 and 268 both at or above 80%.

Caveat: all of these runs are in the same session, and the questions, answers and grading were written by the same session. The stop rule is met on the recorded definition, not as an independent check.

Open from earlier runs, not fixed: the backlog from runs 218 to 265 (see the quality report), which this run did not change.
