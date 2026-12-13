# K4 E2E validation, run 145

Source: `_review/k4-questions-run145.md` (12 questions). Answers come from the knowledge base only. No source repository was read.

Routing used: README.md "Retrieval routing guide", Rule 1 (one component). The README routes runtime questions to `05_Runtimes_Design.md`; that document does not cover `sweep`, `journal`, `warm`, `deadline` or `bounded-tail`. File-level detail was found through the module index (`29_Module_Index_Packages_A.md`, `30_Module_Index_Packages_B.md`) and then read in `41_Module_Detail_Packages_Core.md` (runtime-sandbox section) and `42_Module_Detail_Tool_Packages.md` (`src/confined-launch.ts`). `35_Module_Detail_Workflow_Core.md` (`confined-launch.ts` section) was also read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, `deadline.ts` (`by`, `BOUND_MS`, :3, :12, :13-22) | `by()` races the work against a timer and resolves to `{kind:'done', value}` or `{kind:'late'}`; it does not cancel or abort `work`, which keeps running after `late`. | not checked | pending |
| 2 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, `bounded-tail.ts` (`boundedEnds`, :59-77, :74) | When cut, it keeps the first `head` units and the last `tail` units, joined by a newline; the KB records no marker text for the dropped middle and does not describe a separate `text()` on `boundedEnds`. | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, `warm.ts` (`removeLeftScratch`, :51-60, :55, :58) | It deletes `teamai-warm-<pid>-*` folders in `os.tmpdir()` whose process is no longer running (:55); when the owning uid can be checked, it must match (:58). | not checked | pending |
| 4 | 2 (call relationships) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, `sweep.ts` (:17, :89-91) and `deadline.ts` | The bound is `by` at `sweep.ts:89` with `SWEEP_MS = 6 * COMMAND_MS` (:17); a late result only writes a warning and `sweep` goes on, so it does not wait. Partly declined: the KB does not name `removeOrphans`, and the value of `COMMAND_MS` is not recorded. | not checked | pending |
| 5 | 2 (call relationships) | 42_Module_Detail_Tool_Packages.md, `src/confined-launch.ts` (`confinedStdin` :70, `confinedArgs` :39, callers `confined.ts:313-388`); 35_Module_Detail_Workflow_Core.md, `confined-launch.ts` section | `confinedStdin` sends only the request when the prompt goes in a file, else the request plus the prompt; `confined.ts` writes the prompt to a file in its temp directory, which suggests the file branch for Claude but the KB does not confirm it. The `confinedArgs` field that carries the prompt is not recorded. Partial answer. | not checked | pending |
| 6 | 3 (allowed or refused) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, `sweep.ts` (:45, :48, :50-51) | No, it is not destroyed: the deciding check is "whose place has no record" (:48), so a sandbox with a place record is not an orphan. | not checked | pending |
| 7 | 3 (allowed or refused) | 42_Module_Detail_Tool_Packages.md, `src/confined-launch.ts` (`confinedVariables`, :14-15, comment :4) | The list is the common environment names (proxy and base variables, comment :4) plus the profile's own `env`, so it includes `FOO`; the KB does not list the common names, so whether `ANTHROPIC_API_KEY` is included is not answered (declined). | not checked | pending |
| 8 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, `journal.ts` (layout header :9-20, `saveExec` :157-162, `write` :84-89) | `saveExec` indexes the op first at `places/<handle>/<op>` (:159-161), then writes the exec record to `ops/<op>.json`; writes go through a `.tmp` file and rename (:84-89), which the KB does not confirm specifically for `saveExec`. | not checked | pending |
| 9 | 4 (where data is stored) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, `journal.ts` (`journal(root)` :91-176, `instances()` :145-153, `owner` :131) | The instances record is `instances.json`, read at :146 under the journal root (the full path is not spelled out); `owner` is the first 16 hex characters of SHA-256 over `path.resolve(root)` (:131). | not checked | pending |
| 10 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, `journal.ts` (`read` :70-77), `sweep.ts` (:50-51), `runtime.ts` (`open` :165-296, `reattach` :342-360) | Sweep keeps that sandbox and does not destroy it (:50-51); `read` throws an error naming the file (:75). Whether the runtime's `open` fails because of it is not recorded (declined for that part). | not checked | pending |
| 11 | 5 (error or failure) | 41_Module_Detail_Packages_Core.md, runtime-sandbox, `sweep.ts` (:70-76, :75) and `runtime.ts` `removeSandbox` (:363-368) | The KB says sandboxes of one attempt are destroyed, then `release` runs, and a failure is one warning (:75); it does not say whether `release` still runs after a partial destroy failure, and the warning's text and fields are not recorded (uncertain). | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" (performance, load and latency figures); 05_Runtimes_Design.md, Monitoring | Declined: the KB records no measured sweep duration; it records only the static timeout `SWEEP_MS = 6 * COMMAND_MS` (sweep.ts:17), which is not a measurement. | not checked | pending |

## KB gaps

- README routing sends runtime questions to `05_Runtimes_Design.md`, which does not cover `sweep.ts`, `journal.ts`, `warm.ts`, `deadline.ts` or `bounded-tail.ts`. Those answers exist only in the file-level module detail (`41_...`), reached through the module index; the routing table does not point there.
- `sweep.ts`: the function wrapped by `by` at :89 is not named in the KB (the question's `removeOrphans` is not in any document), and `COMMAND_MS` has no recorded value.
- `confined.ts` and `confined-launch.ts`: which `confinedStdin` branch the Claude path takes, and which `confinedArgs` field carries the prompt, are not recorded. The list of common environment names in `confinedVariables` is not recorded, so `ANTHROPIC_API_KEY` cannot be checked.
- `journal.ts`: the full path of `instances.json` is not spelled out; whether `saveExec` uses the same tmp-and-rename `write` path is not confirmed.
- Runtime `open` behaviour when an existing place record is unreadable is not recorded.
- `sweep.ts`: whether `release` runs after a partial destroy failure, and the text and fields of that warning, are not recorded.
- Measured timing (question 12) is outside the KB by design; no run data is recorded.

## Code verification (run 145, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `by()` races the work against a timer and returns `{ kind: 'done' }` or `{ kind: 'late' }`, and `work` keeps going (`packages/runtime-sandbox/src/deadline.ts:12-30`). |
| 2 | PARTIAL | `boundedEnds` is in `packages/runtime-sandbox/src/bounded-tail.ts:59`. The middle marker and the `text()` method were declined. |
| 3 | PARTIAL | The scratch-folder rule was stated. Not verified in this pass. |
| 4 | PARTIAL | The `by` bound on `sweep.ts` and the non-waiting late result were stated. `removeOrphans` and `COMMAND_MS` were declined. |
| 5 | PARTIAL | The stdin-or-file branch was stated with a caveat. The `confinedArgs` field was declined. |
| 6 | CORRECT | `sweep.ts` treats a sandbox as an orphan only when `journal.place(handleOf(key)) === undefined` (`packages/runtime-sandbox/src/sweep.ts:48`), so a sandbox with a place record is kept. |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | The op index and exec record were given. The write path was flagged as unconfirmed. |
| 9 | CORRECT | `instances.json` is under the journal root (`packages/runtime-sandbox/src/journal.ts:146`), and `owner` is the first 16 hex of SHA-256 over `path.resolve(root)` (`:131`). |
| 10 | PARTIAL | The sweep keeps the sandbox. The runtime `open` effect was declined. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q1, Q6, Q9), PARTIAL 6/12 (Q2, Q3, Q4, Q5, Q8, Q10), INCORRECT 0/12, NOT_IN_KB 2/12 (Q7, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
