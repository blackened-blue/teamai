# K4 end-to-end validation, run 142

Answers are from the knowledge base only (routing from README.md; no repository source was read). Code verification and result columns are left for the review pass.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 01_Shared_Utilities_Design.md; 28_Module_Index (utils row); 40_Module_Detail, section src/utils/jsonl-store.ts (:1176-1183) | Partial: when the lock stays held past the append budget (250 ms), the record goes to a side file `<name>.pending-<uuid>.jsonl`; the return value to the caller is not documented, and the name appendJsonl does not appear in the KB. | not checked | pending |
| 2 | 1 (component responsibility) | 28_Module_Index (utils row, canonical-json.ts); 40_Module_Detail, section src/utils/canonical-json.ts (:965-968) | Partial: keys are sorted and the value is serialised by JSON.stringify of a copy; the index says undefined fields are dropped; the KB does not describe a Date value, so that part is not answered. | not checked | pending |
| 3 | 1 (component responsibility) | 01_Shared_Utilities_Design.md; 28_Module_Index (utils row, hook-source.ts); 40_Module_Detail, section src/utils/hook-source.ts (:1135-1138) | `hookSourceMatches` returns false for a missing file and true for identical text; otherwise it compares normalised sources with the launcher Node and entry paths masked, and requires every launcher path to be an existing file (index) and absolute (detail). The two sections differ in detail (see gaps). | not checked | pending |
| 4 | 2 (call relationships) | 28_Module_Index (utils row); 40_Module_Detail, section src/utils/hook-source.ts (:1138); 22_Module_Index_Root_B (opencode-hooks row); 33_Module_Detail_Root_B, section opencode-hooks.ts (:711-718) | Only one importer is recorded: src/doctor.ts (import at :14, call at :613). The KB does not record src/opencode-hooks.ts calling it, and the expected text passed is not documented, so the premise of the second half is not supported. | not checked | pending |
| 5 | 2 (call relationships) | 41_Module_Detail_Packages_Core, section runtime-sandbox step.ts (`outcomeOf` :171-196); 35_Module_Detail_Workflow_Core (confined-launch.ts :249-262; confined-step.ts :285-300); 42_Module_Detail_Tool_Packages, tool-core stdout.ts (:422-426) and tool-launch call-launch.ts (:695-701) | Declined for confined.ts: the KB has no trace from packages/runtime-tools/src/confined.ts to a function named outcomeOf, which exists only in packages/runtime-sandbox/src/step.ts with codes failed and tool_failed. The reader of the error text (tool-core stoppedOnUsageLimit, stdout.ts :47) is documented for other callers, not confined.ts. | not checked | pending |
| 6 | 3 (allowed or refused) | 40_Module_Detail, section src/utils/hook-source.ts (:23, :28, :30); 28_Module_Index (utils row) | Not settled by the KB: the detail says each launcher argument must be an absolute path (:23), so a relative NODE path would fail that check, but the index says the Node path is masked before comparison, which would hide the difference. The deciding check cannot be named with confidence. | not checked | pending |
| 7 | 3 (allowed or refused) | 40_Module_Detail, section src/utils/path-safety.ts (:1241-1244); 28_Module_Index (utils row, resolveReal :66) | No: assertSafePath resolves symlinks first, then throws "Path traversal detected" when the resolved target is outside every allowed root (:15-26), so a symlink that points outside is refused. | not checked | pending |
| 8 | 4 (where data is stored) | 15_Additional_Modules_Design, section 2 Env secret store (Where values are stored, :107-120) | Team values are in `<teamai home>/secrets/teams/<sha256>.json`; the hash is of the configured repo URL (normalised by repoIdentity), not teamai.yaml's repo field; machine values are in `<teamai home>/secrets/machine.json`, both written at mode 0600. The base path of `<teamai home>` is not restated in that section. | not checked | pending |
| 9 | 4 (where data is stored) | 40_Module_Detail, section src/utils/jsonl-store.ts (:1178-1181); header :2-11 | Beside the store file: `<file>.lock` is the lock, and when the lock stays held a side file `<name>.pending-<uuid>.jsonl` is written; the default file mode is 0600. | not checked | pending |
| 10 | 5 (error or failure) | 40_Module_Detail, section src/resources/secrets.ts (:847-852); 28_Module_Index (resources row, secrets.ts) | Partial: the reader returns `{ ok: false, reason }` for a YAML parse error, a missing top-level `secrets:` key, or a schema mismatch. The KB does not state the key-name rule (the env-key shape is in env-key.ts, not restated) or whether one bad key drops only itself, so whether API_TOKEN comes through is not settled. | not checked | pending |
| 11 | 5 (error or failure) | 42_Module_Detail, tool-core usage-limit.ts (`isUsageLimitText` :10-11) and stdout.ts (`stoppedOnUsageLimit` :47); 35_Module_Detail, confined-step.ts (:298) and confined-launch.ts (:261); 42_Module_Detail, tool-launch call-launch.ts (:699) | Not settled for confined.ts: the KB gives usage_limited when a reply matches a usage-limit text, and confined_failed when a confined run throws, but the listed patterns are "you've hit your usage limit" and "claude ai usage limit reached", so "You've hit your limit" is not confirmed to match. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, Cognitive boundary, "Explicitly not covered" (Performance, load and latency figures); 01_Shared_Utilities_Design.md, Monitoring and Alerting | Declined: the KB records no latency, load or p95 figures for the lock wait; the repo's documents describe benchmarks but do not measure them, and no metrics are emitted. | not checked | pending |

