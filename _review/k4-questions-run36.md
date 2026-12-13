# K4 validation questions, run 36

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `resolveRetention` decide for `workflows.retention`, and which `doctor --fix` path consumes its result to report what it removed? |
| 2 | Type 1 (component responsibility) | What does the default scorers module own for the `teamai-adoption` rubric, and what does it leave to the scorer file itself? |
| 3 | Type 1 (component responsibility) | What does the per-user skill exclude module own, and what does `teamai skill exclude add` tell the member to do next? |
| 4 | Type 2 (call relationships) | When git runs `post-checkout` after a new linked worktree is created, which hook-handler functions run, in what order, and which one spawns the detached pull? |
| 5 | Type 2 (call relationships) | When a workflow starts, how is a declared input's default from `defaults.inputs` applied before the inputs are checked, and which function produces the refusal? |
| 6 | Type 2 (call relationships) | Which entry point triggers the legacy `.teamai/` migration before a command runs, and which functions does it call to plan and perform the move? |
| 7 | Type 3 (allowed or refused) | A team ships `scorers/teamai-adoption.md` that reads a variable named `doc.title`. What does pull do with that file, and which rubric runs instead? |
| 8 | Type 3 (allowed or refused) | A team removes a skill that a member has edited locally. Does pull delete the member's copy, and what message does it print? |
| 9 | Type 4 (where data is stored) | For a project-scope install, where does `teamai skill exclude add` write the exclude list, and does the team repo change? |
| 10 | Type 4 (where data is stored) | After the legacy `.teamai/` migration succeeds, where does the data end up, and what happens to the original directory? |
| 11 | Type 5 (error or failure) | What happens when `workflows.retention` holds a value such as `forever` in the team config: what is reported, and which retention applies? |
| 12 | Type 6 (knowledge boundary) | How does oxlint's core engine internally walk the AST and dispatch visitors to custom rule plugins, and why is it faster than ESLint? |
