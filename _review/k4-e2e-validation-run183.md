# K4 E2E validation, run 183

Method: answered from the knowledge base only. Route followed: `README.md` (routing rules 1 to 4, cognitive boundary) → `23_Module_Index_Root_C.md` (locates `src/session-trends.ts`, `session-owners.ts`, `team-push.ts`) → `34_Module_Detail_Root_C.md` (sections for those files) → `12_Dashboard_Design.md` (API-04, CF-06) → `teamai-cli-Technical-Architecture.md` (§2.2, §3.5, §6.1) → `09_Sessions_and_Scoring_Design.md` (read; no session-trends content). No file outside the knowledge base was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `34_Module_Detail_Root_C.md`, section `session-trends.ts` | Declined: the KB does not record `computeDailyStatsDelta` or which counter is signed; the section lists only types, the fold, tolerant count reads and the strict parse. | not checked | pending |
| 2 | 1 (component responsibility) | `34_Module_Detail_Root_C.md`, section `session-trends.ts` | Declined: `summarizeSessionCosts`, its windows, day field and exclusions are not recorded. | not checked | pending |
| 3 | 1 (component responsibility) | `34_Module_Detail_Root_C.md`, section `session-trends.ts` | Declined: `takeDailySession` and its `taken` and `left` flags are not recorded. | not checked | pending |
| 4 | 2 (call relationships) | `12_Dashboard_Design.md`, API-04 row (`:568`, BR-04 `:570`); `34_Module_Detail_Root_C.md`, `session-trends.ts` callers; `teamai-cli-Technical-Architecture.md`, §3.5 | Partial: API-04 lists `aggregateDailySessions` and `summarizeTrendWindow` as its handlers, and the member's own sessions only; the inputs each receives and `summarizeSessionCosts` (not in any dashboard route row) are not recorded. | not checked | pending |
| 5 | 2 (call relationships) | `34_Module_Detail_Root_C.md`, section `session-trends.ts` | Declined: how `requestDaily` is derived from `segments`, and the fallback supplier, are not recorded. | not checked | pending |
| 6 | 3 (allowed or refused) | `34_Module_Detail_Root_C.md`, section `session-trends.ts` (`parseRequestDaily` strict parse, `:137`) | Partial: `parseRequestDaily` is a strict `RequestDailySchema.parse` that throws on invalid input, so the KB points to a throw, not a kept day; the schema's field types are not recorded, so the result for `"abc"` is unconfirmed. | not checked | pending |
| 7 | 3 (allowed or refused) | `34_Module_Detail_Root_C.md`, section `session-owners.ts`; `12_Dashboard_Design.md`, CF-06 | Partial: the owners log is `session-owners.jsonl` in the machine dashboard dir; `recordSessionOwners`, its duplicate check and append-failure behaviour are not recorded. | not checked | pending |
| 8 | 4 (where data is stored) | `34_Module_Detail_Root_C.md`, sections `session-owners.ts` (`:36`, `:40-47`), `session-outcomes.ts` (`:97-98`), `team-push.ts`; `teamai-cli-Deployment-Architecture.md`, §4 data home rows | Partial: each scope keeps its own snapshot under its data home (`reported-outcomes.json` is the only worked example); `scopeSnapshotPath` and `writeReportedDailySessions` paths, and the teamai-home branch, are not recorded, so neither path is confirmed. | not checked | pending |
| 9 | 4 (where data is stored) | `34_Module_Detail_Root_C.md`, `session-owners.ts`; `12_Dashboard_Design.md`, CF-06 | Answered by joining two sections: `<teamai home>/dashboard/session-owners.jsonl`; each line holds `sessionId` and `dataHomeKey`; the function that appends lines is not recorded (the index lists only readers). | not checked | pending |
| 10 | 5 (error or failure) | `34_Module_Detail_Root_C.md`, `session-trends.ts` (`SnapshotCountSchema`, `:119-120`) | Partial: the only tolerant rule is `z.number().catch(0)`, so a non-number count reads as 0 without a throw; whether `parseDailySnapshot` uses it for `prompts` is not recorded. | not checked | pending |
| 11 | 5 (error or failure) | `34_Module_Detail_Root_C.md`, section `session-trends.ts` | Declined: `takeDailySession` and its handling of a date missing from the left snapshot are not recorded. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Explicitly not covered" (performance, load and latency figures) | Declined: the KB excludes performance and latency figures, and records no benchmark timings. | not checked | pending |

