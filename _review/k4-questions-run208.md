# teamai validation questions, run 208

Written from the source file and export names in the repository, before any knowledge-base text was read. The set draws on code-knowledge recall, learning contribution, the dashboard summary, the MR hint and codebase import, to avoid repeating the tool-adapter modules of run 207.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `parseRemoteToRepo`, and what does it return for a remote URL it cannot parse? |
| 2 | 1 (component responsibility) | Which module exports `groupFactsByModule`, and what key does it group facts by? |
| 3 | 1 (component responsibility) | Which module exports `queryCodeKnowledge`, and what does it return at `route` depth? |
| 4 | 1 (component responsibility) | Which module exports `localCheckoutSlug`, and when does it throw? |
| 5 | 2 (call relationships) | Which module exports `resolveLearningsSubdir`, and which modules call it? |
| 6 | 2 (call relationships) | Which module exports `getVizSummary`, and which dashboard route calls it? |
| 7 | 3 (allowed or refused) | Can `contribute` place a learning in a namespace subdirectory when two learnings namespaces are active? |
| 8 | 4 (where data is stored) | Which file does `queryCodeKnowledge` read at `route` depth? |
| 9 | 4 (where data is stored) | Where is the knowledge-base summary for `/api/kb-summary` cached, and for how long? |
| 10 | 5 (error or failure) | What does `queryCodeKnowledge` return when the team wiki has no pages? |
| 11 | 6 (knowledge boundary) | How fast does `teamai dashboard` build the knowledge-base summary for a wiki with 10,000 pages? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a code-knowledge answer given to a member is correct for the current code? |
