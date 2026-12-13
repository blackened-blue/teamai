# teamai validation questions, run 24

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `src/checkout-roles.ts` own, and which module applies the recorded roles to a project config on every load? |
| 2 | Type 1 (component responsibility) | What does `scripts/agent-wait-budget.ts` count toward the agent wait budget, and which measured value does it record without comparing? |
| 3 | Type 1 (component responsibility) | What does `src/benchmark/suite.ts` validate in a suite's files, and which sync step calls it? |
| 4 | Type 2 (call relationships between modules) | How do `src/push.ts` and the projects command (`src/projects-cmd.ts` / `src/projects.ts`) relate to `manifest/projects.yaml` when a push needs a namespace? |
| 5 | Type 2 (call relationships between modules) | When `teamai hooks` reconciles Copilot hooks, which helpers in `src/hooks.ts` and `src/hooks-cmd.ts` run, and where does the Copilot hook claim logic sit? |
| 6 | Type 2 (call relationships between modules) | Which module is the only one allowed to start a process, and how does the `teamai/spawn-command` lint rule enforce that boundary? |
| 7 | Type 3 (what is allowed or refused in a given state) | Can a background or scheduled run of the `teamai-finished-sessions` workflow pass inputs other than `policy` and `[]` to its `sessions` step? |
| 8 | Type 3 (what is allowed or refused in a given state) | Can a workflow copy run with a team role when its `checkout-roles.json` cannot be read? |
| 9 | Type 4 (where data is stored or written) | Which files does `src/codebase-freshness.ts` read to judge whether a codebase page is fresh, and does it write any of them? |
| 10 | Type 4 (where data is stored or written) | Where does a benchmark attempt keep its result and attempt marker files, and which modules read and write them? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `teamai push` do when the team repo has no `manifest/projects.yaml` and no `--role` or `--project` is given, and is anything pushed? |
| 12 | Type 6 (knowledge boundary) | How does the `cross-spawn` npm package escape arguments for Windows `.cmd` shims internally? |
