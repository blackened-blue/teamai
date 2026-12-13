# K4 validation questions, run 39

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module maps legacy skill names such as `join` and `learnings` to their current skill directories for `teamai skill get`, and where in that module is the mapping applied during resolution? |
| 2 | Type 1 (component responsibility) | Which module reads the `.teamai/teamai.yaml` self-mode marker, and what does that read return for a file that does not parse or does not declare `mode: self`? |
| 3 | Type 1 (component responsibility) | Which function in the workflow parser reports a cycle in step `needs`, and which step does its diagnostic point at when a cycle is found? |
| 4 | Type 2 (call relationships) | When `teamai codebase --deep-enrich --project <slug>` runs, which function starts the run, which workflow does it run, and which helper holds a lock around that run? |
| 5 | Type 2 (call relationships) | How does the default `teamai-share-learnings` workflow reach scoring for a session, and which workflow does its last step run? |
| 6 | Type 2 (call relationships) | When `teamai hooks inject` finishes reconciling hook settings, which function does it call for Codex trust, and under what condition is that call skipped? |
| 7 | Type 3 (allowed or refused in a state) | Can `teamai init` set up a repository whose `.teamai/teamai.yaml` declares `mode: self` as a standalone team repo? What happens to a clone that the same run made? |
| 8 | Type 3 (allowed or refused in a state) | After a member edits a delivered skill copy, what does a real `teamai pull` do with that copy, and what line does `teamai pull --dry-run` print for it? |
| 9 | Type 4 (where data is stored or written) | Where does the evidence for one scorer attempt live under the scores data directory, where is the evidence of a benchmark pass stored instead, and which code removes the latter once its verdicts are frozen? |
| 10 | Type 4 (where data is stored or written) | A member runs `teamai hooks inject` with a project-scope config that is not in self mode. Which base directory and which managed-hooks manifest path do the hooks go to? |
| 11 | Type 5 (error or failure case) | What does `teamai dashboard` print, and with what exit status, when the port it wants to listen on is already in use? |
| 12 | Type 6 (knowledge boundary) | How does the oxlint JavaScript plugin host decide the order in which rule visitors run on each AST node, and which internal scheduling data structure does it use? |
