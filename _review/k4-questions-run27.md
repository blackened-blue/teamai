# K4 validation questions, run 27

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module serves the dashboard's `/api/benchmarks` route, and which module builds the benchmark history view that the route returns? |
| 2 | Type 1 (component responsibility) | Which variables does the default `teamai-routing` scorer offer to a team's replacement, and where is that contract declared? |
| 3 | Type 1 (component responsibility) | Which code decides how many ranked results `teamai recall` prints, and which code sets how many codebase-graph hits it requests? |
| 4 | Type 2 (call relationships between modules) | Starting from the `recall` command action in `src/index.ts`, which functions handle `--check`, and which one prints the RELEVANT or NOT_RELEVANT verdict? |
| 5 | Type 2 (call relationships between modules) | How does the `--fix` option of `teamai doctor` travel from its command definition to the code in `doctor.ts` that acts on it? |
| 6 | Type 2 (call relationships between modules) | When `teamai codebase --lint` runs, which function calls `lintTeamwiki`, and which function adds the member's resource-graph counts to the report? |
| 7 | Type 3 (what is allowed or refused in a given state) | What happens when `teamai init --scope project` runs from the home directory, and which function enforces that? |
| 8 | Type 3 (what is allowed or refused in a given state) | What does `teamai init --inherit-user-scope` do when the resolved install scope is user, and where is that decided? |
| 9 | Type 4 (where data is stored or written) | When `teamai init --scope user` writes the install's config, which file path does it use, and how does that path differ from the project or data-home `config.yaml`? |
| 10 | Type 4 (where data is stored or written) | What does the search index's file-derivation key include, and which module builds it? |
| 11 | Type 5 (error or failure case and how it is reported) | What process exit code does `teamai codebase --lint` produce when the teamwiki lint report contains issues, and when does it produce no failure exit code? |
| 12 | Type 6 (knowledge boundary) | How does Node.js's module compile cache decide which entries to evict from disk, and what size limit applies to it? |
