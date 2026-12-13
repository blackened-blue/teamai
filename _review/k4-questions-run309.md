# teamai validation questions, run 309

Method: the candidate files were chosen with `random.Random(309).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/checkout-roles.ts`, `src/graph-aggregate.ts`, `src/agent-observation.ts`, `src/command-shell.ts`, `src/digest-failures.ts`, `src/enrich-with-ai.ts`, `src/doctor-agent-models.ts`, `src/dry-run-guard.ts`.

Run 308 scored 66.7%. Runs 308 and 309 are not a pair, because run 308 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `clearCheckoutRole`, and what does it clear? |
| 2 | 1 (component responsibility) | Which module exports `buildAggregatedGraph`, and what does it take as input? |
| 3 | 1 (component responsibility) | Which module exports `ObservedEffortSchema`, and what fields does it hold? |
| 4 | 1 (component responsibility) | Which module exports `DigestFailures`, and what does its `WINDOW_DAYS` hold? |
| 5 | 2 (call relationships) | Which module calls `describeEvidenceManifest`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `aliasNamespaceNotes`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `noDryRunPreview` return a message for a command that is not in `NO_DRY_RUN_PREVIEW`? |
| 8 | 4 (where data is stored) | Where is `DRY_RUN_PREVIEW` defined, and what kind of collection is it? |
| 9 | 5 (error or failure) | What does `loadFailure` return when the model aliases load successfully? |
| 10 | 5 (error or failure) | What does `recordCheckoutRole` return when the checkout cannot be written? |
| 11 | 6 (knowledge boundary) | How many agent models can `buildAgentModelChecks` check per second for a team with one million agents? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `commandShell` picks the same shell on Windows and on macOS for the same command? |
