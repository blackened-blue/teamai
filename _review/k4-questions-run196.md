# teamai validation questions, run 196

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `tagsSubscribe` and `tagsUnsubscribe`, and what does `tagsSubscribe` change in the member's config? |
| 2 | 1 (component responsibility) | Which module exports `patchManagedSection` and `mergeWithAnchors`, and what does `patchManagedSection` leave outside the managed section? |
| 3 | 1 (component responsibility) | Which module exports `computeReviewId` and `appendPendingReview`, and what does `computeReviewId` derive the id from? |
| 4 | 1 (component responsibility) | Which module exports `reconcileTeamwiki` and `publishStaging`, and what does `publishStaging` publish? |
| 5 | 2 (call relationships) | Which module exports `filterEventsByScope`, and which module imports it? |
| 6 | 2 (call relationships) | Which module exports `assertCanPromote`, and which command calls it? |
| 7 | 3 (allowed or refused) | Can `teamai tags add` add a tag that the team has not declared? |
| 8 | 4 (where data is stored) | Where does `getPendingReviewPath` put the pending review file? |
| 9 | 4 (where data is stored) | Where does `syncLockPath` place the lock used when publishing queued learnings? |
| 10 | 5 (error or failure) | What does `loadPendingReview` do when the pending review file is not valid? |
| 11 | 6 (knowledge boundary) | How long does `teamai tags list` take with 300 tags? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that the review risk from `inferRisk` matches the risk a human reviewer would assign? |