## KB gaps

- **`session-trends.ts` function bodies.** `computeDailyStatsDelta`, `summarizeSessionCosts`, `takeDailySession`, `summarizeTrendWindow`, `parseDailySnapshot` and the `requestDaily` derivation are absent from the routed sections (Q1, Q2, Q3, Q4 in part, Q5, Q10, Q11). The module index (`23_Module_Index_Root_C.md`, "Not verified") says these rows were checked against bodies, but the module detail records only types, the fold, `SnapshotCountSchema` and `parseRequestDaily`.
- **Schema fields.** `RequestDailySchema` and `DailySessionSnapshot` field types are not recorded, so strict-parse outcomes cannot be confirmed (Q6).
- **`session-owners.ts` writer.** `recordSessionOwners`, its duplicate check and append-failure handling are not recorded; only readers are listed (Q7, Q9).
- **`team-push.ts` daily-sessions path.** `writeReportedDailySessions` and `scopeSnapshotPath` paths for both scope types are not recorded (Q8).
- **Performance.** No timing figures by design (Q12).
- **Routing reach.** Routing reaches these functions only through the module index and module detail. The deep-branch documents (`44_` to `81_`) and the `graph/` set were not opened because the routing did not name them. They may hold the missing material and should be checked in a later run; this run did not check them.
- **Data-home inconsistency.** `12_Dashboard_Design.md` CF-06 and `teamai-cli-Deployment-Architecture.md` put the dashboard files at `<teamai home>/dashboard`. `teamai-cli-Technical-Architecture.md` §2.2 and §6.1 put them at `<data home>/dashboard`, which for a workspace scope would be `~/.teamai/projects/<slug>/dashboard`. The two readings conflict for workspace scope, so Q7 and Q9 depend on which is right.

## Code verification (run 183, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. |
| 2 | NOT_IN_KB | Declined. |
| 3 | NOT_IN_KB | Declined. |
| 4 | PARTIAL | The API-04 handlers were stated. The inputs to each function were declined. |
| 5 | NOT_IN_KB | Declined. |
| 6 | INCORRECT | The answer said `parseRequestDaily` throws on invalid input. `parseRequestDaily` is `RequestDailySchema.parse` (`src/session-trends.ts:137`), and its per-day cost fields use `SnapshotCountSchema`, which is `z.number().catch(0)` (`:120-125`). So `"abc"` for `costMicros` becomes 0 and the day is kept with `pricedRequests` 3. |
| 7 | PARTIAL | The log path `session-owners.jsonl` in the machine dashboard dir and the line shape were stated (`src/session-owners.ts:56`, `:77`). The append and duplicate behaviour were declined. The append happens at `:321`. |
| 8 | PARTIAL | `scopeSnapshotPath` returns `snapshotPathIn(getDataHome(config), name)` for a scope config and the shared path otherwise (`src/team-push.ts:201-203`). The answer did not give the paths. |
| 9 | CORRECT | `<teamai home>/dashboard/session-owners.jsonl` (`src/session-owners.ts:56`, `:77`), and each line holds `sessionId` and `dataHomeKey` (`:321`). The function that appends is `recordSessionOwners` in the same module. |
| 10 | PARTIAL | `SnapshotCountSchema` is `z.number().catch(0)`, so a non-number count reads as 0 (`src/session-trends.ts:120`). Whether `parseDailySnapshot` applies it to `prompts` was not settled. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q9), PARTIAL 4/12 (Q4, Q7, Q8, Q10), INCORRECT 1/12 (Q6), NOT_IN_KB 5/12 (Q1, Q2, Q3, Q5, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
