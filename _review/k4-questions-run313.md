# teamai validation questions, run 313

Method: the candidate files were chosen with `random.Random(313).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/read-only.ts`, `src/dashboard-html.ts`, `src/session-analytics.ts`, `src/machine-id.ts`, `src/namespace-resolver.ts`, `src/agy-hooks.ts`, `src/default-workflows.ts`, `src/workflow-published-runs.ts`.

Run 312 scored 66.7%. Runs 312 and 313 are not a pair, because run 312 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `attributeByRepo`, and what does it group by? |
| 2 | 1 (component responsibility) | Which module exports `reconcileAgyHooks`, and what does `removeAll` do? |
| 3 | 1 (component responsibility) | Which module exports `activeNamespaceRank`, and what does it rank? |
| 4 | 1 (component responsibility) | Which module exports `detectMachineId`, and what does it take as a parameter? |
| 5 | 2 (call relationships) | Which module calls `renderHourSparkline`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `declaredDirectories`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `assertNotReadOnly` refuse an operation on a team that uses an http source? |
| 8 | 4 (where data is stored) | Where is `agyHookFile` defined, and what path does it return? |
| 9 | 5 (error or failure) | What does `hasAgyHooks` return when the agy hook file is missing? |
| 10 | 5 (error or failure) | What does `timeAnalytics` return when no events are given? |
| 11 | 6 (knowledge boundary) | How many namespaces can `isActiveNamespace` check per second for a team with one million namespaces? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `getMachineId` returns the same id after a machine reboot? |
