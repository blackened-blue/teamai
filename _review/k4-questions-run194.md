# teamai validation questions, run 194

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveVizRoot` and `aggregateTeamVotes`, and what does `aggregateTeamVotes` add up? |
| 2 | 1 (component responsibility) | Which module exports `recallSessions` and `drainRecallLog`, and what does `drainRecallLog` do with the recall log? |
| 3 | 1 (component responsibility) | Which module exports `readWorkspaceChildren` and `deliveredMembers`, and what does `readWorkspaceChildren` read? |
| 4 | 1 (component responsibility) | Which module exports `rebuildWikiIndex`, and what does it write? |
| 5 | 2 (call relationships) | Which module exports `teamRefBlocker`, and which module imports it? |
| 6 | 2 (call relationships) | Which module exports `creditAdoptedDocs`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `teamRefNotice` be shown for a team repo that is in a normal, attached state? |
| 8 | 4 (where data is stored) | Where does `DetachedRecoveryError` leave the team repo when recovery fails? |
| 9 | 4 (where data is stored) | Where does `Drain` keep the scores it has drained? |
| 10 | 5 (error or failure) | What does `DirtyTeamRepoError` mean for a `transitionTeamRepo` call? |
| 11 | 6 (knowledge boundary) | How long does `teamai viz` take to build for a team with 100 members? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that the team votes shown in the viz match the votes members cast in their tools? |
