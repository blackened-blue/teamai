# teamai validation questions, run 319

Method: the candidate files were chosen with `random.Random(319).sample` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count and the sample were checked by re-running them. The first export of each chosen file was used. The questions were written from export and file names only, by a fresh subagent that did not read the knowledge base.

Chosen files: `src/default-driver.ts`, `src/builtin-agents.ts`, `src/uninstall.ts`, `src/skill-cmd.ts`, `src/projects-cmd.ts`, `src/tools.ts`, `src/review-cmd.ts`, `src/resource-namespaces.ts`.

Run 318 scored 50.0%. Runs 318 and 319 are not a pair, because run 318 is below 80%.

| No. | Type | Question |
| --- | --- | --- |
| 1 | 1 (component responsibility) | Which module exports `driveByDefault`, and what does it do? |
| 2 | 1 (component responsibility) | Which module exports `deployBuiltinAgents`, and what does it do? |
| 3 | 1 (component responsibility) | Which module exports `skillShow`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `reviewCmd`, and what does it do? |
| 5 | 2 (call relationships) | Which module calls `uninstall`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `withStepRoleKnowledge`, other than its own file? |
| 7 | 3 (allowed or refused) | What does `resolveDefaultDriver` refuse as a `workflows.driver` value, and what happens to a refused value? |
| 8 | 4 (where data is stored) | Where is the constant `STEP_LAUNCH_ADAPTERS` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `shippedAgentRender` return when its `stem` is not the name of a built-in agent? |
| 10 | 5 (error or failure) | What does `projectsSet` do when one of the requested ids is not defined in the projects manifest? |
| 11 | 6 (knowledge boundary) | How fast does `skillShow` print its card when the team repo holds thousands of skills? |
| 12 | 6 (knowledge boundary) | Can the source code alone prove that `resolveResourceNamespaces` returns the same namespaces on Windows and macOS for the same team repo? |
