# K4 end-to-end validation, run 179

Method: answers taken from the knowledge base only, starting from README.md and following its routing. No source repository was read. Questions: `_review/k4-questions-run179.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, section known-agents.ts (seedSelfModeToolDirs bullet) | Partly answered: seedSelfModeToolDirs seeds each enabled agent's tool folder, an explicitly disabled agent is never seeded, and non-self project scope also seeds the HOME hook root; the KB does not confirm the KNOWN_AGENTS condition for claude, the outside-self-mode branch, or the code's reason. | not checked | pending |
| 2 | 1 (component responsibility) | 33_Module_Detail_Root_B.md, section known-agents.ts (getEffectiveAgents bullet) | Partly answered: it starts from KNOWN_AGENTS, merges the team's skills paths, keeps a known team-declared id's entry, and adds an unknown id with category coding; the KB does not mention toolPaths, so the toolPaths questions are declined. | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, section step-runtime.ts (StepRuntime fields, line 425); 35_Module_Detail_Workflow_Core.md, line 181 (nearest mention) | Declined: the KB names the optional isExecReconnected field (step-runtime.ts:144) but does not record what it says about an exec when the sending teamai stops, nor what happens when it is absent. | not checked | pending |
| 4 | 2 (call relationships) | 33_Module_Detail_Root_B.md, section known-agents.ts (detectHomeInstalledAgents bullet) | Declined: the KB has no function named detectInstalledAgents; the closest is detectHomeInstalledAgents, which reports installed when the tool root or its relocated root exists under HOME, and the KB records no branch for an id missing from the tool registry and no host.exists path. | not checked | pending |
| 5 | 2 (call relationships) | 42_Module_Detail_Tool_Packages.md, section tool-hermes, src/session-adapter.ts (Messages bullet) | Answered: the messages query runs twice; if the first run fails for an older schema lacking display_kind or _compressed_summary, the retry replaces them with NULL and 0, and any other error is rethrown. The KB does not record the exact SQL text. | not checked | pending |
| 6 | 3 (allowed or refused) | 42_Module_Detail_Tool_Packages.md, section tool-hermes, src/session-adapter.ts (Listing bullet) | Declined: the KB says listing takes only coding sources through SOURCE_SQL and LOCAL_SOURCE_SQL from table sessions, but records neither the filter contents nor any source or created_source value, so the local/desktop rows cannot be decided. | not checked | pending |
| 7 | 3 (allowed or refused) | 42_Module_Detail_Tool_Packages.md, section tool-hermes, src/session-adapter.ts (writeSession bullet); 04_Tool_Adapters_Design.md, Common Issues (read-only platforms) | Partly answered: writeSession always throws "TeamAI cannot write Hermes sessions: Hermes resumes only from its own state.db" (session-adapter.ts:267), and 04 names the class as ToolUnavailableError; the KB does not record what Hermes deleteSession does, so that half is declined. | not checked | pending |
| 8 | 4 (where data is stored) | 42_Module_Detail_Tool_Packages.md, section tool-hermes, src/session-adapter.ts (sqlite bullet, line 153) | Partly answered: the state.db copy goes to a mkdtemp folder named teamai-hermes-state-; the KB does not say when that copy is removed for Hermes (the agy adapter's copy is removed in finally, but that is a different adapter). | not checked | pending |
| 9 | 4 (where data is stored) | 36_Module_Detail_Workflow_Runtime.md, section runtimes/attempt.ts (Record file and Two record shapes bullets) | Partly answered: the op id is written to attempts/<attempt>/runtime.json before its request is sent (attempt.ts:30-35); the KB does not name the top-level field, and the external record schema's exec field is not stated to hold the op id. | not checked | pending |
| 10 | 5 (error or failure) | 42_Module_Detail_Tool_Packages.md, section tool-hermes, src/session-adapter.ts (sqlite and state.db bullet, lines 145-152); 04_Tool_Adapters_Design.md, Interface (ToolUnavailableError) | Answered: it throws rather than returning an empty list, with ToolUnavailableError (:145-148); the line references suggest the sqlite3 check runs before the state.db check (:152), but the KB does not state the order. | not checked | pending |
| 11 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, section step-runtime.ts (isUnansweredFailure bullet, line 420) | Partly answered: it returns true for runtime_unanswered, runtime_exited and runtime_protocol; the KB gives no explicit return for other codes and does not call these teamai's own failures, but says the runtime may still hold what it was asked to make. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" (Performance, load and latency figures) | Declined: the KB records no latency figures and no benchmark measurements, so a readSession timing on a reference laptop is outside the knowledge base. | not checked | pending |

## KB gaps

- Hermes session listing: the contents of SOURCE_SQL and LOCAL_SOURCE_SQL, and the source and created_source values they accept (Q6).
- Hermes deleteSession behaviour, and when the state.db temp copy is removed (Q7, Q8).
- The exact SQL of the Hermes messages query and its retry text (Q5).
- Hermes sqlite3 check order against the state.db check (Q10).
- Meaning of the optional isExecReconnected flag on StepRuntime, and the exec behaviour when it is absent (Q3).
- toolPaths handling in getEffectiveAgents (Q2).
- The branch in seedSelfModeToolDirs that depends on KNOWN_AGENTS membership and self mode, and the reason the code gives (Q1).
- detectInstalledAgents: the KB only names detectHomeInstalledAgents, with no registry-miss branch or host.exists path (Q4).
- Top-level field name under which the op id is recorded in runtime.json (Q9).
- Explicit return value of isUnansweredFailure for codes other than the three listed (Q11).
- Latency and performance figures: out of scope by design (Q12).

## Code verification (run 179, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The `seedSelfModeToolDirs` behaviour was stated. The `KNOWN_AGENTS` branch and its reason were not verified. |
| 2 | NOT_IN_KB | Declined. |
| 3 | NOT_IN_KB | Declined. |
| 4 | NOT_IN_KB | Declined. |
| 5 | CORRECT | The messages query runs a second time on a `no such column` error for `display_kind` or `_compressed_summary`, with `NULL AS` replacements, and other errors are rethrown (`packages/tool-hermes/src/session-adapter.ts:198-206`). |
| 6 | NOT_IN_KB | Declined. |
| 7 | PARTIAL | `writeSession` throws `ToolUnavailableError` with the stated message (`packages/tool-hermes/src/session-adapter.ts:267`). `deleteSession` was declined. |
| 8 | PARTIAL | The temp copy and its name were stated. The removal point was not verified. |
| 9 | PARTIAL | The op ids go into `attempts/<attempt>/runtime.json` (`src/workflow/runtimes/attempt.ts:32-34`). The top-level field name was not named. |
| 10 | CORRECT | A missing `sqlite3` throws `ToolUnavailableError` (`packages/tool-hermes/src/session-adapter.ts:145-148`). |
| 11 | PARTIAL | The three codes that return true are right (`packages/runtime-protocol/src/step-runtime.ts:46`). The answer missed that every other code returns false. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q5, Q10), PARTIAL 5/12 (Q1, Q7, Q8, Q9, Q11), INCORRECT 0/12, NOT_IN_KB 4/12 (Q2, Q3, Q4, Q6), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0%.
