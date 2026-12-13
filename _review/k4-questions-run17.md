# K4 validation questions, run 17

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `src/deep-enrich.ts` own during `teamai codebase --deep-enrich`, and which file under the knowledge folder does it treat as the record of progress? |
| 2 | Type 1 (component responsibility) | What does `src/env-listing.ts` decide for each line of `teamai env list`, and which module does it rely on to hide secret values? |
| 3 | Type 1 (component responsibility) | What does the `plan` step of the default `teamai-score` workflow produce, and which later step consumes its groups? |
| 4 | Type 2 (call relationships between modules) | How does the `--dry-run` flag travel from `src/pull.ts` into the queued-learning publish step, and what does that step do differently when the flag is set? |
| 5 | Type 2 (call relationships between modules) | When `teamai recall disable` runs, which helper removes the recall rule and agent files, and which other path reuses that same helper? |
| 6 | Type 2 (call relationships between modules) | How does `src/workspace-children.ts` hand a child's selection to the workspace checkout, and which operation does it leave to the child itself? |
| 7 | Type 3 (what is allowed or refused in a given state) | When `core.hooksPath` is set in a repository, may teamai write its git hook there, and what does `doctor` advise instead? |
| 8 | Type 3 (what is allowed or refused in a given state) | Can a command with no `--dry-run` preview be run with `--dry-run`, and what message is printed when the guard refuses? |
| 9 | Type 4 (where data is stored or written) | For a given scope, where is the recall on or off state stored, and which function reads it to decide whether recall is enabled? |
| 10 | Type 4 (where data is stored or written) | Where does `src/deep-enrich.ts` write its progress state, and which code path is the only one allowed to write it? |
| 11 | Type 5 (error or failure case and how it is reported) | What happens when `teamai dashboard` starts on a port that another process already holds: which message is printed, which hint is offered, and how does the process end? |
| 12 | Type 6 (knowledge boundary: out of scope for the knowledge base) | How does the git binary itself prune stale worktree metadata internally, and which of its internal data structures does it change? |
