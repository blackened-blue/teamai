# teamai knowledge base validation questions, run 7

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 | Which module installs the npm packages and Claude plugins that a team declares in teamai.yaml, and which module reads and writes the lock file that records what was installed? |
| 2 | Type 1 | What does `teamai hooks list` look at to report each AI tool's hook files, and under what condition does it skip a tool entirely? |
| 3 | Type 1 | Which module owns the actions of `teamai review` (list, show, apply, reject and all-apply), and where are the pending items it works on stored? |
| 4 | Type 2 | When someone runs `teamai import --from-mr`, which module does the import command hand off to, and which default workflow does that module start? |
| 5 | Type 2 | How does `teamai ci extract-mr` split the work between the default workflow it starts and the import-from-mr workflow, and which `teamai ci` verbs run in the later steps? |
| 6 | Type 2 | When `teamai update` installs a newer CLI, how does it record the outcome for each installation, and which helper does it call afterward to point hook scripts at the new entry? |
| 7 | Type 3 | What does `teamai tags add` do when the team repo's tags.yaml exists but cannot be parsed, and what exit code does it leave? |
| 8 | Type 3 | When `teamai self-improvement run <scorer>` is given a scorer with only one recent failure, under what condition does it still start an improvement, and what does it do when that condition is not met? |
| 9 | Type 4 | With `--mode write`, where does `teamai ci extract-mr` put the drafted learning in the team repo, and which other files does it commit and push with it when a source file changed? |
| 10 | Type 4 | Where does `teamai stats` read the local usage events from, and which file in the team's reports does it read for the team's reported figures? |
| 11 | Type 5 | What exit code does `teamai script run` return when the event name is not one of the known events, and when the team declares a script whose path leaves the team repo? |
| 12 | Type 6 | How does the commander.js library parse negated boolean options such as `--no-discussions` internally, and which of its internal functions does that? |
