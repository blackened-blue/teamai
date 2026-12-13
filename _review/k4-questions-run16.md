# teamai knowledge base validation questions, run 16

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which part of the contribute flow does `src/contribute.ts` keep for itself, and which part does it leave to the pending-learnings queue helpers in `src/utils/pending-learnings.ts`? |
| 2 | Type 1 (component responsibility) | What does `src/projects.ts` own when a workspace projects manifest is read, and what is still left to `src/init.ts` when a member chooses projects? |
| 3 | Type 1 (component responsibility) | What does `src/dashboard/benchmarks.ts` handle for the benchmark history view, and what does it leave to `src/benchmark/history.ts`? |
| 4 | Type 2 (call relationships between modules) | How does the `bind-project` command registered in `src/index.ts` reach the binding logic in `src/local-agent.ts`, and which function does the command call first? |
| 5 | Type 2 (call relationships between modules) | When `teamai doctor --fix` runs, how does the CLI entry point hand the request to `src/doctor.ts`, and which fix helpers does that path call? |
| 6 | Type 2 (call relationships between modules) | How does the `/api/benchmarks` request served by `src/dashboard.ts` reach the handler in `src/dashboard/benchmarks.ts`, and how does `src/dashboard/benchmarks-client.ts` make that request from the browser? |
| 7 | Type 3 (what is allowed or refused in a given state) | Under `--dry-run`, which commands does the dry-run guard in `src/dry-run-guard.ts` refuse, and what reason does it give for `bind-project`? |
| 8 | Type 3 (what is allowed or refused in a given state) | Under what state of the queue directory does `queueWriteRefusal` in `src/utils/pending-learnings.ts` refuse a new contribution, and what does the member see when that happens? |
| 9 | Type 4 (where data is stored or written) | Where on disk does a per-project `env.sh` live, and which other `env.sh` files does the member environment reader in `src/member-env.ts` look at besides it? |
| 10 | Type 4 (where data is stored or written) | Where is the pending-learnings queue directory kept in self mode compared with a git-mode team repo, and which function decides the choice? |
| 11 | Type 5 (error or failure case and how it is reported) | When `teamai update` cannot install the new npm package, how does `src/update.ts` report the failure to the member, and does the command exit with a non-zero status? |
| 12 | Type 6 (knowledge boundary) | How does the `oxlint` parser build its syntax tree internally when it runs the `teamai/launch-through-workflows` rule? |
