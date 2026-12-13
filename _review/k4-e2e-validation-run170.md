# K4 end-to-end validation, run 170

Answers come from the knowledge base only. No source repository was read. Routing started at `README.md`, then followed to the component and module-detail documents it points to. Questions are in `_review/k4-questions-run170.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md §tool-joycode (`src/facts.ts`, `src/sessions.ts`); 42 §family.ts; 04_Tool_Adapters_Design.md §Layers | `facts.ts` holds the facts every command loads (`ToolFamilyFacts`). `sessions.ts:9` builds the adapter as `new CodexAdapter('joycode', storeDir, host)`. The KB gives the always-loaded versus loaded-where-first-used split, but no JoyCode-specific reason for keeping the adapter out of `facts.ts`. | not checked | pending |
| 2 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md §family.ts (`family.ts:12`, `:25`); 04_Tool_Adapters_Design.md §Layers and `registry.ts:26` | `ToolFamily` adds launch, platforms, token readers and the detector on top of `ToolFamilyFacts`. Launch, sessions and tokens load where first used. Conflict: 04 lists version detectors under always-loaded `BUILT_IN_FACTS`, but 42 places the detector in `ToolFamily`. | not checked | pending |
| 3 | 1 (component responsibility) | 42_Module_Detail_Tool_Packages.md §tool-muse `src/muse-session.ts` (`:20`, `:22` to `:28`, `:80`); 38_Module_Detail_Providers_Dashboard_Maintenance.md (`readTokenUsage`, `:32` to `:34`, caller `dashboard-collector.ts:1216` to `:1217`) | The reader runs in the teamai process (the dashboard collector and `/api/tokens` path), not in Muse Code. The KB does not give a reason for reading `XDG_DATA_HOME` at run time. It only says the data home is computed in the reader at `:20`. | not checked | pending |
| 4 | 2 (call relationships) | 08_Workflow_Engine_Design.md §flow step 7 (`onPath` at `local-driver.ts:554`, filter at `:717`) | Partly answered: the KB names `onPath` and its filter line, and says a step fails with `tool_unavailable` when no tool or runtime can take it. It does not name the two functions, their order, or the case that returns false without a lookup. | not checked | pending |
| 5 | 2 (call relationships) | 39_Module_Detail_Session_Flow_Pkg.md §session-flow/adapters/index.ts (`ADAPTER_REGISTRY` `:55` to `:81`, `instanceStore` `:98` to `:108`, `storeDirOf` `:147` to `:155`, `adapterAt` `:158` to `:166`) | Not answered: the KB shows built-in factories calling `definition.adapter(storeDir, SESSION_HOST)` and how an instance platform's store directory is found, but names no function that resolves an instance platform's factory or the method it calls. | not checked | pending |
| 6 | 3 (allowed or refused) | 39_Module_Detail_Session_Flow_Pkg.md §agent-session.ts `noAdapter` (`:147` to `:184`); 42_Module_Detail_Tool_Packages.md §tool-muse `facts.ts:20` (`readOnly: true`) | A `write` to a read-only platform such as `muse` makes `noAdapter` return a failure. `no_adapter` is in the failure-code list, but the KB does not quote the reason text or state the code for this branch. The code is inferred, not stated. | not checked | pending |
| 7 | 3 (allowed or refused) | 10_Hooks_Design.md §external interface (IF-06, handler at `hook-handlers.ts:1412`; `builtinHookDefs` `builtin-hooks.ts:527`); 04_Tool_Adapters_Design.md §descriptor (`hooks: HooksChannels`, `definition.ts:443`) | Not answered: `subagent-stop` is registered unconditionally in the handler table, but the KB names no field or function that decides whether a JoyCode SubagentStop built-in is written. `definition.ts:443` is the nearest per-tool field, and the KB does not show it deciding this. | not checked | pending |
| 8 | 4 (where data is stored) | 42_Module_Detail_Tool_Packages.md §tool-muse `src/muse-session.ts` (`:20`, `:22` to `:28`, `:80`) | Lookup root is `$XDG_DATA_HOME`, else `~/.local/share`, then `<dataHome>/muse/sessions/<year>/<month>/<day>/<id>/session.jsonl`, with numeric folders newest first. A missing file gives empty token usage (`:80`). The KB does not say how a blank variable is treated, so the blank-value fallback is not answered. | not checked | pending |
| 9 | 4 (where data is stored) | 42_Module_Detail_Tool_Packages.md §tool-joycode (`definitions.ts:8`, `facts.ts:8`); 45_Deep_Branches_Config_Stores_Ledger.md §`sessionStoreDir` (`locate.ts:1680` to `:1682`) | `/srv/jc/sessions`: the tool home comes from the moved `JOYCODE_HOME`, and the store is the `sessions` directory under it. Medium confidence, because the KB does not state the absolute-path case explicitly. | not checked | pending |
| 10 | 5 (error or failure) | 42_Module_Detail_Tool_Packages.md §tool-muse `src/launch.ts` (`readMuseExec`, `:9` to `:36`; `:16` to `:20`; `:25`) | The reader returns `failed` with the reason when the terminal state is not `completed` or the text is empty. Partly answered: the KB does not say whether whitespace-only text counts as empty, or what is returned when no reason is present. | not checked | pending |
| 11 | 5 (error or failure) | 36_Module_Detail_Workflow_Runtime.md §steps/prompt.ts (`stepTool` `:63` to `:70`; `launchToolFor` `:120`, `:124`); 42_Module_Detail_Tool_Packages.md §tool-joycode (`launch: 'none'`, `definitions.ts:28`) | `launchToolFor` returns `tool_unsupported`, because JoyCode has no launch target. The KB gives the code but not the message text. 35_Module_Detail_Workflow_Core.md §member-tools lists `TEAMAI_AI_TOOL` first in a different list, so the 36 precedence is the one used here. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md §Cognitive boundary, "Explicitly not covered" (performance, load and latency figures; runtime behaviour not verified by running the CLI) | Declined: the knowledge base does not cover latency or wall-clock figures for `muse exec` on a member machine. | not checked | pending |

## KB gaps

- **Q4 `onPath` callees.** The local driver's PATH check, its two called functions, and the early-false case are missing. 08 names only the line numbers, and 35 (Workflow Core detail) does not cover `onPath`.
- **Q5 instance adapter factories.** How an instance platform's adapter factory is resolved, and which method it calls, is not documented in 39.
- **Q7 per-tool SubagentStop.** No documented field or function decides whether a built-in `subagent-stop` hook is written for a given tool. 10 does not cover this.
- **Q8 and Q10 blank and whitespace handling.** Not documented: how a blank `XDG_DATA_HOME` is treated in the Muse lookup, whether whitespace-only text counts as empty in `readMuseExec`, and the result when no reason is present.
- **Q6 and Q11 message text.** The exact reason strings for the `noAdapter` read-only refusal and for `tool_unsupported` in `launchToolFor` are not quoted. The code for the read-only branch is inferred.
- **Q1 and Q3 design reasons.** The KB records where the JoyCode adapter sits and where the Muse reader reads `XDG_DATA_HOME`, but not why. Neither reason is documented.
- **Conflict: detector ownership.** 04 lists version detectors under always-loaded `BUILT_IN_FACTS`. 42 places the detector in `ToolFamily`.
- **Conflict: two precedence lists for `TEAMAI_AI_TOOL`.** 35 (`member-tools`) puts the env var first. 36 (`stepTool`) puts it after `--tools` and `workflows.tools`. The two lists serve different functions, but the KB does not explain the relationship.
- **Q12 latency.** Excluded by design. The KB has no latency or timing data for a headless `muse exec` call.
- **Freshness.** The KB was generated on 2026-11-28 at baseline `56fabd9e`. No claim was checked against source, as the run rules forbade reading the repository.

## Code verification (run 170, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The `facts.ts` and `sessions.ts` split was stated. The JoyCode-specific reason was declined. |
| 2 | PARTIAL | The `ToolFamily` additions were stated. The detector-ownership conflict was flagged. `family.ts` was not verified. |
| 3 | PARTIAL | The reader's own comment says the reader is Muse's stop hook, which inherits Muse's environment, so `XDG_DATA_HOME` is read live (`packages/tool-muse/src/muse-session.ts:13-16`). The answer missed this and said the KB gave no reason. |
| 4 | NOT_IN_KB | Declined. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | The read-only refusal is right in outline. The reason text and code were declined. |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | A blank `XDG_DATA_HOME` is trimmed to empty and falls back to `~/.local/share` (`packages/tool-muse/src/muse-session.ts:20`). The answer declined this case. |
| 9 | CORRECT | The JoyCode home moves with `JOYCODE_HOME` (`packages/tool-joycode/src/definitions.ts:8`), and the store is `sessions` under it (`packages/tool-joycode/src/facts.ts:8`). The absolute-path case is consistent with the `env` move. |
| 10 | PARTIAL | `!text` after trim fails the reader, and a missing reason becomes `failed(undefined)` (`packages/tool-muse/src/launch.ts:23-25`). The answer said it was not stated, but the rule follows from this line. |
| 11 | PARTIAL | `tool_unsupported` is the code (`src/workflow/steps/prompt.ts:124`). The message was not quoted. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q9), PARTIAL 7/12 (Q1, Q2, Q3, Q6, Q8, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 3/12 (Q4, Q5, Q7), BOUNDARY_OK 1/1.
E2E accuracy = (1 + 1) / 12 = 16.7%.
