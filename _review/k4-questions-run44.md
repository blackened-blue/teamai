# K4 validation questions, run 44

| No. | Type | Question |
| --- | --- | --- |
| 1 | Type 1 (component responsibility) | What does `teamai pull` print for a scope when it delivers no resources, and which code path decides that line? |
| 2 | Type 1 (component responsibility) | Where must a team's workflow live in the team repo to replace a default workflow of the same name, and which two forms does teamai accept? |
| 3 | Type 1 (component responsibility) | Which top-level fields does the `teamai doctor --json` report contain, and which field appears only when the team repo declares packages? |
| 4 | Type 2 (call relationships) | How many results does `teamai recall` print at most, and which module supplies the codebase-knowledge results that recall merges with team learnings? |
| 5 | Type 2 (call relationships) | How does the default `teamai-share-session` workflow score the session it publishes, and which file declares that step? |
| 6 | Type 2 (call relationships) | In what order does teamai resolve `workflows.driver` for the runs that `teamai score` starts, and which module holds that rule? |
| 7 | Type 3 (allowed or refused in a state) | What does `teamai env add` refuse when `--url` is given without `--secret`, and does it change anything before refusing? |
| 8 | Type 3 (allowed or refused in a state) | If a team commits `scorers/teamai-adoption.md` that reads a variable the default does not offer, does pull accept the file, and which code keeps that contract? |
| 9 | Type 4 (where data is stored or written) | Where does `teamai env add` write a new variable when neither `--role` nor `--project` is given, and does the value reach the team remote without another command? |
| 10 | Type 4 (where data is stored or written) | Where does pull record the team's Codex hooks for a project whose `.codex/hooks.json` holds entries teamai does not own, and what does `~/.codex/hooks.json` get instead? |
| 11 | Type 5 (error or failure case) | What does `teamai dashboard` do when the port it was asked to bind is already in use, and what exit status does it leave? |
| 12 | Type 6 (knowledge boundary) | How does the Codex CLI internally decide whether to trust a newly added hook entry, and which hash does it compare against? |
