# teamai knowledge base validation questions, run 23

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module decides who may change a member's role assignment in `manifest/members.yaml`, and what does teamai check in code before a local `teamai roles set` is allowed? |
| 2 | Type 1 (component responsibility) | Which module parses the `workflows.retention` value, and which module decides the order in which the scope config, the machine config and the team's `teamai.yaml` are consulted for it? |
| 3 | Type 1 (component responsibility) | Which module decides whether a Claude-settings hook is skipped because Cursor or Copilot CLI also runs it, and which module writes the standalone hook files that Copilot CLI loads? |
| 4 | Type 2 (call relationships between modules) | When `teamai score --session <id>` runs without `--source`, which functions decide the platform that the session is read from, and in what order do they try the options? |
| 5 | Type 2 (call relationships between modules) | Between running `teamai remove skills <name>` and the removal starting, which module asks for confirmation, and which helper and environment variables decide whether the prompt is shown? |
| 6 | Type 2 (call relationships between modules) | How does a workflow file's top-level `timeout` combine with `workflow start --timeout` and with a step's own `timeout` to decide when a run's step is stopped? |
| 7 | Type 3 (what is allowed or refused in a given state) | Which variables may a team's replacement file for the default `teamai-adoption` scorer read, and what does pull refuse when the file reads anything else? |
| 8 | Type 3 (what is allowed or refused in a given state) | When the team repo could not be refreshed during `teamai push`, which kinds of push are refused, and which still go through? |
| 9 | Type 4 (where data is stored or written) | Which files does teamai write for Copilot CLI hooks in user scope and in project scope, and which Copilot settings file does it never manage? |
| 10 | Type 4 (where data is stored or written) | Where does `teamai session push --scrub` file a pushed session in the team's session archive, and which folder is used for a session whose directory is not inside a git repository? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `teamai skill get <name>` print, and which exit code does it leave, when the name is not a skill the installed CLI serves? |
| 12 | Type 6 (knowledge boundary) | How does GitHub Copilot CLI internally order and deduplicate the hook files it loads from its user and project hook folders when several files define the same event? |
