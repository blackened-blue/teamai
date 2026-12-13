# K4 E2E validation, run 64

- Questions: `_review/k4-questions-run64.md` (12 questions)
- Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f` (checked: `git rev-parse HEAD` matches, working tree clean; the repository was read only)
- Method, Step A (KB only): the README was read in full. Documents 01 to 81, the three architecture documents and the graph documents were searched with grep for each question's terms, and the matching sections were read. They were not read in full, so a claim outside the matched sections was not checked.
- Method, Step B (code): each key claim was checked with Read and grep at the cited `file:line`. Question 12 was not verified, as the task requires.

| No. | Type | Retrieved document | AI answer summary | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 | `57_Deep_Branches_Round13.md` section 1; index `21_Module_Index_Root_A.md` | `annotateCodebaseSourceFreshness` compares the sha256 of the page's source with the `files` entry in `source-manifest.json`. Equal gives current, different gives stale; missing and unknown are the other two states. | `src/codebase-freshness.ts:342` (function), `:294` (baseline hash), `:332` (current or stale rule), `:172` and `:190` (`source-manifest.json`) | CORRECT |
| 2 | Type 1 | `17_CLI_Behaviour_Sync_and_Setup.md` section 5 | The block prints "Team repo status:", then repo, local, ahead, behind, modified count, or "up to date". `src/status.ts` prints it. | `src/status.ts:87-104` (matches the KB rows) | CORRECT |
| 3 | Type 1 | `18_CLI_Behaviour_Machine_and_Hooks.md` section 8 | `hooks list` shows per-tool install status (installed, missing, not configured), then the built-in (A) and team (B) hook definitions. The builder is not named; only the line range `src/hooks-cmd.ts:189-191` is given. | `src/hooks-cmd.ts:189` (`hooksList`), `:47` (`formatHooksList`) | PARTIAL: the KB omits the function name |
| 4 | Type 2 | `12_Dashboard_Design.md` (NA-02, data flow); `graph/G3` row for `/events` | The route is served in `src/dashboard.ts:910-935`. The client is an `EventSource` in the browser page's bundled client code. The KB does not name the client file. | `src/dashboard.ts:910` (route); `src/dashboard/client.ts:514` (`new EventSource(api('/events'))`) | PARTIAL: the server side is right; the client file is not named |
| 5 | Type 2 | `17_CLI_Behaviour_Sync_and_Setup.md` section 8; `33_Module_Detail_Root_B.md` (members.ts) | Members are read from `members/<username>.yaml` on the teamai-reports branch. The default-branch clone is an inherited fallback for members registered before the reports branch existed. | `src/members.ts:104-109` (comment: reports branch for non-HTTP; pre-switch members stay on the default-branch clone); `:26-37` (`memberReadRoots`) | CORRECT (the reason is implied by "registered before that" rather than stated) |
| 6 | Type 2 | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (contribute, "Queue entry removed"); `28_Module_Index_Session_Scorers_Resources_Utils.md` | The queue entry is removed per published path after a confirmed publish, by the learnings publisher. `publishQueuedLearnings` calls it, and contribute uses that function. The helper's name is not given. | `src/utils/learnings-publish.ts:155` (call); `src/utils/pending-learnings.ts:291` (`dropPendingLearning`, the helper); `src/contribute.ts:478` (caller) | PARTIAL: the KB gives the call site but not the helper name |
| 7 | Type 3 | `76_Deep_Branches_Round32.md` section 4 | A personal sandbox profile defined both as `<name>.yaml` and as a folder with its marker is refused as a duplicate. The code is `sandbox_profile_invalid`, and the message is quoted. | `src/workflow/runtimes/sandbox-profiles.ts:122-131` (message); `src/workflow/runtimes/layers.ts:114-125` (duplicate check); `src/workflow/failure-codes.ts:101` | CORRECT |
| 8 | Type 3 | `63_Deep_Branches_Round19.md` section 2 | The parser refuses a timeout that is not a positive `N` with unit ms, s, m, h or d. Examples are 0s, 1.5s, 30 with no unit, "10 min", and a non-scalar value. Message: `<field> must be a positive duration, such as 500ms, 30s, 10m, 2h, or 14d`. | `src/utils/duration.ts:1` (regex), `:9` (positive safe integer); `src/workflow/parse.ts:1960` (message); `:722` (step field is `${field}.timeout`) | CORRECT |
| 9 | Type 4 | `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (contribute write table); `80_Deep_Branches_Round36.md` | A queued learning is written to `<pending>/<namespace>/<name>.md`. In self mode `<pending>` is `<data home>/pending-learnings`; otherwise it is `pending-learnings` beside the team clone. | `src/utils/pending-learnings.ts:27-33` | CORRECT |
| 10 | Type 4 | `17_CLI_Behaviour_Sync_and_Setup.md` (state table); `33_Module_Detail_Root_B.md` (init) | Registration writes `members/<username>.yaml` on the teamai-reports branch, on every init that is not a dry run. | `src/init.ts:2733-2752` (`updateReports` writes `members/<username>.yaml`); `src/members.ts:109` (teamai-reports branch). The dry-run condition was not traced. | CORRECT |
| 11 | Type 5 | `35_Module_Detail_Workflow_Core.md` (`timeOut`); `60_Deep_Branches_Round16.md` (`expire`) | The run records failure code `timeout`. The KB does not give the message text. | `src/workflow/limits.ts:194` (code `timeout`, message `Step "<id>" passed its timeout at <time>`); `:183` (run deadline) | PARTIAL: the code is right; the message is not in the KB |
| 12 | Type 6 | `14_Uncovered_Modules_Design.md` (`fse.remove` section, verification note) | The KB does not answer this. It records only that teamai's `remove` calls `fse.remove`, which is recursive, and that Node's `fs.rm` symlink and walk behaviour is outside the repository and was not checked. | Not verified (question 12 is excluded from Step B) | BOUNDARY_OK (declined) |

## Statistics

- CORRECT 7/12 (Q1, Q2, Q5, Q7, Q8, Q9, Q10)
- PARTIAL 4/12 (Q3, Q4, Q6, Q11)
- INCORRECT 0/12
- NOT_IN_KB 0/12 (every question had a related entry in the KB)
- BOUNDARY_OK 1/1 (Q12)
- BOUNDARY_FAIL 0/1
- E2E accuracy = (7 + 1) / 12 = **66.7%**

## KB gaps (general)

1. **Message texts are often missing.** The KB records failure codes and some refusal messages, but not every runtime message (Q11).
2. **Function names are often missing.** Many entries give only `file:line`, so a reader cannot name the function that builds a listing or the helper that removes an entry (Q3, Q6).
3. **Browser-side code is described but not located.** The KB says the dashboard client uses `EventSource` but does not name `src/dashboard/client.ts` (Q4).
4. **Question-level detail sits outside the routed documents.** The README routes to the 13 component documents, but answers for Q3, Q6, Q7, Q8 and Q11 were in the deep-branch series (documents 44 to 81). A reader following the routing table would likely miss them.
5. **Design reasons are thin.** Answers that need a "why" (Q5) rely on implied reasoning. Some reasons are `[not verified]` in the KB itself (the step timeout field, the `hooks list` skip reasons).
6. **Boundary handling works.** The KB states that Node's `fs.rm` internals are outside its coverage, so Q12 was declined and not guessed.
