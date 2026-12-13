# teamai validation questions, run 200

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `deliveryPlaceOf` and `installOf`, and what does `installOf` return? |
| 2 | 1 (component responsibility) | Which module exports `readGateCheckName`, and what does it return for a read gate? |
| 3 | 1 (component responsibility) | Which module exports `isRelevantScore` and `computeIdfBaseline`, and which feature uses them? |
| 4 | 1 (component responsibility) | Which module exports `withoutRefusal` and `armSources`, and what is a "without" arm in the benchmark? |
| 5 | 2 (call relationships) | Which module exports `syncScorersThenWorkflows`, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `tagsSubscribe`, and which command calls it? |
| 7 | 3 (allowed or refused) | Can `envSet` change a value for a namespace other than the one the member names? |
| 8 | 4 (where data is stored) | Where does `REQUEST_LOG_RETENTION_DAYS` apply, and which data does it trim? |
| 9 | 4 (where data is stored) | Where is the copy of a team's tags kept on the member's machine after `tagsAdd`? |
| 10 | 5 (error or failure) | What does `formatUnknownScorer` do when a workflow names a scorer that does not exist? |
| 11 | 6 (knowledge boundary) | How many learnings does a `teamai recall` query return on a team with 10,000 learnings? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that the benchmark's "without" arm reflects what a member's AI tool actually does? |
