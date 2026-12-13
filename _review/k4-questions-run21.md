# teamai knowledge base validation questions, run 21

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module declares the variables a default scorer such as `teamai-correctness` offers to its rubric, and what does pull refuse when a team replacement breaks that contract? |
| 2 | 1 (component responsibility) | Which front-end module owns the reconnect behavior of the `teamai dashboard` live event stream, and what happens to the page when the stream errors? |
| 3 | 1 (component responsibility) | Which module produces the git-hook check that `teamai doctor` reports, and what states can that check return? |
| 4 | 2 (call relationships between modules) | When `teamai bind-project --skip` runs, which functions are called in order between the command definition and the workspace enrollment write? |
| 5 | 2 (call relationships between modules) | When `teamai source remove` runs, which helper in `source.ts` does the work, and which pull-side helper later decides whether a copy that came from that source is kept? |
| 6 | 2 (call relationships between modules) | When `teamai hooks inject` finds no settings file for a tool, which module decides whether to create one, and which function performs the write? |
| 7 | 3 (what is allowed or refused in a given state) | Which learning states does the promote workflow refuse, and where are the promotion thresholds configured? |
| 8 | 3 (what is allowed or refused in a given state) | In which team clone state are `source add` and `source remove` refused, and what exit code and message does the refusal give? |
| 9 | 4 (where data is stored or written) | Which file holds the code-knowledge graph index, which command writes it, and which module builds its contents? |
| 10 | 4 (where data is stored or written) | In a team repo, which top-level folders hold shared rules, skills, agents and docs, and which module maps each folder to its delivered location? |
| 11 | 5 (error or failure case and how it is reported) | When a pull finds a local edit that blocks overwriting a delivered copy, what line does it print for the kept copy, and which function builds that line? |
| 12 | 6 (knowledge boundary) | How does the web-tree-sitter parser library internally handle incremental reparsing and its memory allocation for large files? |
