# teamai validation questions, run 298

Method: the candidate files were chosen with `random.Random(298).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/doctor-agent-models.ts`, `src/push-namespaces.ts`, `src/score-verbs.ts`, `src/post-pull.ts`, `src/default-drivers.ts`, `src/roles-cmd.ts`, `src/default-driver.ts`, `src/hook-dispatch.ts`.

Run 297 scored 58.3%. Runs 297 and 298 are not a pair, because run 297 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `heldAgentNames`, and what does it collect? |
| 2 | 1 (component responsibility) | Which module exports `isNestedPlaceableType`, and what does it decide? |
| 3 | 1 (component responsibility) | Which module exports `COLD_PULL_WORST_CASE_MS`, and what does it bound? |
| 4 | 1 (component responsibility) | Which module exports `teamaiBin`, and what does it return for a name? |
| 5 | 2 (call relationships) | Which module calls `effectiveRoles`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `drivesHere`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `isPlaceableType` return true for a type listed in `PLACEABLE_TYPES`? |
| 8 | 4 (where data is stored) | Where is `PLACEABLE_TYPES` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `runPostPull` do when the post-pull time budget of 90 seconds runs out? |
| 10 | 5 (error or failure) | What does `rolesList` print when the member has no assigned roles? |
| 11 | 6 (knowledge boundary) | How many roles can `rolesSet` assign per second for a team of 10,000 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `runDeclaredPostPull` finishes within 25 seconds on a cold Windows laptop? |
