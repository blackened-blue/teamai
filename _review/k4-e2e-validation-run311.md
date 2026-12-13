# K4 end-to-end validation, run 311

Purpose: the round after run 310 (58.3%). Runs 310 and 311 are not a pair, because run 310 is below 80%.

Method: the candidate files were chosen with `random.Random(311).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The questions were written from export and file names only, and kept outside the knowledge base until the answering agent finished. The answers came from a fresh `claude -p` process with Read, Grep and Glob, started in the knowledge-base directory. The grading was done by reading the code in `src/`.

Independence: the answering agent ran without the question file in the knowledge base. The tool cannot stop it from grepping `_review/`, and the prompt asked it not to, so the answers are not fully independent.

Chosen files: `src/webhook.ts`, `src/env-resolution.ts`, `src/env-listing.ts`, `src/skill-use.ts`, `src/cli-int.ts`, `src/manifest-schema.ts`, `src/mr-hint.ts`, `src/cursor-user-rules.ts`.

| No. | Type | Retrieved document | AI answer summary | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 | 34_Module_Detail_Root_C.md:744-745 | `sendWebhook` sends signed event payloads to matching endpoints. | Export at `src/webhook.ts:11`. Payload details not re-checked. | CORRECT |
| 2 | 1 | 32_Module_Detail_Root_A.md:945 | `envListing` lists values and sources, never secret values. | Export at `src/env-listing.ts:36`. Details not re-checked. | CORRECT |
| 3 | 1 | 32_Module_Detail_Root_A.md:333-334 | Throws `<name> must be an integer >= <min>` below `min`. | Matches `src/cli-int.ts:7-15`. | CORRECT |
| 4 | 1 | 32_Module_Detail_Root_A.md:591 | Returns the own path when it is a directory, otherwise undefined. | Matches `src/cursor-user-rules.ts:43-47`. | CORRECT |
| 5 | 2 | 33_Module_Detail_Root_B.md:635 | Names `push.ts`, `contribute.ts`, `namespaced-entries.ts`. | Callers also include `push-namespaces.ts`, `review-branch.ts`, `resources/resolver.ts`, `resources/agents.ts`, `utils/learnings-roots.ts`, `scorers/cache.ts`, `workflow/cache.ts`. The answer was incomplete; the KB is fixed in 33. | PARTIAL |
| 6 | 2 | 34_Module_Detail_Root_C.md:581 | Names `hook-handlers.ts:968` only. | `buildHintMessage` is also called from `src/todowrite-hint.ts`. The answer was incomplete; the KB is fixed in 34. | PARTIAL |
| 7 | 3 | 33_Module_Detail_Root_B.md:630-631 | No: `CON` is rejected by the device-name rule. | `WINDOWS_DEVICE_NAME` matches `con` case-insensitively (`src/manifest-schema.ts:46`), so the schema refuses `CON`. | CORRECT |
| 8 | 4 | 33_Module_Detail_Root_B.md:632 | Defined at `manifest-schema.ts:82`; members not listed. | Members are `env`, `hooks`, `mcp`, `models`, `docs`, `wiki`, `workflows`, `prompts`, `scorers`, `benchmarks` (`src/manifest-schema.ts:82-93`). The answer did not list them; the KB is fixed in 33. | PARTIAL |
| 9 | 5 | 34_Module_Detail_Root_C.md:743 | Not stated. | With no webhook setting, `getWebhookSharing` gives `enabled: false` and no endpoints (`src/types.ts:4332-4356`). The KB lacked it and is fixed in 34. | NOT_IN_KB |
| 10 | 5 | 39_Module_Detail_Session_Flow_Pkg.md:168 | Not stated. | With no delivered team skill copy, it returns two empty records (`src/skill-use.ts:357-392`). The KB lacked it and is fixed in 39. | NOT_IN_KB |
| 11 | 6 | README.md:94 | Cannot be answered from the KB. | Correct boundary answer. | BOUNDARY_OK |
| 12 | 6 | 32_Module_Detail_Root_A.md:592 | Cannot be proven from code reading; not run on either OS. | Correct boundary answer. | BOUNDARY_OK |

```
CORRECT:        5 / 12   (Q1, Q2, Q3, Q4, Q7)
PARTIAL:        3 / 12   (Q5, Q6, Q8)
INCORRECT:      0 / 12
NOT_IN_KB:      2 / 12   (Q9, Q10; KB gaps, fixed)
BOUNDARY_OK:    2 / 2    (Q11, Q12)
E2E accuracy = (5 + 3) / 12 = 66.7%
```

Fixes made in this run: `33_Module_Detail_Root_B.md` (`isSafeNamespaceSegment` callers, `HAND_DECLARED_RESOURCE_TYPES` members), `34_Module_Detail_Root_C.md` (`loadWebhookConfig` with no config, `buildHintMessage` callers), `39_Module_Detail_Session_Flow_Pkg.md` (`deliveredTeamSkills` with no copy).
Caveat: grades for Q1 and Q2 cover the export and location; the payload and filter details were not re-checked line by line.