## KB gaps

1. The return value of the jsonl append when its lock stays held is not documented, and the function name appendJsonl does not appear in the KB (jsonl-store.ts section gives only the side file).
2. canonicalJson: no statement on Date values; undefined handling appears only in the index row, not in the module detail.
3. hookSourceMatches: the two KB sections disagree on launcher paths (index: masked Node and entry paths, every launcher path an existing file; detail: each argument must be absolute). The placeholder details are not in the detail section.
4. hookSourceMatches callers: only src/doctor.ts is recorded; no opencode-hooks caller and no expected-text argument are documented.
5. packages/runtime-tools/src/confined.ts has no module-detail section; its error-text path and its failure-code choice are not traced. The `outcomeOf` function is documented only for the sandbox runtime.
6. isUsageLimitText: the full pattern list is not given, so it is unknown whether "You've hit your limit" matches.
7. Secret key naming: the env-key regex and the per-key versus whole-file failure rule for env/secrets.yaml are not restated in the KB.
8. The base path of `<teamai home>` for the secret store is not restated in the relevant section.
9. No performance, latency or percentile data exists in the KB (declared boundary; question 12 is out of scope by design).

## Code verification (run 142, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The `<name>.pending-<uuid>.jsonl` side file is right (`src/utils/jsonl-store.ts:3-9`). The return value was declined. |
| 2 | PARTIAL | Key sorting and `JSON.stringify` were stated. The `Date` case was declined. |
| 3 | PARTIAL | The equality and placeholder rules were stated. The two KB sections disagree, and the answer flagged it. |
| 4 | NOT_IN_KB | The answer said the KB records only `src/doctor.ts`, which is true of the KB. The code also imports it from `src/opencode-hooks.ts`, `src/instruction-targets.ts` and a test, so the KB is incomplete. The answer was right not to invent the call. |
| 5 | NOT_IN_KB | Declined. |
| 6 | NOT_IN_KB | Declined. |
| 7 | CORRECT | `assertSafePath` resolves the target with `resolveReal` before comparing (`src/utils/path-safety.ts:16-19`), so a symlink pointing outside every root is refused. |
| 8 | CORRECT | Team values are under `<teamai home>/secrets/teams/<sha256>.json`, keyed by the normalised repo identity, and machine values under `secrets/machine.json`, both at mode 0600 (`src/secret-store.ts`, verified earlier). |
| 9 | CORRECT | `<file>.lock` is the lock, `<name>.pending-<uuid>.jsonl` is the side file, and the default mode is 0600 (`src/utils/jsonl-store.ts:3-9`, `:44-52`). |
| 10 | NOT_IN_KB | Declined. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q7, Q8, Q9), PARTIAL 3/12 (Q1, Q2, Q3), INCORRECT 0/12, NOT_IN_KB 5/12 (Q4, Q5, Q6, Q10, Q11), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
