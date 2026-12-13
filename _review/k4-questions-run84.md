# teamai validation questions, run 84

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which function computes the effective roles and the `source` value that `teamai roles list --json` prints, and in which file is that function defined? |
| 2 | 1 (component responsibility) | When `teamai import --from-mr <url>` runs its fetch step, which function retrieves the MR's title, commits, diff and review threads, and in which file is it defined? |
| 3 | 1 (component responsibility) | Which function builds the `data.improvement` block that `teamai digest --json --scorer <name>` prints, and which function produces the refusal when the scorer is unknown? |
| 4 | 2 (call relationships) | The default workflow `teamai-self-improvement` has a plan step. Which CLI command does that step run, which CLI function prints its output, and how does that output reach the workflow step? |
| 5 | 2 (call relationships) | When `teamai import --from-mr` runs without `--dry-run`, which module does `src/import.ts` hand the request to, and which function in that module starts the run? |
| 6 | 3 (allowed or refused) | A team's `teamai.yaml` declares a `postDeploy` script whose path resolves to an existing file outside the team repo. A member runs `teamai script run postDeploy` in a terminal. Does the script run, which function decides that, and what exit status does the command return? |
| 7 | 3 (allowed or refused) | Can `teamai digest --scorer <name>` run without `--json`? If it cannot, which code path refuses it, and what exit status does it return? |
| 8 | 4 (where data is stored) | A member runs `teamai import --from-mr <url> --output <dir>` without `--dry-run` and accepts the draft. Where is the accepted learning written, and what decides its file name when several MRs are given? |
| 9 | 4 (where data is stored) | Where does `teamai roles list` read the team's role definitions from, relative to the team repo, and does any setting in `teamai.yaml` change that location? |
| 10 | 5 (error or failure case) | If `manifest/roles.yaml` in the team repo exists but cannot be parsed, how do `teamai roles list` and `teamai roles list --json` differ in their output and exit status, and which function reports the parse failure for the plain form? |
| 11 | 5 (error or failure case) | If `teamai digest --json --scorer <name>` names a scorer the team does not have, what does the command write to stdout and to stderr, what exit status does it return, and which module builds the refusal? |
| 12 | 6 (knowledge boundary) | According to Node.js's own documentation, what does the `windowsHide` option of `child_process.spawn` do on Windows? |
