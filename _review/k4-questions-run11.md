# k4 validation questions, run 11

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When a fleet step's guardian starts with a valid stop request, what does `runFleetGuardian` stop first, and why does that first stop not take the run's lock? |
| 2 | 1 (component responsibility) | Which function decides the place key that two attempts of one driver must not share, and which key does it return for a lease whose workspace is a new clone? |
| 3 | 1 (component responsibility) | Which module decides which paths under `workflows/` count as a workflow folder with a `WORKFLOW.yaml` marker, and how deep may such a folder sit below `workflows/`? |
| 4 | 2 (call relationships between modules) | When no level sets `workflows.driver`, which functions does a hook-started run pass through to decide between driving the run here and leaving it awaiting a driver, and what does the unset case resolve to? |
| 5 | 2 (call relationships between modules) | If reconciling the team hooks throws during `teamai init`, does Codex hook trust still run, which function runs it, and with what `force` setting? |
| 6 | 2 (call relationships between modules) | How does the workflow conformance suite decide which driver profiles a scenario runs under, and what happens to a command-step scenario under a profile that cannot exec? |
| 7 | 3 (what is allowed or refused) | Which repository folders may import the tool launcher modules (for example `src/workflow/confined-launch.ts` or `@teamai/tool-launch`) without the `teamai/launch-through-workflows` rule rejecting the import? |
| 8 | 3 (what is allowed or refused) | When the team repo is an `http` backend, which hook handlers are withheld from dispatch, which function withholds them, and is that filter a hard security gate? |
| 9 | 4 (where data is stored or written) | Where does teamai record a member's acceptance of a team tool instance's or step runtime's command, and what is each acceptance keyed on? |
| 10 | 4 (where data is stored or written) | Where is the team role of a workflow copy recorded, what are the key and value of each entry in that file, and in which data home does the file live? |
| 11 | 5 (error or failure case and how it is reported) | After a local-driver workflow run fails, what does the CLI print on stderr about each failed step, and in which cases is a retry command left out? |
| 12 | 6 (knowledge boundary) | How does the Codex app-server internally persist and verify the hook trust decisions it records, and which on-disk format does it use? |
