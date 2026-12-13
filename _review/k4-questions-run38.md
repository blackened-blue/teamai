# Validation questions, run 38

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `roleDiagnostics` in the workflow role parser check against `manifest/roles.yaml`, and why does the parser call it only when no earlier diagnostic exists? |
| 2 | Type 1 (component responsibility) | Which module defines the handlers behind `teamai source add`, `remove`, `add-http`, `remove-http`, `list` and `browse`, and where is each subcommand registered? |
| 3 | Type 1 (component responsibility) | Which module decides whether a default scorer run uses a team's replacement rubric or the rubric teamai ships, and which module keeps only the contract that a replacement must meet? |
| 4 | Type 2 (call relationships between modules) | Which modules call `roleDeclaration` in `src/roles.ts`, and which of those calls pass a role id to it? |
| 5 | Type 2 (call relationships between modules) | When `teamai hooks remove` runs, which helper removes hooks from retired hook locations before the all-tools reconcile, and what happens to the hook history records if that removal throws? |
| 6 | Type 2 (call relationships between modules) | When `teamai codebase --lint` runs, which functions build the teamwiki lint report and format it for output? |
| 7 | Type 3 (what is allowed or refused in a given state) | What does `teamai env list` show for a variable's value by default, and what does `--reveal` change, including any warning it prints? |
| 8 | Type 3 (what is allowed or refused in a given state) | Does `teamai contribute` run against a team source that is a read-only HTTP endpoint, and what does its refusal message name? |
| 9 | Type 4 (where data is stored or written) | Where is a scorer's cached rubric entry kept on disk, and which inputs does `scorerSourceHash` fold into the hash it stores? |
| 10 | Type 4 (where data is stored or written) | In self mode, is anything mirrored into `sharing.docs.localDir`, and which directory's docs does `teamai push` read for team docs? |
| 11 | Type 5 (error or failure case and how it is reported) | What status code, content type and body does the dashboard server return for a request path it does not serve? |
| 12 | Type 6 (knowledge boundary) | How does the undici library implement WebSocket backpressure internally, given that the dashboard relies on it for its WebSocket exports? |
